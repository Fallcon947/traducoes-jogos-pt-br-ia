"""Releases: ZIP de cada jogo, ZIP do launcher e o catálogo assinado que o launcher consulta.

Rode a partir da raiz do repositório, com o Python 3.14 do projeto (requirements.txt):

  python launcher/release.py chave              # cria o par de chaves (uma vez) e grava a pública no launcher
  python launcher/release.py pacote pgr         # dist/PGR-v<versão>.zip + entrada em catalogo.json (assinado)
  python launcher/release.py launcher           # dist/TraducoesPTBR-v<versão>.zip (exe + LEIA-ME)
  python launcher/release.py assinar            # assina de novo o catalogo.json (depois de editá-lo à mão)
  python launcher/release.py conferir           # confere a assinatura e os ZIPs de dist/ citados no catálogo
  python launcher/release.py publicar pgr       # cria o release <id>-v<versão> no GitHub com o ZIP (usa o gh)

Como funciona:
- o pacote de cada jogo vai num release próprio do GitHub (tag "pgr-v1.0", "czn-v0.1"...), com um ZIP que
  contém a pasta do jogo (<Pasta>/manifest.json, payload/, traducao.json, README.md como LEIA-ME.md com links para o GitHub, icone.png);
- catalogo.json (na raiz, no git) lista para cada jogo as versões publicadas: versão da tradução, versão do
  jogo, data da última atualização da tradução (atualizado_em, do traducao.json), endereço e SHA-256 do ZIP, SHA-256 do manifest e os índices do jogo que o pacote exige;
- catalogo.sig é a assinatura RSA (PKCS#1 v1.5, SHA-256) do catalogo.json, em base64. O launcher só aceita
  um catálogo com assinatura válida pela chave pública embutida nele, e só aceita um pacote baixado cujo
  ZIP e manifest batem com o catálogo;
- a chave privada fica fora do repositório, no caminho de CATALOGO_CHAVE_PRIVADA (.env). Sem ela não dá para
  publicar versões novas: guarde uma cópia em lugar seguro.

Depois de "pacote" e "publicar", commite e envie catalogo.json e catalogo.sig: o launcher lê o catálogo da
branch main do GitHub.
"""
import base64
import datetime
import hashlib
import importlib.util
import json
import os
import posixpath
import re
import subprocess
import sys
import zipfile

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIST = os.path.join(RAIZ, 'dist')
CATALOGO = os.path.join(RAIZ, 'catalogo.json')
ASSINATURA = os.path.join(RAIZ, 'catalogo.sig')
FONTE_LAUNCHER = os.path.join(RAIZ, 'launcher', 'src', 'TraducoesPTBR.cs')
REPOSITORIO = 'Fallcon947/traducoes-jogos-pt-br-ia'
# id do launcher -> pasta do jogo no repositório (a mesma de Jogo.Pasta)
JOGOS = {'pgr': 'PGR', 'czn': 'ChaosZeroNightmare'}
MARCA_INICIO, MARCA_FIM = '// <chave-publica>', '// </chave-publica>'


def _ambiente():
    spec = importlib.util.spec_from_file_location('common_ambiente', os.path.join(RAIZ, 'common', 'ambiente.py'))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def leia_me_para_zip(caminho, pasta=''):
    """README.md do repositório como vai no ZIP (LEIA-ME.md): links relativos viram endereços do GitHub (fora do
    repositório eles não abririam) e os marcadores <!-- ... --> gerados pelos scripts somem."""
    texto = open(caminho, encoding='utf-8-sig').read()

    def absoluto(m):
        alvo = m.group(2)
        if re.match(r'[a-z]+:|#', alvo):
            return m.group(0)
        caminho_repo = posixpath.normpath(posixpath.join(pasta, alvo))
        return f'{m.group(1)}(https://github.com/{REPOSITORIO}/blob/main/{caminho_repo})'
    texto = re.sub(r'(\[[^\]]*\])\(([^)\s]+)\)', absoluto, texto)
    texto = re.sub(r' ?<!--.*?-->\n?', '', texto, flags=re.S)
    return texto.encode('utf-8')


def sha256_arquivo(caminho):
    h = hashlib.sha256()
    with open(caminho, 'rb') as f:
        for bloco in iter(lambda: f.read(1 << 20), b''):
            h.update(bloco)
    return h.hexdigest()


def caminho_chave():
    return os.path.expandvars(os.path.expanduser(_ambiente().valor('CATALOGO_CHAVE_PRIVADA')))


def carregar_chave():
    from Crypto.PublicKey import RSA
    with open(caminho_chave(), 'rb') as f:
        return RSA.import_key(f.read())


