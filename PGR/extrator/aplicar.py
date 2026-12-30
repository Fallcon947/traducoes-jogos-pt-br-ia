"""Monta o pacote (payload/ + manifest.json) a partir de textos/ e recursos/ sobre os originais do jogo.

Uso:
  python extrator/aplicar.py "<pasta do jogo>"            # simulação: monta e confere, não grava
  python extrator/aplicar.py "<pasta do jogo>" --gravar   # grava os bundles, o manifest e apaga blobs sem uso
  opções: --tudo (remonta todos os bundles, não só os que mudaram)

Para cada bundle com textos (traducao/indice.json diz onde está cada tabela; prefabs trazem o bundle no nome):
  - lê o original do jogo (se o arquivo instalado for o traduzido, usa a cópia do launcher em
    .PGR_PTBR_Backup_v4.9/original);
  - troca cada célula pelo PT, só se o EN da célula ainda for o registrado em textos/ (senão conta como
    "desatualizado": rode atualizar.py depois de uma atualização do jogo);
  - aplica os recursos de recursos/indice.json (imagens, script do player de vídeo);
  - confere o bundle remontado.
Cenas no formato novo (client/movie/drama) trocam a lista de textos (textos.gravar_drama).
Bundles que o jogo confere por CRC (matrixmanifest, desde a 7.0.0) travam o jogo se remontados com o CRC antigo:
o pacote leva também o matrixmanifest com o CRC deles zerado (0 = não confere; zerar_crcs).
As legendas gravadas nos vídeos (textos/videos/) viram TSV em PGR-PTBR/Legendas/ (legendas_dos_videos).
Um bundle de document/ igual ao de resource/ vai nas duas pastas, com o de resource/ como referência: nem toda
instalação tem a cópia de document/ (copias_de_fabrica).
Bundles que o índice do jogo não lista (sobras de versões antigas) ficam de fora (no_indice).
Bundles cujo original no disco não tem o SHA-1 do índice do jogo (cópias antigas) ficam de fora.
Só os bundles cujo original ou textos mudaram são remontados (traducao/montagem.json guarda a impressão).
Só lê a pasta do jogo; nunca grava nela.
"""
import collections, hashlib, json, os, re, shutil, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import textos as T

PREF = 'PGR_Data/StreamingAssets/'
BACKUP_LAUNCHER = '.PGR_PTBR_Backup_v4.9'
RECURSOS = os.path.join(T.RAIZ, 'recursos')
PAYLOAD = os.path.join(T.RAIZ, 'payload')
MONTAGEM = os.path.join(T.TRADUCAO, 'montagem.json')
NUCLEOS = max(2, (os.cpu_count() or 4) - 2)
sha = lambda b: hashlib.sha256(b).hexdigest()


def versao_jogo(jogo):
    """Versão instalada do PGR, de version.json ({package_version:4.9.1}, sem aspas); a mesma que o launcher lê."""
    try:
        m = re.search(r'package_version\W*([0-9][0-9.]*)', open(os.path.join(jogo, 'version.json'), encoding='utf-8').read())
        return m.group(1) if m else None
    except OSError:
        return None


def _traducao():
    """common/traducao.py (traducao.json da pasta do jogo no repositório)."""
    if os.path.dirname(T.RAIZ) not in sys.path:
        sys.path.append(os.path.dirname(T.RAIZ))
    from common import traducao
    return traducao


def hashes_nossos(jogo, man):
    """Hashes de arquivos traduzidos: os do manifest (atuais e anteriores) e os que o launcher gravou no jogo
    (diário do backup; inclui os de versões que já saíram do pacote, que o launcher não restaura). Um hash
    igual ao do original (bundle que o pacote devolve ao original) não conta."""
    r = {f['patched_sha256'] for f in man['files'] if f['patched_sha256'] != f.get('baseline_sha256')}
    r |= {p['patched_sha256'] for p in man.get('previous_files', [])}
    diario = os.path.join(jogo, BACKUP_LAUNCHER, 'journal.json')
    if os.path.exists(diario):
        for e in json.load(open(diario, encoding='utf-8')).get('files', []):
            if e.get('patched_sha256') and e.get('patched_sha256') != e.get('sha256'):
                r.add(e['patched_sha256'])
    return r - {f['baseline_sha256'] for f in man['files'] if f.get('baseline_sha256')}


