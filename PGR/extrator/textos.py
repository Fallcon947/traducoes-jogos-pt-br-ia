"""Base de textos da tradução (textos/): leitura, gravação, regras de célula traduzível e categorias.

Formato de cada arquivo textos/<categoria>/.../<nome>.json:
  {
    "<container>": {                         # tabela do jogo (assets/temp/bytes/....tab.bytes)
      "_nome": "título (opcional)",          #   ou "prefab:<bundle>" (textos fixos de uma tela)
      "<linha>": {"_quem": "Lee", "_tipo": "301", "<coluna>": ["EN", "PT"]},
      ...
    }
  }
  <linha>  = valor da 1ª coluna (Id) ou "#n" (posição) se a 1ª coluna não for única; nos prefabs, o path_id.
  <coluna> = nome como no CSV (Params[2], Name, Desc...); nos prefabs, m_Text.
  PT null = ainda não traduzido. PT igual ao EN = mantido em inglês de propósito.
  Chaves que começam com "_" são informação (quem fala, tipo da ação, nome da cena) e não vão para o jogo.

traducao/indice.json diz em que bundle(s) do jogo está cada container: {"tabelas": {container: [bundle]},
"prefabs": {"prefab:<nome>": [bundle]}, "legendas": {arquivo: bundle de referência}}.
"""
import glob, json, os, re

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEXTOS = os.path.join(RAIZ, 'textos')
TRADUCAO = os.path.join(RAIZ, 'traducao')
PREFAB = 'prefab:'
FILMES = '/client/movie/movies/'
DRAMA = '/client/movie/drama/datas/'      # cenas no formato novo (desde a 7.0.0): lista de textos + binário
VIDEO = 'video:'                          # legendas gravadas nos vídeos .usm (legendas_video.py)


def eh_cena(chave):
    """Container de uma cena da história (formato antigo, .tab.bytes, ou novo, drama)."""
    return FILMES in chave or DRAMA in chave


def nome_cena(chave):
    """Nome da cena como no mapa de capítulos (storydetail): "movie<id>" nos dois formatos."""
    n = os.path.basename(chave).split('.')[0]
    return 'movie' + n if DRAMA in chave else n

# ---------------------------------------------------------------- regras de célula traduzível

RE_LETRAS = re.compile(r'[A-Za-z]')
RE_TECNICO = re.compile(r'^[\w./\\:-]+$')        # sem espaços: id, caminho, chave
RE_TAG = re.compile(r'<[^>]+>|\{\d+\}|%[sd]|\\n')
RE_PALAVRA = re.compile(r'[A-Za-z]{2,}')

# (tipo de ação, coluna) com texto exibido nas cenas
COLUNAS_CENA = {
    ('301', 'Params[2]'), ('302', 'Params[1]'), ('302', 'Params[3]'), ('302', 'Params[5]'),
    ('304', 'Params[0]'), ('109', 'Params[1]'), ('307', 'Params[0]'), ('309', 'Params[1]'),
    ('310', 'Params[0]'), ('107', 'Params[0]'), ('107', 'Params[1]'), ('107', 'Params[3]'),
    ('107', 'Params[4]'), ('309', 'Params[0]'), ('102', 'Params[0]'), ('102', 'Params[1]'),
}
# rótulos genéricos de quem fala (ação 301, Params[1]) que se traduzem; nomes próprios ficam em inglês
GENERICOS = re.compile(r'\b(member|girl|boy|soldier|researcher|old|young|voice|unknown|guard|child|man|woman|staff|'
                       r'construct|corrupted|citizen|officer|doctor|leader|scavenger|mysterious|robot|mechanoid|crowd|'
                       r'everyone|announcement|broadcast|radio|kid|elder|refugee|worker|merchant|resident|engineer|'
                       r'medic|pilot|operator|commander|student|teacher|villager|stranger|passerby|vendor|waiter|'
                       r'customer|audience|host|reporter|nun|priest|survivor|squad|soldiers|members|people|'
                       r'girls|boys|kids|children|residents|guards|staffs|someone|system|terminal|ai|'
                       r'boss|lady|gentleman|mother|father|sister|brother|daughter|son|grandpa|grandma|'
                       r'test|mouthless|common|special|damaged|without|with)\b', re.I)
