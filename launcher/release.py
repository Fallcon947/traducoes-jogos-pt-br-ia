"""Releases: ZIP de cada jogo, ZIP do launcher e o catálogo assinado que o launcher consulta.

Rode a partir da raiz do repositório, com o Python 3.14 do projeto (requirements.txt):

  python launcher/release.py chave              # cria o par de chaves (uma vez) e grava a pública no launcher
  python launcher/release.py compilar           # compila launcher/src/*.cs em TraducoesPTBR.exe (csc do .NET 4)
  python launcher/release.py preparar pgr [--versao 1.3]
                                                # confere o que falta antes de "pacote" (e troca a versão)
  python launcher/release.py pacote pgr         # dist/PGR-v<versão>.zip + entrada em catalogo.json (assinado)
  python launcher/release.py launcher           # dist/TraducoesPTBR-v<versão>.zip (exe + LEIA-ME) + entrada "launcher"
                                                # em catalogo.json (assinado)
  python launcher/release.py assinar            # assina de novo o catalogo.json (depois de editá-lo à mão)
  python launcher/release.py conferir           # confere a assinatura e os ZIPs de dist/ citados no catálogo
  python launcher/release.py publicar pgr       # cria o release <id>-v<versão> no GitHub com o ZIP (usa o gh)
  python launcher/release.py publicar launcher --notas notas.md
                                                # cria o release v<versão> do launcher com o ZIP (usa o gh)

Como funciona:
- o pacote de cada jogo vai num release próprio do GitHub (tag "pgr-v1.0", "czn-v0.1"...), com um ZIP que
  contém a pasta do jogo (<Pasta>/manifest.json, payload/, traducao.json, README.md como LEIA-ME.md com links para o GitHub, icone.png);
- catalogo.json (na raiz, no git) lista para cada jogo as versões publicadas: versão da tradução, versão do
  jogo, data da última atualização da tradução (atualizado_em, do traducao.json), endereço e SHA-256 do ZIP, SHA-256 do manifest e os índices do jogo que o pacote exige;
- a entrada "launcher" do catálogo traz a versão mais recente do launcher (endereço, tamanho e SHA-256 do ZIP e
  SHA-256 do exe): a partir da v1.8, o launcher baixa, confere e troca o próprio exe por ela;
- catalogo.sig é a assinatura RSA (PKCS#1 v1.5, SHA-256) do catalogo.json, em base64. O launcher só aceita
  um catálogo com assinatura válida pela chave pública embutida nele, e só aceita um pacote baixado cujo
  ZIP e manifest batem com o catálogo;
- a chave privada fica fora do repositório, no caminho de CATALOGO_CHAVE_PRIVADA (.env). Sem ela não dá para
  publicar versões novas: guarde uma cópia em lugar seguro.

O launcher aceita o pacote ao lado do exe se o SHA-256 do manifest estiver no catalogo.json ao lado dele (assinado)
ou no catálogo baixado: depois de "pacote", o launcher do repositório já aplica a versão nova, sem recompilar.

Depois de "pacote" e "publicar", commite e envie catalogo.json e catalogo.sig: o launcher lê o catálogo da
branch main do GitHub.
"""
import base64
import datetime
import hashlib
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
FONTES_LAUNCHER = os.path.join(RAIZ, 'launcher', 'src')
FONTE_CHAVE = os.path.join(FONTES_LAUNCHER, 'Catalogo.cs')          # Catalogos.ChavePublica
FONTE_VERSAO = os.path.join(FONTES_LAUNCHER, 'Atualizacoes.cs')     # Atualizacoes.VersaoAtual
CSC = r'C:\Windows\Microsoft.NET\Framework64\v4.0.30319\csc.exe'
REPOSITORIO = 'Fallcon947/traducoes-jogos-pt-br-ia'
# id do launcher -> pasta do jogo no repositório (a mesma de Jogo.Pasta)
JOGOS = {'pgr': 'PGR', 'czn': 'ChaosZeroNightmare'}
MARCA_INICIO, MARCA_FIM = '// <chave-publica>', '// </chave-publica>'