def xml_publica(chave):
    """Chave pública no formato de RSACryptoServiceProvider.FromXmlString."""
    def b64(n):
        return base64.b64encode(n.to_bytes((n.bit_length() + 7) // 8, 'big')).decode()
    return f'<RSAKeyValue><Modulus>{b64(chave.n)}</Modulus><Exponent>{b64(chave.e)}</Exponent></RSAKeyValue>'


def gravar_publica_no_launcher(chave):
    s = open(FONTE_LAUNCHER, encoding='utf-8', newline='').read()
    ini, fim = s.index(MARCA_INICIO), s.index(MARCA_FIM)
    nl = '\r\n' if '\r\n' in s else '\n'
    linha = f'{MARCA_INICIO}{nl}    public const string ChavePublica = "{xml_publica(chave)}";{nl}    '
    s = s[:ini] + linha + s[fim:]
    open(FONTE_LAUNCHER, 'w', encoding='utf-8', newline='').write(s)


def cmd_chave():
    from Crypto.PublicKey import RSA
    destino = caminho_chave()
    if os.path.exists(destino):
        raise SystemExit(f'já existe uma chave em {destino}; apague-a à mão se quiser mesmo trocar (os launchers '
                         'já distribuídos deixam de aceitar o catálogo)')
    os.makedirs(os.path.dirname(destino), exist_ok=True)
    chave = RSA.generate(3072)
    with open(destino, 'wb') as f:
        f.write(chave.export_key('PEM'))
    gravar_publica_no_launcher(chave.publickey())
    print('chave privada criada em', destino, '(fora do repositório; guarde uma cópia)')
    print('chave pública gravada em launcher/src/TraducoesPTBR.cs: recompile o launcher')


def ler_catalogo():
    if not os.path.exists(CATALOGO):
        return {'formato': 1, 'repositorio': REPOSITORIO, 'jogos': {}}
    with open(CATALOGO, encoding='utf-8') as f:
        return json.load(f)


def gravar_catalogo(cat):
    cat['gerado_em'] = datetime.datetime.now().replace(microsecond=0).isoformat()
    dados = (json.dumps(cat, ensure_ascii=False, indent=2) + '\n').encode('utf-8')
    with open(CATALOGO, 'wb') as f:
        f.write(dados)
    assinar(dados)


def assinar(dados):
    from Crypto.Hash import SHA256
    from Crypto.Signature import pkcs1_15
    sig = pkcs1_15.new(carregar_chave()).sign(SHA256.new(dados))
    with open(ASSINATURA, 'w', encoding='ascii', newline='\n') as f:
        f.write(base64.b64encode(sig).decode() + '\n')
    print('catalogo.json assinado')


def conferir_assinatura():
    from Crypto.Hash import SHA256
    from Crypto.Signature import pkcs1_15
    dados = open(CATALOGO, 'rb').read()
    sig = base64.b64decode(open(ASSINATURA, encoding='ascii').read().strip())
    pkcs1_15.new(carregar_chave().publickey()).verify(SHA256.new(dados), sig)


def versao_chave(v):
    return tuple(int(x) for x in re.findall(r'\d+', v or '0'))


def cmd_pacote(jogo_id):
    pasta = JOGOS.get(jogo_id) or sys.exit(f'jogo desconhecido: {jogo_id} (conhecidos: {", ".join(JOGOS)})')
    base = os.path.join(RAIZ, pasta)
    man_p = os.path.join(base, 'manifest.json')
    if not os.path.exists(man_p):
        raise SystemExit(f'{pasta}/manifest.json não existe: monte o pacote primeiro')
    info = json.load(open(os.path.join(base, 'traducao.json'), encoding='utf-8'))
    man = json.load(open(man_p, encoding='utf-8'))
    blobs = set()
    for f in man['files']:
        if f.get('ranges'):
            blobs.update(r['blob'] for r in f['ranges'])
        else:
            blobs.add(f.get('blob') or f['path'])
    faltando = [b for b in blobs if not os.path.exists(os.path.join(base, 'payload', b))]
    if faltando:
        raise SystemExit(f'{len(faltando)} arquivos do payload faltando (ex.: {faltando[0]}): monte o pacote de novo')

    os.makedirs(DIST, exist_ok=True)
    nome = f'{pasta}-v{info["traducao"]}.zip'
    destino = os.path.join(DIST, nome)
    temp = destino + '.tmp'
    extras = [n for n in ('manifest.json', 'traducao.json', 'icone.png') if os.path.exists(os.path.join(base, n))]
    with zipfile.ZipFile(temp, 'w', zipfile.ZIP_DEFLATED, compresslevel=6) as z:
        for n in extras:
            z.write(os.path.join(base, n), f'{pasta}/{n}')
        if os.path.exists(os.path.join(base, 'README.md')):   # com nome em português e links para o GitHub
            z.writestr(f'{pasta}/LEIA-ME.md', leia_me_para_zip(os.path.join(base, 'README.md'), pasta))
        for i, b in enumerate(sorted(blobs), 1):
            z.write(os.path.join(base, 'payload', b), f'{pasta}/payload/{b}')
            if i % 500 == 0:
                print(f'  {i}/{len(blobs)} arquivos', flush=True)
    os.replace(temp, destino)

    tag = f'{jogo_id}-v{info["traducao"]}'
    entrada = {
        'traducao': info['traducao'],
        'jogo': info.get('jogo'),
        'atualizado_em': info.get('atualizado_em'),
        'conteudo': info.get('conteudo', ''),
        'tag': tag,
        'url': f'https://github.com/{REPOSITORIO}/releases/download/{tag}/{nome}',
        'tamanho': os.path.getsize(destino),
        'sha256': sha256_arquivo(destino),
        'manifest_sha256': sha256_arquivo(man_p),
        'indices': {i['path']: i['sha256'] for i in man.get('indexes') or []},
    }
    cat = ler_catalogo()
    lista = [e for e in cat['jogos'].get(jogo_id, []) if e['traducao'] != info['traducao']]
    lista.append(entrada)
    cat['jogos'][jogo_id] = sorted(lista, key=lambda e: versao_chave(e['traducao']), reverse=True)
    gravar_catalogo(cat)
    print(f'{nome}: {entrada["tamanho"] / 1e6:.1f} MB, sha256 {entrada["sha256"]}')
    print(f'próximo passo: python launcher/release.py publicar {jogo_id}; depois commite catalogo.json e catalogo.sig')


def versao_launcher():
    m = re.search(r'VersaoAtual\s*=\s*"([^"]+)"', open(FONTE_LAUNCHER, encoding='utf-8').read())
    return m.group(1)


def cmd_launcher():
    exe = os.path.join(RAIZ, 'TraducoesPTBR.exe')
    if not os.path.exists(exe):
        raise SystemExit('TraducoesPTBR.exe não existe: compile o launcher primeiro')
    os.makedirs(DIST, exist_ok=True)
    nome = f'TraducoesPTBR-v{versao_launcher()}.zip'
    destino = os.path.join(DIST, nome)
    with zipfile.ZipFile(destino, 'w', zipfile.ZIP_DEFLATED) as z:
        z.write(exe, 'TraducoesPTBR.exe')
        z.writestr('LEIA-ME.md', leia_me_para_zip(os.path.join(RAIZ, 'README.md')))   # nome em português, links para o GitHub
    print(f'{nome}: {os.path.getsize(destino) / 1e6:.2f} MB (tag sugerida: v{versao_launcher()})')


def cmd_conferir():
    conferir_assinatura()
    print('assinatura do catálogo: ok')
    for jogo_id, lista in ler_catalogo()['jogos'].items():
        for e in lista:
            local = os.path.join(DIST, e['url'].rsplit('/', 1)[1])
            estado = 'não está em dist/'
            if os.path.exists(local):
                estado = 'ok' if sha256_arquivo(local) == e['sha256'] else 'SHA-256 DIFERENTE'
            print(f'  {jogo_id} v{e["traducao"]} (jogo {e["jogo"]}): {estado}')


def cmd_publicar(jogo_id):
    cat = ler_catalogo()
    lista = cat['jogos'].get(jogo_id) or sys.exit(f'{jogo_id} não está no catálogo: rode "pacote {jogo_id}" antes')
    e = lista[0]
    local = os.path.join(DIST, e['url'].rsplit('/', 1)[1])
    if not os.path.exists(local) or sha256_arquivo(local) != e['sha256']:
        raise SystemExit(f'{local} ausente ou diferente do catálogo: rode "pacote {jogo_id}" de novo')
    titulo = f'{JOGOS[jogo_id]} PT-BR v{e["traducao"]} (jogo {e["jogo"]})'
    nota = f'Pacote da tradução para o launcher Traduções PT-BR. O launcher baixa este arquivo sozinho.\n\n{e["conteudo"]}'
    cmd = ['gh', 'release', 'create', e['tag'], local, '--repo', REPOSITORIO, '--title', titulo, '--notes', nota]
    print('executando:', ' '.join(cmd[:4]), '...')
    subprocess.run(cmd, check=True)
    print('publicado. Commite e envie catalogo.json e catalogo.sig para o launcher enxergar a versão nova.')


def main():
    args = sys.argv[1:]
    if not args:
        raise SystemExit(__doc__)
    cmd = args[0]
    if cmd == 'chave':
        cmd_chave()
    elif cmd == 'pacote' and len(args) == 2:
        cmd_pacote(args[1])
    elif cmd == 'launcher':
        cmd_launcher()
    elif cmd == 'assinar':
        assinar(open(CATALOGO, 'rb').read())
    elif cmd == 'conferir':
        cmd_conferir()
    elif cmd == 'publicar' and len(args) == 2:
        cmd_publicar(args[1])
    else:
        raise SystemExit(__doc__)


if __name__ == '__main__':
    main()