def original(jogo, path, nossos):
    """Bytes do arquivo original do jogo. nossos = hashes de arquivos traduzidos (atuais e anteriores)."""
    raw = open(os.path.join(jogo, path), 'rb').read()
    if sha(raw) not in nossos:
        return raw
    bk = os.path.join(jogo, BACKUP_LAUNCHER, 'original', path)
    if os.path.exists(bk):
        raw = open(bk, 'rb').read()
        if sha(raw) not in nossos:
            return raw
    raise RuntimeError('original indisponível (instalado o traduzido e sem backup do launcher): ' + path)


def matrix(jogo, nossos=frozenset()):
    """(bundles do jogo, bundles que ele confere por CRC), pelo matrixmanifest (bundle sem extensão em
    <document|resource>/matrix, lista [nomes, ..., crcs, ...]). CRC 0 = não confere. A partir da 7.0.0, um bundle
    com CRC remontado faz o jogo travar em "Initializing game" (log: XBundle Load failed (BadCrc)). Um .uab que não
    está na lista é sobra de versão antiga (ex.: reposto do backup ao restaurar) e o jogo não o usa.
    Com nossos (hashes_nossos), lê o matrixmanifest original: o instalado pela tradução tem os CRCs zerados."""
    import msgpack
    from bundle_pgr import abrir
    todos = set(); r = set()
    for pasta in ('document/matrix', 'resource/matrix'):
        d = os.path.join(jogo, PREF + pasta)
        if not os.path.isdir(d):
            continue
        for n in os.listdir(d):
            if '.' in n or n in ('index', 'InPkgIndex'):
                continue
            try:
                env = abrir(original(jogo, PREF + pasta + '/' + n, nossos))
                obj = dict(env.container.items()).get('assets/temp/matrix/matrixmanifest.bytes')
            except Exception:
                continue
            if obj is None:
                continue
            m = msgpack.unpackb(obj.read().m_Script.encode('utf-8', 'surrogateescape'), raw=True, strict_map_key=False)
            todos |= {nome.decode() for nome in m[0]}
            r |= {nome.decode() for nome, crc in zip(m[0], m[2]) if crc}
    if not todos:
        raise RuntimeError('matrixmanifest não encontrado no jogo: sem ele não dá para saber que bundles o jogo confere por CRC')
    return todos, r


MANIFESTO = 'assets/temp/matrix/matrixmanifest.bytes'
_ZERO = {1: b'\x00', 2: b'\xcc\x00', 3: b'\xcd\x00\x00', 5: b'\xce\x00\x00\x00\x00', 9: b'\xcf' + b'\x00' * 8}


def zerar_crcs(buf, nomes):
    """MessagePack do matrixmanifest com CRC 0 (não confere) nos bundles de nomes. Troca no lugar, com o 0 na
    mesma largura do valor antigo: o resto do arquivo fica byte a byte igual (reempacotar não volta idêntico)."""
    import msgpack
    u = msgpack.Unpacker(raw=True, strict_map_key=False, max_buffer_size=len(buf) + 1); u.feed(buf)
    u.read_array_header(); lista = u.unpack(); u.skip()                 # [0] nomes, [1] assets
    alvo = {n.encode() for n in nomes}; novo = bytearray(buf); feitos = set()
    for i in range(u.read_array_header()):                               # [2] CRCs, na ordem dos nomes
        s = u.tell(); v = u.unpack(); e = u.tell()
        if v and lista[i] in alvo:
            novo[s:e] = _ZERO[e - s]; feitos.add(lista[i].decode())
    novo = bytes(novo)
    assert len(novo) == len(buf)
    m = msgpack.unpackb(novo, raw=True, strict_map_key=False)
    assert all((c == 0) if n.decode() in feitos else True for n, c in zip(m[0], m[2]))
    return novo, feitos


