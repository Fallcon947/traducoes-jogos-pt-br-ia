"""Revisão por contexto da história do CZN: um capítulo por vez, com a main, as subs e os textos de apoio juntos.

Uso (a partir de ChaosZeroNightmare/):
  python extrator/revisar.py capitulos [parte]
      tabela das unidades de revisão (<parte>/<capítulo>): falas da main, das subs, textos de apoio, sinais da
      varredura e se já há resumo e revisão gravados.
  python extrator/revisar.py capitulo <parte>/<capítulo> [--episodio EE]
      ex.: revisar.py capitulo part1new/05 (ou --episodio 02 para só um episódio da main e as subs dele)
      lista o capítulo na ordem do jogo: textos de apoio (título e sinopse de cada etapa do mapa), depois cada
      episódio da main seguido das subs que saem dele.
  python extrator/revisar.py sinais [parte] [--tipo TIPO]
      contagem dos sinais por tipo (ou as falas de um tipo).

Partes: part1new, part2 ... part6 (story_main_<parte> e story_sub_<parte>). A story_main_part1 (versão antiga da
parte 1) não entra: o jogo usa a part1new. A sub "sub_<parte>_chCCEE[n]" sai do episódio EE do capítulo CC da main.

Formato:
  # episódio / # sub / # apoio      (início de cada bloco)
  · chave|quem|EN || PT             (fala sem sinal)
  > chave|quem|EN || PT  «tipo: nota»   (sinal da varredura: confira no contexto)
  #gêneros: Nome=F, ...             (gênero de quem fala: glossário ou maioria das falas)

Grave o resumo em contexto/resumos/<parte>/<capítulo>.md e as correções em contexto/revisao/<parte>/<capítulo>.json
= {chave: PT corrigido} (só as que mudam; {} se nada mudar). Depois: python extrator/lotes.py importar-revisao
contexto/revisao/<parte>/<capítulo>.json. Regras em TRANSLATION_GUIDE.md, seção 11.
"""
import collections
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import textos as T  # noqa: E402

RAIZ = T.RAIZ
HIST = os.path.join(T.TEXTOS, 'historia')
CONTEXTO = os.path.join(RAIZ, 'contexto')
PARTES = ['part1new', 'part2', 'part3', 'part4', 'part5', 'part6']
APOIO = 'tabelas/story.json'
ENCHIMENTO = {'Battle Missions', 'Promotion Missions'}   # etapas de batalha repetidas, sem história

RE_MAIN = re.compile(r'_ch(\d\d)(\d\d|p\d\d)')
RE_SUB = re.compile(r'_ch(\d\d)(\d\d)(\d*)_')
MARCAS = re.compile(
    r"\b(obrigad[oa]|sozinh[oa]|cansad[oa]|preocupad[oa]|assustad[oa]|pront[oa]|ansios[oa]|nervos[oa]|"
    r"curios[oa]|eu mesm[oa]|"
    r"(?:estou|sou|fiquei|estava|era|fui|me sinto|me senti|ando|continuo|tô)\s+"
    r"(?:muito\s+|tão\s+|um pouco\s+|bem\s+|meio\s+)?(\w+?(?:ad|id|os|eir|inh)[oa]))\b", re.I)
OUVINTE = re.compile(
    r"\b(?:você|Comandante)\b[^.!?…\"]{0,25}?\b(?:está|estava|esteja|estiver|é|era|seja|for|ficou|fica|ficar|"
    r"parece|parecia|anda|foi|continua)\s+(?:muito\s+|tão\s+|um pouco\s+|meio\s+|bem\s+|mesmo\s+|sempre\s+)?"
    r"(\w+(?:ad|id|os|eir|inh)[oa]|pront[oa]|sozinh[oa]|cert[oa]|errad[oa]|ocupad[oa]|quiet[oa])\b", re.I)
BEMVINDO = re.compile(r'\bBem-vind[oa]s?\b', re.I)
TU = re.compile(r'\b(contigo|teu|tua|teus|tuas|tens|és|estás|podes|queres|sabes|fizeste|disseste|foste)\b', re.I)
PROTAGONISTA = 'Protagonista'


def ler(arq):
    p = os.path.join(T.TEXTOS, arq)
    if not os.path.exists(p):
        return {}
    with open(p, encoding='utf-8') as f:
        return json.load(f)


def base(quem):
    return re.sub(r'\s*\((?:pensamento|escolha)\)$', '', quem or '')


def genero_marca(trecho):
    w = trecho.lower().split()
    w = w[0] if w[0] in ('obrigado', 'obrigada', 'sozinho', 'sozinha') else w[-1]
    return 'F' if w.endswith('a') else 'M' if w.endswith('o') else None