# tabelas de interface dos bundles de texto: só a coluna Text (as outras são chaves internas)
TABELAS_UI = {'assets/temp/bytes/client/text/text.tab.bytes', 'assets/temp/bytes/client/text/luatext.tab.bytes',
              'assets/temp/bytes/share/text/codetext.tab.bytes',
              'assets/temp/bytes/share/text/rpcexceptioncodetext.tab.bytes'}


def traduzivel(s):
    """Parece frase ou rótulo em inglês (não id, caminho, número ou nome técnico)."""
    if not s or not RE_LETRAS.search(s):
        return False
    limpo = RE_TAG.sub(' ', s).strip()
    if not limpo or not RE_LETRAS.search(limpo):
        return False
    if RE_TECNICO.match(limpo):
        return bool(re.fullmatch(r'[A-Z][a-z]{2,15}', limpo))
    return True


def eh_texto(v):
    """Critério das outras tabelas e dos prefabs (mais estrito para palavra única)."""
    if not v or not RE_PALAVRA.search(v) or v.startswith(('Assets/', 'assets/')):
        return False
    if ' ' not in v.strip():
        return bool(re.fullmatch(r"[A-Z][a-z]+[!?.:]?|[A-Z][a-z]+-[A-Za-z]+|[A-Z][a-z]+(?:/[A-Z][a-z]+)+", v))
    return True


def alvos():
    """traducao/alvos.json: {"tabelas": {container: [colunas]}, "prefabs": [bundle]} — o que se traduz fora
    das cenas e das tabelas de interface."""
    return json.load(open(os.path.join(TRADUCAO, 'alvos.json'), encoding='utf-8'))


def celula_alvo(container, cab, linha, col, v, cols_alvo=None):
    """A célula (coluna col da linha) é texto exibido que deve ser traduzido?"""
    if not isinstance(v, str) or not v:
        return False
    if DRAMA in container:
        return col == 'Text' and traduzivel(v) and not v.startswith(('Assets/', 'assets/'))
    if FILMES in container:
        t = str(linha[cab.index('Type')]) if 'Type' in cab else ''
        return traduzivel(v) and ((t, col) in COLUNAS_CENA or (t == '301' and col == 'Params[1]'
                                                                and bool(GENERICOS.search(v))))
    if container in TABELAS_UI:
        return col == 'Text' and traduzivel(v)
    return bool(cols_alvo) and col.split('[')[0] in cols_alvo and eh_texto(v)


def chaves_linhas(linhas):
    """Chave de cada linha: a 1ª coluna, se for única na tabela; senão "#posição"."""
    ids = [str(l[0]) if l else '' for l in linhas]
    return ids if len(set(ids)) == len(ids) else ['#%d' % i for i in range(len(linhas))]


def ler_drama(buf):
    """Textos de uma cena no formato novo (client/movie/drama/datas, desde a 7.0.0), ou None.
    Formato: u16 versão (14), u16 quantidade de textos, os textos em UTF-8 terminados em zero e, depois,
    a parte binária da cena (ações, que apontam para os textos pela posição na lista)."""
    import struct
    if len(buf) < 4:
        return None
    versao, n = struct.unpack_from('<HH', buf, 0)
    if versao != 14:
        return None
    p = 4; textos = []
    try:
        for _ in range(n):
            e = buf.index(b'\0', p); textos.append(buf[p:e].decode('utf-8')); p = e + 1
    except (ValueError, UnicodeDecodeError):
        return None
    return textos