def manifestos_sem_crc(jogo, nomes, nossos):
    """[(rel, original, bundle novo)] das cópias do matrixmanifest com o CRC dos bundles traduzidos zerado."""
    from bundle_pgr import abrir, arquivo_de
    from unitycn import BundleCN
    r = []
    for pasta in ('document/matrix', 'resource/matrix'):
        d = os.path.join(jogo, PREF + pasta)
        for n in (sorted(os.listdir(d)) if os.path.isdir(d) else []):
            if '.' in n or n in ('index', 'InPkgIndex'):
                continue
            rel = f'{pasta}/{n}'; raw = original(jogo, PREF + rel, nossos)
            env = abrir(raw); obj = dict(env.container.items()).get(MANIFESTO)
            if obj is None:
                continue
            ta = obj.read(); buf = ta.m_Script.encode('utf-8', 'surrogateescape')
            novo, feitos = zerar_crcs(buf, nomes)
            if not feitos:
                continue
            ta.m_Script = novo.decode('utf-8', 'surrogateescape'); ta.save()
            f = arquivo_de(obj)
            nos = {k: x.save() for k, x in env.file.files.items() if x is f}
            bundle = BundleCN(raw).montar(nos)
            confere = dict(abrir(bundle).container.items())[MANIFESTO].read().m_Script.encode('utf-8', 'surrogateescape')
            assert confere == novo, 'divergência no matrixmanifest'
            r.append((rel, raw, bundle))
    return r


def sha1_do_indice(jogo):
    """{bundle_rel: SHA-1 que o índice do jogo espera} (document/matrix/index e resource/matrix/InPkgIndex,
    MessagePack [{nome: ['', sha1, tamanho, ...]}, ...]). Um original no disco com outro SHA-1 é cópia antiga
    (ex.: reposta do backup ao restaurar) que o jogo não usa como está."""
    import msgpack
    from bundle_pgr import abrir
    r = {}
    for pasta, nome in (('document/matrix', 'index'), ('resource/matrix', 'InPkgIndex')):
        p = os.path.join(jogo, PREF + pasta, nome)
        if not os.path.exists(p):
            continue
        env = abrir(open(p, 'rb').read())
        b = next(o.read().m_Script.encode('utf-8', 'surrogateescape') for o in env.objects if o.type.name == 'TextAsset')
        for n, e in msgpack.unpackb(b, raw=True, strict_map_key=False)[0].items():
            r[pasta + '/' + n.decode()] = e[1].decode()
    return r


def no_indice(rels, esperado):
    """Só os bundles que o índice do jogo lista na pasta deles (esperado = sha1_do_indice). Os outros são sobras de
    versões antigas no disco de quem monta o pacote (o launcher as repõe do backup): o jogo não os usa, e uma
    instalação sem eles recusaria o pacote inteiro."""
    if not esperado:
        raise RuntimeError('índice do jogo não lido: sem ele não dá para saber que bundles toda instalação tem')
    return [r for r in rels if r in esperado]


def copias_de_fabrica(jogo, bases, nossos):
    """{rel em document/: rel em resource/} dos bundles de document/ cujo original é igual ao de resource/
    (bases = {rel: SHA-256 do original}). O jogo só precisa de uma das duas, e outra instalação pode não ter a de
    document/: o pacote traduz as duas e usa a de resource/, que toda instalação tem, como referência."""
    r = {}
    for rel, base in bases.items():
        res = rel.replace('document/', 'resource/', 1)
        if res == rel or res in bases or not os.path.exists(os.path.join(jogo, PREF + res)):
            continue
        if sha(original(jogo, PREF + res, nossos)) == base:
            r[rel] = res
    return r


def anotar_anteriores(prev, antigos, files):
    """Acrescenta a prev (previous_files) as traduções do manifest antigo que mudaram ou saíram do pacote: sem o
    hash delas, o launcher não reconhece o arquivo numa instalação que venha daquela versão."""
    vistos = {(p['path'], p['patched_sha256']) for p in prev}; novos = {f['path']: f['patched_sha256'] for f in files}
    for path, a in antigos.items():
        par = (path, a['patched_sha256'])
        if novos.get(path) != par[1] and par not in vistos:
            prev.append({'path': path, 'patched_sha256': par[1]}); vistos.add(par)


def por_bundle():
    """{bundle_rel: {container: {linha: {coluna: [EN, PT]}}}} só com o que tem PT diferente do EN."""
    ind = T.indice()['tabelas']; r = collections.defaultdict(dict); sem = []
    for _, chave, cont in T.todos():
        if chave.startswith(T.VIDEO):
            continue                 # legendas gravadas nos vídeos: viram TSV (legendas_dos_videos), não bundle
        linhas = {}
        for k, lin in cont.items():
            if k.startswith('_'):
                continue
            cols = {c: v for c, v in lin.items() if not c.startswith('_') and v[1] is not None and v[1] != v[0]}
            if cols:
                linhas[k] = cols
        if not linhas:
            continue
        if chave.startswith(T.PREFAB):
            r[chave[len(T.PREFAB):]][chave] = linhas
        elif chave in ind:
            for b in ind[chave]:
                r[b][chave] = linhas
        else:
            sem.append(chave)
    if sem:
        print('AVISO: containers sem bundle em traducao/indice.json:', len(sem), sem[:3])
    return r