def _ambiente():
    if RAIZ not in sys.path:
        sys.path.append(RAIZ)
    from common import ambiente
    return ambiente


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
    s = open(FONTE_CHAVE, encoding='utf-8', newline='').read()
    ini, fim = s.index(MARCA_INICIO), s.index(MARCA_FIM)
    nl = '\r\n' if '\r\n' in s else '\n'
    linha = f'{MARCA_INICIO}{nl}    public const string ChavePublica = "{xml_publica(chave)}";{nl}    '
    s = s[:ini] + linha + s[fim:]
    open(FONTE_CHAVE, 'w', encoding='utf-8', newline='').write(s)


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
    print('chave pública gravada em launcher/src/Catalogo.cs: recompile o launcher (release.py compilar)')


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
    m = re.search(r'VersaoAtual\s*=\s*"([^"]+)"', open(FONTE_VERSAO, encoding='utf-8').read())
    return m.group(1)


def cmd_compilar():
    """Compila todos os launcher/src/*.cs em TraducoesPTBR.exe, na raiz."""
    if not os.path.exists(CSC):
        raise SystemExit(f'compilador não encontrado: {CSC} (vem com o .NET Framework 4 do Windows)')
    fontes = sorted(n for n in os.listdir(FONTES_LAUNCHER) if n.endswith('.cs'))
    cmd = [CSC, '-nologo', '-target:winexe', '-optimize+', '-codepage:65001',
           '-win32icon:' + os.path.join('..', 'assets', 'launcher.ico'), '-out:' + os.path.join(RAIZ, 'TraducoesPTBR.exe'),
           '-r:System.Web.Extensions.dll', '-r:System.Windows.Forms.dll', '-r:System.Drawing.dll',
           '-r:System.IO.Compression.dll'] + fontes
    r = subprocess.run(cmd, cwd=FONTES_LAUNCHER)
    if r.returncode:
        raise SystemExit('a compilação falhou')
    print(f'TraducoesPTBR.exe compilado ({len(fontes)} arquivos, launcher v{versao_launcher()})')