def quem_drama(buf):
    """{posição do texto: {'_tipo', '_quem'}} de uma cena no formato novo, lido da parte binária.

    Depois dos textos vêm os nós da cena, cada um com cabeçalho u16 tipo, u16 número, u16 número do
    próximo e 4 bytes; os textos são apontados por u16 = posição na lista + 1 (0 = nenhum).
      307 (mostra a fala): u16 quem fala, u16 texto, u32 Id da voz (share/audio/cv.csv); quem 0 = narração;
      303 (fala do Comandante): u8, u16 texto;
      803 (opção de escolha): u16 texto.
    Os nós têm tamanhos variados e não há índice deles, então são achados pelo cabeçalho (tipo e
    número seguido do próximo); o texto e o nome têm de existir na lista.
    Saída como nas cenas antigas: '301' com '_quem' ('' = narração) para falas; '302' para o que o
    Comandante diz ou escolhe; 'nome' para textos que só aparecem como quem fala. Um texto repetido
    falado por mais de um personagem leva os nomes separados por ' / '."""
    import struct
    textos = ler_drama(buf)
    if textos is None:
        return {}
    n = len(textos); p = 4 + sum(len(t.encode('utf-8')) + 1 for t in textos)

    def nos(tipo):
        o = p; marca = struct.pack('<H', tipo)
        while True:
            o = buf.find(marca, o)
            if o < 0 or o + 14 > len(buf):
                return
            k, prox = struct.unpack_from('<HH', buf, o + 2)
            if prox == k + 1:
                yield o
            o += 1
    falas = {}; comandante = set()
    for o in nos(307):
        quem, txt = struct.unpack_from('<HH', buf, o + 10)
        if quem <= n and 1 <= txt <= n and quem != txt:
            nomes = falas.setdefault(txt - 1, [])
            nome = textos[quem - 1] if quem else ''
            if nome not in nomes:
                nomes.append(nome)
    for tipo, desl in ((303, 11), (803, 10)):
        for o in nos(tipo):
            txt = struct.unpack_from('<H', buf, o + desl)[0]
            if 1 <= txt <= n:
                comandante.add(txt - 1)
    so_nomes = {v for ns in falas.values() for v in ns if v}
    r = {}
    for i, t in enumerate(textos):
        if i in falas:
            r[i] = {'_quem': ' / '.join(falas[i]), '_tipo': '301'}
        elif i in comandante:
            r[i] = {'_tipo': '302'}
        elif t in so_nomes:
            r[i] = {'_tipo': 'nome'}
    return r


def gravar_drama(buf, troca):
    """Cena no formato novo com os textos trocados: troca(posição, texto) devolve o novo texto ou None.
    A parte binária aponta para os textos pela posição na lista (não por bytes), então fica como está."""
    import struct
    n = struct.unpack_from('<H', buf, 2)[0]; p = 4; partes = [buf[:4]]
    for i in range(n):
        e = buf.index(b'\0', p); v = buf[p:e].decode('utf-8'); novo = troca(i, v)
        if novo is not None and '\0' in novo:
            raise ValueError('texto com caractere nulo')
        partes.append((v if novo is None else novo).encode('utf-8') + b'\0'); p = e + 1
    partes.append(buf[p:])
    return b''.join(partes)


def ler_tabela(buf):
    """(cabeçalho, linhas com as células como no CSV) de uma tabela .tab.bytes, ou None.
    Uma cena no formato novo (ler_drama) vira a tabela Id (posição na lista) / Text."""
    from tabela_binaria import Tabela, ErroTabela
    try:
        t = Tabela(buf)
    except ErroTabela:
        t = None
    if t is None or not t.valida():
        d = ler_drama(buf)
        return None if d is None else (['Id', 'Text'], [[str(i), s] for i, s in enumerate(d)])
    return list(t.cabecalho()), [list(t.celulas(l)) for l in t.linhas]


# ---------------------------------------------------------------- categorias (onde cada texto fica em textos/)

EXTRACAO = os.path.join(RAIZ, 'extracao', 'assets', 'temp', 'bytes')
GRUPOS = {  # storygroup Id -> pasta (a ordem é a do menu Arquivo > História do jogo)
    '1': 'Historia principal', '2': 'Historia oculta', '14': 'Floating Record', '15': 'Arcade Anima',
    '8': 'Historia extra', '9': 'Extra oculta', '3': 'Interludios', '5': 'Golden Vortex', '7': 'Border Pact',
    '6': 'Eventos', '11': 'Eventos festivos', '12': 'Adaptation Fitting', '10': 'Colaboracoes',
    '13': 'Interpretacao alternativa', '16': 'Palette Clash', '17': 'Multiversal Chronicles',
}
# pasta da tabela (client/<x> ou share/<x>) -> categoria; o resto vai para "modos" (eventos e modos de jogo)
CATEGORIAS = {
    'historia': 'movie story plotexhibition',
    'arquivo': 'archive',
    'personagens': 'character trust partner fashion weaponfashion headportrait signboard exhibition display audio',
    'itens': 'item equip drawticket draw gacha lotto shop purchase passport mailcollectionbox scoretitle',
    'missoes': 'task fuben condition skytower signin newactivitycalendar scoretower activity',
    'combate': 'fight',
    'tutoriais': 'guide helpcourse functional',
    'interface': 'text ui keyset loading subpackage chat photomode',
}
_CAT = {p: c for c, ps in CATEGORIAS.items() for p in ps.split()}