def recursos():
    p = os.path.join(RECURSOS, 'indice.json')
    return json.load(open(p, encoding='utf-8')) if os.path.exists(p) else {'bundles': {}, 'arquivos': {}}


def legendas_dos_videos():
    """{<Id>.tsv: bytes} das legendas dos vídeos em textos/videos/ (legendas.json, em texto no .usm, e
    desenhadas.json, lidas da imagem), no formato de textos/legendas/: um arquivo por Id da VideoConfig, só para
    vídeos com ao menos uma fala traduzida (as outras falas vão em inglês, porque o player esconde a legenda do vídeo
    enquanto mostra a nossa). Um Id que tem legenda transcrita em textos/legendas/ fica com ela."""
    d = os.path.join(T.TEXTOS, 'videos')
    if not os.path.isdir(d):
        return {}
    manuais = set(T.indice().get('legendas', {}))
    r = {}; pares = {}

    def tsv(s):
        return s.replace('\r', '').replace('\t', ' ').replace('\n', '\\N').replace('\\n', '\\N')
    conteudo = [(n, chave, cont) for n in sorted(os.listdir(d)) if n.endswith('.json')
                for chave, cont in T.ler(os.path.join(d, n)).items()]
    for arquivo, chave, cont in conteudo:
        falas = [v for k, v in cont.items() if not k.startswith('_')]
        if not any(v['Text'][1] is not None for v in falas):
            continue
        for v in falas:
            en, pt = v['Text']
            if arquivo == 'legendas.json' and pt is not None and en.strip() and pt != en:
                pares.setdefault(tsv(en.strip()), tsv(pt))
        linhas = []
        for v in falas:
            ini, fim = v['_tempo'].split('-')
            txt = (v['Text'][1] if v['Text'][1] is not None else v['Text'][0]).replace('\r', '').replace('\n', '\\N').replace('\\n', '\\N')
            linhas.append(f'{ini}\t{fim}\t{txt}')
        for i in cont.get('_ids', '').split():
            if i + '.tsv' not in manuais:
                cab = f"# PGR PT-BR | {cont.get('_nome', '')} | VideoConfig {i}"
                r[i + '.tsv'] = ('\n'.join([cab] + linhas) + '\n').encode('utf-8')
    # tabela EN -> PT para os vídeos que o C# toca sem tela Lua (cenas novas): o vigia do xluavideomanager troca
    # o texto da legenda do próprio vídeo (SubtitlesText) pelo PT
    if pares:
        cab = '# PGR PT-BR | legendas gravadas nos vídeos: EN<tab>PT'
        r['_textos.tsv'] = ('\n'.join([cab] + [f'{en}\t{pt}' for en, pt in sorted(pares.items())]) + '\n').encode('utf-8')
    return r


def duracoes_dos_videos(jogo):
    """{'_duracoes.tsv': bytes}: Id<TAB>duração (s)<TAB>arquivo no disco<TAB>nome (MovieNNNNN.usm) de cada vídeo com legenda nossa
    (textos/legendas/ ou textos/videos/). Na história da 7.0.0 o C# toca o vídeo sem dizer o Id ao Lua: o vigia do xluavideomanager
    reconhece o vídeo pelo arquivo, se o achar no player, ou pela duração (GetCurMovieLength)."""
    import legendas_video as LV
    ids = {n[:-4] for n in list(T.indice().get('legendas', {})) + list(legendas_dos_videos()) if n[:1] != '_'}
    if not ids:
        return {}
    tit = LV.titulos(); linhas = set()
    for arq, nomes in LV.videos_do_manifesto(jogo).items():
        quais = {i for n in nomes for i, _ in tit.get(n, []) if i in ids}
        if not quais:
            continue
        caminho = next((c for c in (os.path.join(jogo, PREF + p, arq) for p in ('document/matrix', 'resource/matrix'))
                        if os.path.exists(c)), None)
        dur = LV.duracao(caminho) if caminho else None
        if dur:
            linhas.update(f'{i}\t{dur:.3f}\t{arq}\t{os.path.basename(nomes[0])}' for i in quais)
    cab = '# PGR PT-BR | vídeos com legenda transcrita: Id<tab>duração (s)<tab>arquivo no disco<tab>nome do vídeo'
    return {'_duracoes.tsv': ('\n'.join([cab] + sorted(linhas, key=lambda l: int(l.split('\t')[0]))) + '\n').encode('utf-8')}