def cmd_preparar(jogo_id, versao=None):
    """Confere o que falta para publicar a tradução de um jogo; com --versao, troca a versão no traducao.json."""
    pasta = JOGOS.get(jogo_id) or sys.exit(f'jogo desconhecido: {jogo_id} (conhecidos: {", ".join(JOGOS)})')
    base = os.path.join(RAIZ, pasta)
    caminho_info = os.path.join(base, 'traducao.json')
    info = json.load(open(caminho_info, encoding='utf-8'))
    if versao:
        info['traducao'] = versao
        with open(caminho_info, 'w', encoding='utf-8', newline='\n') as f:
            f.write(json.dumps(info, ensure_ascii=False, indent=2) + '\n')
        print(f'{pasta}/traducao.json: versão da tradução = {versao}')
    v = info['traducao']
    publicadas = [e['traducao'] for e in ler_catalogo()['jogos'].get(jogo_id, [])]
    ok = True

    def item(certo, texto, dica=''):
        nonlocal ok
        ok &= bool(certo)
        print(('  [ok]    ' if certo else '  [falta] ') + texto + ('' if certo or not dica else f' -> {dica}'))

    print(f'{pasta} v{v} (jogo {info.get("jogo")}, atualizado em {info.get("atualizado_em")}):')
    maior = max(publicadas, key=versao_chave) if publicadas else None
    item(not maior or versao_chave(v) > versao_chave(maior) or v == maior,
         f'versão nova (no catálogo: {", ".join(publicadas) or "nenhuma"})', 'use --versao <nova>')
    if v in publicadas:
        print(f'  [aviso] a v{v} já está no catálogo: "pacote" substitui a entrada (republicação da mesma versão)')
    man_p = os.path.join(base, 'manifest.json')
    item(os.path.exists(man_p), 'manifest.json montado', 'aplicar.py --gravar (PGR) ou montar.py (CZN)')
    if os.path.exists(man_p):
        man = json.load(open(man_p, encoding='utf-8'))
        blobs = {r['blob'] for f in man['files'] for r in f.get('ranges') or []} | \
                {f.get('blob') or f['path'] for f in man['files'] if not f.get('ranges')}
        falta = [b for b in blobs if not os.path.exists(os.path.join(base, 'payload', b))]
        item(not falta, f'payload completo ({len(blobs)} arquivos)', 'monte o pacote de novo')
        idade = os.path.getmtime(man_p)
        textos = [os.path.join(r, n) for r, _, ns in os.walk(os.path.join(base, 'textos')) for n in ns]
        mais_novo = max((os.path.getmtime(t) for t in textos), default=0)
        item(mais_novo <= idade, 'pacote montado depois da última mudança em textos/', 'monte o pacote de novo')
    leia = open(os.path.join(base, 'README.md'), encoding='utf-8').read()
    item(f'v{v}' in leia.split('\n', 1)[0], f'título do {pasta}/README.md com v{v}')
    item(f'v{v})' in leia or f'v{v}:' in leia, f'mudanças da v{v} no {pasta}/README.md')
    raiz = open(os.path.join(RAIZ, 'README.md'), encoding='utf-8').read()
    linha = next((l for l in raiz.splitlines() if f'progresso:{pasta}' in l), '')
    item(f'v{v},' in linha, f'linha do jogo no README.md da raiz com v{v}')
    item(bool(info.get('conteudo')), 'campo "conteudo" do traducao.json preenchido')
    sujo = subprocess.run(['git', 'status', '--porcelain', '--', pasta + '/textos'], cwd=RAIZ,
                          capture_output=True, text=True).stdout.strip()
    item(not sujo, 'textos/ sem mudanças fora do git', 'commite antes de publicar')
    print('pronto: rode "pacote", depois "publicar", e commite catalogo.json e catalogo.sig' if ok
          else 'corrija o que falta e rode "preparar" de novo')
    return ok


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
    v = versao_launcher()
    print(f'{nome}: {os.path.getsize(destino) / 1e6:.2f} MB (tag: v{v})')
    # entrada "launcher" do catálogo: os launchers a partir da v1.8 se atualizam sozinhos por ela
    cat = ler_catalogo()
    cat['launcher'] = {'versao': v, 'tag': f'v{v}',
                       'url': f'https://github.com/{REPOSITORIO}/releases/download/v{v}/{nome}',
                       'sha256': sha256_arquivo(destino), 'tamanho': os.path.getsize(destino),
                       'exe_sha256': sha256_arquivo(exe)}
    gravar_catalogo(cat)
    print(f'próximo passo: python launcher/release.py publicar launcher --notas <arquivo>; depois commite catalogo.json e catalogo.sig')


def cmd_publicar_launcher(notas):
    e = ler_catalogo().get('launcher') or sys.exit('o catálogo não tem a entrada do launcher: rode "launcher" antes')
    local = os.path.join(DIST, e['url'].rsplit('/', 1)[1])
    if not os.path.exists(local) or sha256_arquivo(local) != e['sha256']:
        raise SystemExit(f'{local} ausente ou diferente do catálogo: rode "launcher" de novo')
    cmd = ['gh', 'release', 'create', e['tag'], local, '--repo', REPOSITORIO,
           '--title', f'Traduções PT-BR — launcher v{e["versao"]}', '--notes-file', notas]
    print('executando:', ' '.join(cmd[:4]), '...')
    subprocess.run(cmd, check=True)
    print('publicado. Commite e envie catalogo.json e catalogo.sig: os launchers v1.8+ se atualizam por ele.')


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
    elif cmd == 'compilar':
        cmd_compilar()
    elif cmd == 'preparar' and len(args) >= 2:
        v = args[args.index('--versao') + 1] if '--versao' in args else None
        sys.exit(0 if cmd_preparar(args[1], v) else 1)
    elif cmd == 'assinar':
        assinar(open(CATALOGO, 'rb').read())
    elif cmd == 'conferir':
        cmd_conferir()
    elif cmd == 'publicar' and len(args) == 4 and args[1] == 'launcher' and args[2] == '--notas':
        cmd_publicar_launcher(args[3])
    elif cmd == 'publicar' and len(args) == 2:
        cmd_publicar(args[1])
    else:
        raise SystemExit(__doc__)


if __name__ == '__main__':
    main()