def _limpo(s):
    s = re.sub(r'<[^>]+>', '', s)
    s = re.sub(r'[\\/:*?"<>|\n\r\t]+', ' ', s).strip(' .')
    return re.sub(r'\s+', ' ', s)[:80] or 'sem nome'


def _csv(*p):
    import csv
    f = os.path.join(EXTRACAO, *p)
    if not os.path.exists(f):
        return []
    return list(csv.DictReader(open(f, encoding='utf-8-sig')))


def mapa_cenas():
    """{cena: (arquivo_rel em textos/, ordem, nome)} a partir das tabelas do jogo (extracao/):
    história por grupo e capítulo (storygroup/storychapter/storydetail), afinidade por personagem
    (characterstory) e outras fontes menores."""
    r = {}
    def add(story_id, arq, ordem, nome):
        if story_id:
            r.setdefault('movie' + story_id.lower(), (arq, ordem, nome))
    grupos = {g['Id']: g for g in _csv('share', 'archive', 'storygroup.csv')}
    caps = {c['Id']: c for c in _csv('share', 'archive', 'storychapter.csv')}
    for d in sorted(_csv('share', 'archive', 'storydetail.csv'), key=lambda d: (d['ChapterId'], int(d['Order'] or 0))):
        c = caps.get(d['ChapterId'])
        if c and c['GroupId'] in grupos:
            g = grupos[c['GroupId']]
            pasta = f"{int(g['Order']):02d} {GRUPOS.get(g['Id'], _limpo(g['Name']))}"
            arq = f"historia/{pasta}/{int(c['Order']):03d} {_limpo(c['Name'])}.json"
        else:
            arq = f"historia/Outras/capitulo {d['ChapterId']}.json"
        for k in ('StoryId[0]', 'StoryId[1]'):
            add(d.get(k), arq, int(d['Order'] or 0), d['Name'])
    nomes = {c['Id']: c.get('Name') or c.get('LogName') for c in _csv('share', 'character', 'character.csv')}
    for s in _csv('share', 'trust', 'characterstory.csv'):
        add(s['StoryId'], f"historia/Afinidade/{_limpo(nomes.get(s['CharacterId']) or s['CharacterId'])}.json",
            int(s['Id']), s['Name'])
    for s in _csv('share', 'trpg', 'examine', 'trpgexamine.csv'):
        add(s.get('StartMovieId'), 'historia/Outras/TRPG.json', int(s['Id']), s['Title'])
    for s in _csv('share', 'regression', 'regressionactivity.csv'):
        add(s.get('StoryId'), 'historia/Outras/Regressao.json', int(s['Id']), '')
    for s in _csv('share', 'theatre3', 'theatre3event.csv'):
        add(s.get('StoryId'), 'historia/Outras/Theatre3.json', int(s['Id']), s.get('Title', ''))
    for s in _csv('client', 'story', 'moviestorytag.csv'):
        add(s['Id'], f"historia/Outras/{_limpo(s['Tag'].split('_')[1] if '_' in s['Tag'] else 'tags')}.json", 0, '')
    for s in _csv('share', 'fuben', 'stage.csv'):      # cenas ligadas só a uma fase (ex.: afinidade nova)
        for k, v in s.items():
            if v and k.startswith(('BeginStoryIds', 'EndStoryIds')):
                arq = (f"historia/Afinidade/{_limpo(s['Name'])}.json" if v.upper().startswith('HG')
                       else 'historia/Outras/Fases.json')
                add(v, arq, int(next(iter(s.values())) or 0), s['Name'])
    return r