def _ler(nome):
    return open(os.path.join(RECURSOS, nome), 'rb').read()


def montar(raw, conts, rec, cont):
    """Monta um bundle: troca células e textos de prefab, aplica recursos e confere."""
    from bundle_pgr import abrir, arquivo_de
    from editor_tabela import substituir_celulas
    from unitycn import BundleCN
    env = abrir(raw); alterados = set(); esperado = {}
    conteiner = dict(env.container.items())
    for c, linhas in conts.items():
        if c.startswith(T.PREFAB):
            continue
        obj = conteiner.get(c)
        if obj is None:
            cont['tabela ausente no jogo'] += 1; continue
        ta = obj.read(); buf = ta.m_Script.encode('utf-8', 'surrogateescape')
        if T.DRAMA in c:                               # cena no formato novo: troca na lista de textos
            atual = T.ler_drama(buf)
            if atual is None:
                cont['tabela ilegível'] += 1; continue
            trocas = {}
            for k, cols in linhas.items():
                en, pt = cols.get('Text', (None, None))
                if not k.isdigit() or int(k) >= len(atual) or atual[int(k)] != en:
                    cont['desatualizado'] += 1; continue
                trocas[int(k)] = pt
            novo = T.gravar_drama(buf, lambda i, v: trocas.get(i))
            assert T.ler_drama(novo) == [trocas.get(i, v) for i, v in enumerate(atual)]
            cont['células'] += len(trocas)
            if novo != buf:
                ta.m_Script = novo.decode('utf-8', 'surrogateescape'); ta.save(); alterados.add(arquivo_de(obj))
                esperado[c] = novo
            continue
        tab = T.ler_tabela(buf)
        if tab is None:
            cont['tabela ilegível'] += 1; continue
        cab, lin = tab
        ks = T.chaves_linhas(lin); pos = {k: i for i, k in enumerate(ks)}; trocas = {}
        for k, cols in linhas.items():
            i = pos.get(k)
            for col, (en, pt) in cols.items():
                j = cab.index(col) if i is not None and col in cab else None
                if j is None or lin[i][j] != en:
                    cont['desatualizado'] += 1; continue
                trocas[(i, col)] = (en, pt)
        def troca(i, col, v, trocas=trocas):
            t = trocas.get((i, col))
            return t[1] if t and t[0] == v else None
        novo = substituir_celulas(buf, troca, cont)
        if novo != buf:
            ta.m_Script = novo.decode('utf-8', 'surrogateescape'); ta.save(); alterados.add(arquivo_de(obj))
            esperado[c] = novo
    pref = {}
    for c, linhas in conts.items():
        if c.startswith(T.PREFAB):
            pref.update({int(k): cols['m_Text'] for k, cols in linhas.items() if 'm_Text' in cols})
    if pref:
        for obj in env.objects:
            if obj.type.name != 'MonoBehaviour' or obj.path_id not in pref:
                continue
            en, pt = pref.pop(obj.path_id)
            t = obj.read_typetree()
            if t.get('m_Text') != en:
                cont['desatualizado'] += 1; continue
            t['m_Text'] = pt; obj.save_typetree(t); alterados.add(arquivo_de(obj)); cont['telas'] += 1
        cont['desatualizado'] += len(pref)
    for c, nome in (rec or {}).get('textassets', {}).items():
        obj = conteiner[c]; ta = obj.read()
        ta.m_Script = _ler(nome).decode('utf-8', 'surrogateescape'); ta.save(); alterados.add(arquivo_de(obj))
        cont['recursos'] += 1
    nos = {n: f.save() for n, f in env.file.files.items() if f in alterados}
    for n, nome in (rec or {}).get('nos', {}).items():
        nos[n] = _ler(nome); cont['recursos'] += 1
    if not nos:
        return None
    bundle = BundleCN(raw).montar(nos)
    for c, obj in abrir(bundle).container.items():
        if c in esperado:
            assert obj.read().m_Script.encode('utf-8', 'surrogateescape') == esperado[c], 'divergência em ' + c
    return bundle