def generos(linhas):
    """{falante: F/M}: o do glossário; sem ele, a maioria (≥ 80% de ≥ 4) das marcas de 1ª pessoa nas falas."""
    with open(os.path.join(RAIZ, 'glossario.json'), encoding='utf-8') as f:
        r = {t['termo']: t['genero'].upper() for t in json.load(f)
             if t['categoria'] == 'personagem' and t.get('genero')}
    votos = collections.defaultdict(collections.Counter)
    for _, quem, _, pt in linhas:
        q = base(quem)
        if pt and q and not q.startswith((PROTAGONISTA, 'Narração', '[')):
            for m in MARCAS.finditer(pt):
                g = genero_marca(m.group(0))
                if g:
                    votos[q][g] += 1
    for q, c in votos.items():
        g, n = c.most_common(1)[0]
        if q not in r and sum(c.values()) >= 4 and n / sum(c.values()) >= 0.8:
            r[q] = g
    return r


def sinais(quem, en, pt, gen):
    """[(tipo, nota)] de uma fala traduzida."""
    if not pt or pt == en or quem in ('[capítulo]', '[local]', '[fim]'):
        return []
    r = []
    q = base(quem)
    if quem.startswith(PROTAGONISTA):
        m = MARCAS.search(pt)
        if m:
            r.append(('comandante', m.group(0)))
    else:
        if re.search(r"\b(you|your|Captain)\b", en, re.I):
            m = OUVINTE.search(pt) or (BEMVINDO.search(pt) if re.search(r'\bwelcome\b', en, re.I) else None)
            if m:
                r.append(('ouvinte', m.group(0)))
        if q in gen:
            for m in MARCAS.finditer(pt):
                g = genero_marca(m.group(0))
                if g and g != gen[q]:
                    r.append(('falante', f'{m.group(0)} ({q} {gen[q]})'))
                    break
    m = TU.search(pt)
    if m:
        r.append(('tu', m.group(0)))
    pal = len(re.findall(r'\w+', en))
    if pal >= 6:
        razao = len(pt) / max(len(en), 1)
        if razao < 0.4 or razao > 2.3:
            r.append(('desalinhada', f'PT com {razao:.1f}x o tamanho do EN: fala trocada ou incompleta?'))
    return r


def unidades(parte):
    """[(capítulo, [(episódio, [(chave, quem, EN, PT)], {sub: [linhas]})])] da parte, na ordem do jogo."""
    main, sub = ler(f'historia/story_main_{parte}.json'), ler(f'historia/story_sub_{parte}.json')
    caps = collections.OrderedDict()
    ultimo = None
    for k, v in main.items():
        m = RE_MAIN.search(k)
        cap, ep = (m.group(1), m.group(2)) if m else ultimo
        ultimo = (cap, ep)
        caps.setdefault(cap, collections.OrderedDict()).setdefault(ep, ([], collections.OrderedDict()))[0] \
            .append((k, v[2], v[0], v[1]))
    for k, v in sub.items():
        m = RE_SUB.search(k)
        if not m:
            continue
        cap, ep, n = m.group(1), m.group(2), m.group(3)
        eps = caps.setdefault(cap, collections.OrderedDict())
        alvo = eps.get(ep) or eps.setdefault(ep, ([], collections.OrderedDict()))
        alvo[1].setdefault(f'ch{cap}{ep}{n}', []).append((k, v[2], v[0], v[1]))
    return caps


def titulos(eps):
    r = []
    for linhas, subs in eps.values():
        for lst in [linhas] + list(subs.values()):
            for _, quem, en, _ in lst:
                if quem == '[capítulo]':
                    r.append(en.split('<br><br>')[-1].strip())
    return r


def apoio(parte, eps, story):
    """[(chave, EN, PT)] de tabelas/story.json ligados ao capítulo: etapas do mapa com o título de um episódio,
    as demais etapas do mesmo capítulo do mapa (menos as de batalha) e o nome e a sinopse do capítulo."""
    nos = collections.defaultdict(dict)
    for k, v in story.items():
        p = k.split('@')
        if len(p) == 3 and p[0] == 'story_map_node' and p[1] in ('name', 'desc'):
            nos[p[2]][p[1]] = (k, v)
    nw = parte == 'part1new'
    ts = set(titulos(eps))
    achados = collections.Counter()
    for i, campos in nos.items():
        if 'name' in campos and campos['name'][1][0] in ts and i.startswith('nw_') == nw and '_hard_' not in i:
            m = re.match(r'((?:nw_)?story_\d\d_\d\d)_', i)
            if m:
                achados[m.group(1)] += 1
    # o capítulo do mapa é o que tem mais títulos em comum (títulos genéricos, como "Epilogue", casam com vários)
    topo = achados.most_common(1)[0][1] if achados else 0
    prefixos = [p for p, n in achados.items() if n == topo and n >= 2]
    r = []
    for pre in sorted(prefixos):
        cap = pre[-2:]
        for campo in ('name', 'desc'):
            k = f'story_map_chapter@{campo}@m01{cap}'
            if k in story:
                r.append((k, story[k][0], story[k][1]))
        for i, campos in nos.items():
            if i.startswith(pre + '_') and campos.get('name', (0, [''])) [1][0] not in ENCHIMENTO:
                for campo in ('name', 'desc'):
                    if campo in campos:
                        k, v = campos[campo]
                        r.append((k, v[0], v[1]))
    return r