def destino(chave, cenas=None, nome_prefab=None):
    """Arquivo (relativo a textos/) onde fica um container."""
    if chave.startswith(PREFAB):
        return f'interface/telas/{_limpo(nome_prefab or "outras")}.json'
    if eh_cena(chave):                      # as cenas novas (drama) usam o mesmo mapa de capítulos
        cena = nome_cena(chave)
        if cenas and cena in cenas:
            return cenas[cena][0]
        return f'historia/Sem capitulo/{cena[5:7]}.json'
    partes = chave.split('/')
    pasta = partes[4] if len(partes) > 5 else 'geral'
    cat = _CAT.get(pasta, 'modos')
    if cat == 'historia':
        return 'historia/resumos.json'
    return f'{cat}/{pasta}.json'


def nome_tela(containers):
    """Nome do grupo de telas de um bundle de prefabs, a partir dos containers."""
    for c in sorted(containers):
        m = re.search(r'/(?:ui|effect)/(?:prefab|componentprefab|uicomponentprefab|uifightprefab|dlcprefab)/([^/]+)/', c)
        if m:
            return m.group(1)
    for c in sorted(containers):
        m = re.search(r'/(?:prefab|componentprefab|uicomponentprefab)/([^/.]+)', c)
        if m:
            return m.group(1)
    return 'outras'


# ---------------------------------------------------------------- leitura e gravação

def formatar(dados):
    """Conteúdo de um arquivo de textos/: uma linha do jogo por linha do arquivo (fácil de ler e de comparar)."""
    d = lambda x: json.dumps(x, ensure_ascii=False)
    partes = []
    for chave, cont in dados.items():
        primeiro = lambda v: {c: v[c] for c in sorted(v, key=lambda c: not c.startswith('_'))} \
            if isinstance(v, dict) else v      # informação (_quem, _tipo) antes das colunas
        linhas = [f'    {d(k)}: {d(primeiro(v))}' for k, v in cont.items()]
        partes.append(f'  {d(chave)}: {{\n' + ',\n'.join(linhas) + '\n  }')
    return '{\n' + ',\n'.join(partes) + '\n}\n'


def gravar(caminho, dados):
    os.makedirs(os.path.dirname(caminho), exist_ok=True)
    tmp = caminho + '.tmp'
    with open(tmp, 'w', encoding='utf-8', newline='\n') as f:
        f.write(formatar(dados))
    os.replace(tmp, caminho)


def ler(caminho):
    return json.load(open(caminho, encoding='utf-8'))


def arquivos():
    """Caminhos (relativos a textos/) de todos os arquivos de texto, em ordem."""
    return sorted(os.path.relpath(p, TEXTOS).replace('\\', '/')
                  for p in glob.glob(os.path.join(TEXTOS, '**', '*.json'), recursive=True))


def todos():
    """Itera (arquivo_rel, container, {linha: {...}})."""
    for a in arquivos():
        for chave, cont in ler(os.path.join(TEXTOS, a)).items():
            yield a, chave, cont


def entradas():
    """Itera (arquivo_rel, container, linha, coluna, EN, PT, info_da_linha)."""
    for a, chave, cont in todos():
        for k, lin in cont.items():
            if k.startswith('_'):
                continue
            for col, v in lin.items():
                if not col.startswith('_'):
                    yield a, chave, k, col, v[0], v[1], lin


def indice():
    return json.load(open(os.path.join(TRADUCAO, 'indice.json'), encoding='utf-8'))


def cenas():
    """{cena: [[Id, Type, coluna, quem, EN, PT], ...]} a partir de textos/historia (PT vazio se pendente)."""
    r = {}
    for a, chave, cont in todos():
        if not eh_cena(chave):
            continue
        cena = nome_cena(chave)
        lst = r.setdefault(cena, [])
        for k, lin in cont.items():
            if k.startswith('_'):
                continue
            for col, v in lin.items():
                if not col.startswith('_'):
                    lst.append([int(k) if k.isdigit() else k, lin.get('_tipo', ''), col, lin.get('_quem', ''),
                                v[0], v[1] or ''])
    return r