def _impressao(conts, rec, h_orig):
    # o conteúdo dos recursos entra na impressão: trocar um arquivo de recursos/ remonta o bundle
    arqs = sorted(set((rec or {}).get('nos', {}).values()) | set((rec or {}).get('textassets', {}).values()))
    hs = {n: sha(_ler(n)) for n in arqs}
    return sha(json.dumps([h_orig, conts, rec, hs], sort_keys=True, ensure_ascii=False).encode('utf-8'))[:20]


def _um(args):
    jogo, rel, conts, rec, nossos, anterior, saida_ant, gravar, crc, sha1_ok = args
    cont = collections.Counter()
    try:
        raw = original(jogo, PREF + rel, nossos)
    except FileNotFoundError:
        cont['bundle ausente no jogo'] += 1      # o jogo removeu o bundle (tela de evento antigo): fica fora
        return rel, None, None, None, cont
    if sha1_ok and hashlib.sha1(raw).hexdigest() != sha1_ok:
        cont['original antigo no disco (fica fora)'] += 1
        return rel, None, None, None, cont
    if crc:
        cont['conferido por CRC (CRC zerado no matrixmanifest)'] += 1
    ho = sha(raw); imp = _impressao(conts, rec, ho)
    if anterior == imp and saida_ant and os.path.exists(os.path.join(PAYLOAD, 'objects', saida_ant + '.uab')):
        return rel, ho, imp, None, cont
    bundle = montar(raw, conts, rec, cont)
    if bundle is None:
        return rel, ho, imp, None, cont
    hn = sha(bundle)
    if gravar:
        open(os.path.join(PAYLOAD, 'objects', hn + '.uab'), 'wb').write(bundle)
    return rel, ho, imp, (hn, len(bundle)), cont