def linha(s):
    return (s or '—').replace('\n', '\\n')


def mostrar(lst, gen, quem_vistos):
    for k, quem, en, pt in lst:
        quem_vistos.add(base(quem))
        ss = sinais(quem, en, pt, gen)
        nota = '   ' + ' '.join(f'«{t}: {n}»' for t, n in ss) if ss else ''
        print(f"{'>' if ss else '·'} {k}|{quem}|{linha(en)} || {linha(pt)}{nota}")


def todas_linhas():
    r = []
    for parte in PARTES:
        for eps in unidades(parte).values():
            for linhas, subs in eps.values():
                r.extend(linhas)
                for s in subs.values():
                    r.extend(s)
    return r


def cmd_capitulo(alvo, episodio=None):
    parte, cap = alvo.replace('\\', '/').split('/')
    eps = unidades(parte).get(cap)
    if not eps:
        sys.exit(f'capítulo não encontrado: {alvo} (veja "revisar.py capitulos {parte}")')
    gen = generos(todas_linhas())
    vistos = set()
    ap = apoio(parte, eps, ler(APOIO))
    if ap and not episodio:
        print(f'# apoio ({APOIO}: título e sinopse das etapas do mapa)')
        for k, en, pt in ap:
            print(f'· {k}|{linha(en)} || {linha(pt)}')
    n = 0
    for ep, (linhas, subs) in eps.items():
        if episodio and ep != episodio:
            continue
        print(f'# episódio {cap}/{ep} (main)')
        mostrar(linhas, gen, vistos)
        n += len(linhas)
        for nome, s in subs.items():
            print(f'# sub {nome} (sai do episódio {ep})')
            mostrar(s, gen, vistos)
            n += len(s)
    print('#gêneros: ' + ', '.join(f'{q}={gen[q]}' for q in sorted(vistos) if q in gen))
    print(f'#capítulo {alvo}: {n} falas, {len(ap)} textos de apoio | resumo em contexto/resumos/{parte}/{cap}.md, '
          f'correções em contexto/revisao/{parte}/{cap}.json')


def cmd_capitulos(filtro=''):
    gen = generos(todas_linhas())
    story = ler(APOIO)
    tot = collections.Counter()
    for parte in PARTES:
        if filtro and parte != filtro:
            continue
        for cap, eps in unidades(parte).items():
            nm = sum(len(l) for l, _ in eps.values())
            ns = sum(len(s) for _, subs in eps.values() for s in subs.values())
            nsin = sum(1 for l, subs in eps.values() for lst in [l] + list(subs.values())
                       for _, q, en, pt in lst if sinais(q, en, pt, gen))
            na = len(apoio(parte, eps, story))
            res = os.path.exists(os.path.join(CONTEXTO, 'resumos', parte, cap + '.md'))
            rev = os.path.exists(os.path.join(CONTEXTO, 'revisao', parte, cap + '.json'))
            print(f"{'[x]' if rev else '[ ]'} {parte}/{cap}  main {nm:5}  subs {ns:5}  apoio {na:3}  "
                  f"sinais {nsin:4}  resumo {'sim' if res else 'não'}")
            tot.update(caps=1, main=nm, subs=ns, sinais=nsin, revisados=rev)
    print(f"#capítulos {tot['caps']} (revisados {tot['revisados']}) | falas main {tot['main']}, subs {tot['subs']} | "
          f"sinais {tot['sinais']}")


def cmd_sinais(filtro='', tipo=''):
    linhas = todas_linhas() if not filtro else [x for eps in unidades(filtro).values() for l, subs in eps.values()
                                                 for lst in [l] + list(subs.values()) for x in lst]
    gen = generos(todas_linhas())
    cont = collections.Counter()
    for k, quem, en, pt in linhas:
        for t, n in sinais(quem, en, pt, gen):
            cont[t] += 1
            if t == tipo:
                print(f'> {k}|{quem}|{linha(en)} || {linha(pt)}   «{n}»')
    print('#sinais:', dict(cont))


def main():
    sys.stdout.reconfigure(encoding='utf-8')
    a = sys.argv[1:]
    opc = {a[i][2:]: a[i + 1] for i in range(len(a) - 1) if a[i].startswith('--')}
    pos = [x for i, x in enumerate(a) if not x.startswith('--') and not (i and a[i - 1].startswith('--'))]
    if not pos:
        print(__doc__)
    elif pos[0] == 'capitulos':
        cmd_capitulos(pos[1] if len(pos) > 1 else '')
    elif pos[0] == 'capitulo' and len(pos) > 1:
        cmd_capitulo(pos[1], opc.get('episodio'))
    elif pos[0] == 'sinais':
        cmd_sinais(pos[1] if len(pos) > 1 else '', opc.get('tipo', ''))
    else:
        print(__doc__)


if __name__ == '__main__':
    main()