def main():
    jogo = sys.argv[1]; gravar = '--gravar' in sys.argv; tudo = '--tudo' in sys.argv
    limpar = '--sem-limpeza' not in sys.argv
    man_p = os.path.join(T.RAIZ, 'manifest.json'); man = json.load(open(man_p, encoding='utf-8'))
    antigos = {f['path']: f for f in man['files']}
    nossos = hashes_nossos(jogo, man)
    mont = {} if tudo or not os.path.exists(MONTAGEM) else json.load(open(MONTAGEM, encoding='utf-8'))
    pb = por_bundle(); rec = recursos()
    for b in rec['bundles']:
        pb.setdefault(b, {})
    _, crcs = matrix(jogo, nossos); esperado = sha1_do_indice(jogo)
    tarefas = []; usados = no_indice(sorted(pb), esperado)
    print('sobras fora do índice do jogo (ficam fora do pacote):', len(pb) - len(usados))
    for rel in usados:
        m = mont.get(PREF + rel, {}); a = antigos.get(PREF + rel)
        saida = m.get('saida') if a and a['patched_sha256'] == m.get('saida') else None
        crc = os.path.basename(rel) in crcs
        tarefas.append((jogo, rel, pb[rel], rec['bundles'].get(rel), nossos, m.get('impressao'), saida, gravar, crc,
                        esperado.get(rel)))
    print('bundles com tradução:', len(tarefas), flush=True)
    os.makedirs(os.path.join(PAYLOAD, 'objects'), exist_ok=True)
    import multiprocessing as mp
    novos = {}; total = collections.Counter(); iguais = 0
    with mp.Pool(NUCLEOS) as pool:
        for k, (rel, ho, imp, res, cont) in enumerate(pool.imap_unordered(_um, tarefas, chunksize=2), 1):
            total.update(cont)
            if res is None and imp is not None and imp == mont.get(PREF + rel, {}).get('impressao'):
                iguais += 1; res = (antigos[PREF + rel]['patched_sha256'], antigos[PREF + rel]['size'])
            if res:
                novos[rel] = (ho, imp, res)
            if k % 200 == 0:
                print(f'  {k}/{len(tarefas)}', flush=True)
    print('montados:', len(novos) - iguais, '| sem mudança:', iguais, '| contagem:', dict(total))

    # manifest novo
    files = []; fabrica = copias_de_fabrica(jogo, {rel: v[0] for rel, v in novos.items()}, nossos)
    for rel, (ho, imp, (hn, tam)) in sorted(novos.items()):
        for path in [rel] + ([fabrica[rel]] if rel in fabrica else []):
            files.append(dict(path=PREF + path, source=PREF + fabrica.get(rel, rel), baseline_sha256=ho,
                              original_sha256=ho, patched_sha256=hn, blob=f'objects/{hn}.uab', size=tam))
    if fabrica:
        print('iguais em document/ e resource/ (vão nas duas):', len(fabrica))
    # bundles conferidos por CRC que traduzimos: o matrixmanifest vai com o CRC deles zerado (0 = não confere)
    zerar = {os.path.basename(rel) for rel in novos if os.path.basename(rel) in crcs}
    if zerar:
        for rel, raw, bundle in manifestos_sem_crc(jogo, zerar, nossos):
            ho, hn = sha(raw), sha(bundle)
            if gravar:
                open(os.path.join(PAYLOAD, 'objects', hn + '.uab'), 'wb').write(bundle)
            files.append(dict(path=PREF + rel, source=PREF + rel, baseline_sha256=ho, original_sha256=ho,
                              patched_sha256=hn, blob=f'objects/{hn}.uab', size=len(bundle)))
        print('matrixmanifest com CRC zerado para:', sorted(zerar))
    blobs_extra = {}
    for nome, src in sorted(T.indice().get('legendas', {}).items()):
        dados = open(os.path.join(T.TEXTOS, 'legendas', nome), 'rb').read(); h = sha(dados)
        files.append(dict(path='PGR-PTBR/Legendas/' + nome, source=PREF + src, blob=f'objects/{h}.tsv', size=len(dados),
                          baseline_sha256=sha(original(jogo, PREF + src, nossos)), original_sha256=None,
                          patched_sha256=h))
        blobs_extra[f'objects/{h}.tsv'] = dados
    ref = next(iter(T.indice().get('legendas', {}).values()), None)     # bundle de referência das legendas
    for nome, dados in sorted({**legendas_dos_videos(), **duracoes_dos_videos(jogo)}.items()):
        h = sha(dados)
        files.append(dict(path='PGR-PTBR/Legendas/' + nome, source=PREF + ref, blob=f'objects/{h}.tsv', size=len(dados),
                          baseline_sha256=sha(original(jogo, PREF + ref, nossos)), original_sha256=None,
                          patched_sha256=h))
        blobs_extra[f'objects/{h}.tsv'] = dados
    for path, nome in sorted(rec['arquivos'].items()):
        dados = _ler(nome); h = sha(dados); ho = sha(original(jogo, path, nossos))
        files.append(dict(path=path, source=path, baseline_sha256=ho, original_sha256=ho, patched_sha256=h,
                          blob=f'objects/{h}' + os.path.splitext(path)[1], size=len(dados)))
        blobs_extra[files[-1]['blob']] = dados
    anotar_anteriores(man.setdefault('previous_files', []), antigos, files)
    sumiram = sorted(set(antigos) - {f['path'] for f in files})
    if sumiram:
        print('saem do pacote (sem tradução):', len(sumiram), sumiram[:5])
    for i in man['indexes']:
        h = sha(open(os.path.join(jogo, i['path']), 'rb').read())
        if h != i['sha256']:
            print('índice do jogo mudou:', i['path']); i['sha256'] = h
    if not gravar:
        print('Simulação concluída (use --gravar para gravar).'); return

    for b, dados in blobs_extra.items():
        p = os.path.join(PAYLOAD, b)
        if not os.path.exists(p):
            open(p, 'wb').write(dados)
    man['files'] = files
    dados = json.dumps(man).encode('utf-8'); open(man_p, 'wb').write(dados)
    json.dump({PREF + rel: {'impressao': imp, 'saida': hn} for rel, (ho, imp, (hn, tam)) in novos.items()},
              open(MONTAGEM, 'w', encoding='utf-8'), indent=0)
    if limpar:
        usados = {os.path.basename(f['blob']) for f in files}
        apagados = 0
        for n in os.listdir(os.path.join(PAYLOAD, 'objects')):
            if n not in usados:
                os.remove(os.path.join(PAYLOAD, 'objects', n)); apagados += 1
        print('blobs sem uso apagados:', apagados)
    v = versao_jogo(jogo)
    if v:
        _traducao().registrar_jogo(T.RAIZ, v)
    else:
        print('aviso: version.json não lido; atualize "jogo" em traducao.json à mão')
    print('manifest.json sha256:', sha(dados), '(próximo passo: python ../launcher/release.py preparar pgr --versao <nova>)')


if __name__ == '__main__':
    main()
