"""Liga as falas de batalha (balões com retrato durante a fase) ao capítulo da história em que aparecem.

Uso:
  python extrator/falas_batalha.py          # regrava contexto/falas_batalha.json (rode depois de atualizar.py)

As falas ficam em share/fight/fightmovietalknew/movietalk<NNNNNN> (textos/combate/fight.json), sem capítulo.
A ligação, nesta ordem:
  1. fala → nó DoShowFightMovieTalkNew de uma árvore de comportamento do combate (share/fight/behavior/
     behaviornode, último parâmetro = Id da fala) → raiz da árvore → comportamento (behavior: Id da fase ou do
     mapa; map.csv liga mapa → comportamento);
  2. sem nó: o Id da fala começa pelo Id de uma fase (ex.: 1026010701 = fase 10260107, fala 01);
  3. sem nada: o rótulo de seção da tabela ("Main Story Chapter 9 Fallen Star 9-2", "... Hidden 9-1").
Fase → capítulo: pelas cenas de início e fim da fase (BeginStoryIds/EndStoryIds das tabelas de fases) e o mapa de
cenas de textos.mapa_cenas; uma fase sem cena herda o capítulo das fases vizinhas (mesmo prefixo de Id).
O que não se liga a nenhum capítulo fica em "_sem_capitulo" (testes do editor, minijogos, tutoriais, modos).

Formato: {"<arquivo do capítulo>": [[tabela, Id, fase, quem], ...] na ordem das fases, "_sem_capitulo": {...}}.
Só lê a extração (extracao/).
"""
import collections, csv, glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import textos as T

csv.field_size_limit(10 ** 9)
FIGHT = os.path.join(T.EXTRACAO, 'share', 'fight')
SAIDA = os.path.join(T.RAIZ, 'contexto', 'falas_batalha.json')
RE_ROTULO = re.compile(r'Main Story Chapter (\d+)\D.*?(Hidden)?', re.I)


def _ler(*p):
    return csv.DictReader(open(os.path.join(*p), encoding='utf-8-sig'))


def comportamentos():
    """{Id da fala: {Id de comportamento}} pelos nós DoShowFightMovieTalkNew."""
    d = os.path.join(FIGHT, 'behavior')
    pai = {}; mostra = collections.defaultdict(list)
    rd = csv.reader(open(os.path.join(d, 'behaviornode.csv'), encoding='utf-8-sig')); cab = next(rd)
    filhos = [i for i, c in enumerate(cab) if c.startswith('Children')]
    for r in rd:
        for i in filhos:
            if i < len(r) and r[i]:
                pai.setdefault(r[i], r[0])
        if r[3] == 'DoShowFightMovieTalkNew':
            ps = [x for x in r[4:] if x]
            if ps:
                mostra[ps[-1]].append(r[0])
    raiz = collections.defaultdict(set)
    for r in _ler(d, 'behavior.csv'):
        for c in ('PrefixRoot', 'Root', 'PreLoadRoot', 'RemoveRoot'):
            raiz[r[c]].add(r['Id'])
    r = {}
    for fala, nos in mostra.items():
        bs = set()
        for n in nos:
            x = n; k = 0
            while x in pai and k < 100000:
                x = pai[x]; k += 1
            bs |= raiz.get(x, set())
        r[fala] = bs
    return r


def capitulo_das_fases():
    """(fase → arquivo do capítulo, função que acha o capítulo de uma fase, também pelas vizinhas)."""
    cenas = T.mapa_cenas(); fases = {}
    for f in glob.glob(os.path.join(T.EXTRACAO, '**', '*stage*.csv'), recursive=True):
        for r in _ler(f):
            sid = r.get('StageId') or r.get('Id')
            for k, v in r.items():
                if k and 'StoryId' in k and v and v[:1].isalpha():
                    c = cenas.get('movie' + v.lower())
                    if sid and c:
                        fases.setdefault(sid, c[0])
    por_pre = collections.defaultdict(set)
    for s, a in fases.items():
        for k in (2, 3):
            por_pre[(s[:-k], len(s))].add(a)

    def achar(s):
        if s in fases:
            return fases[s]
        for k in (2, 3):
            cs = por_pre.get((s[:-k], len(s)), set())
            if len(cs) == 1:
                return next(iter(cs))
    return fases, achar


def arquivo_do_rotulo(rotulo, arquivos):
    m = RE_ROTULO.search(rotulo or '')
    if not m:
        return None
    pasta = 'historia/02 Historia oculta/' if 'hidden' in rotulo.lower() else 'historia/01 Historia principal/'
    alvo = [a for a in arquivos if a.startswith(pasta) and a[len(pasta) + 4:].startswith(f'{int(m.group(1)):02d} ')]
    return alvo[0] if len(alvo) == 1 else None


def gerar():
    comp = comportamentos(); fases, achar = capitulo_das_fases()
    mapa_b = collections.defaultdict(set)
    for r in _ler(FIGHT, 'map', 'map.csv'):
        if r['Behavior']:
            mapa_b[r['Behavior']].add(r['Id'])
    arquivos = T.arquivos()
    r = collections.defaultdict(list); sem = collections.defaultdict(list); cont = collections.Counter()
    for f in sorted(glob.glob(os.path.join(FIGHT, 'fightmovietalknew', '*.csv'))):
        tab = os.path.basename(f)[:-4].lower(); rotulo = None
        for l in _ler(f):
            if not l['Text']:
                rotulo = l['Name'] or rotulo
                continue
            if not T.traduzivel(l['Text']):
                continue
            i = l['Id']; arq = fase = None
            bs = comp.get(i, set())
            cand = {s: achar(s) for s in bs | {m for b in bs for m in mapa_b.get(b, ())}}
            cs = {a for a in cand.values() if a}
            if len(cs) == 1:
                arq = cs.pop(); fase = min(s for s, a in cand.items() if a == arq); cont['por nó'] += 1
            if not arq:
                for k in (1, 2, 3, 4):
                    if len(i) > k + 4 and achar(i[:-k]) and (i[:-k] in fases or k == 2):
                        arq, fase = achar(i[:-k]), i[:-k]; cont['pelo Id da fase'] += 1
                        break
            if not arq:
                arq = arquivo_do_rotulo(rotulo, arquivos)
                if arq:
                    fase = rotulo; cont['pelo rótulo'] += 1
            if arq:
                r[arq].append([tab, i, fase, l['Name']])
            else:
                sem[tab].append(i); cont['sem capítulo'] += 1
    saida = {a: sorted(v, key=lambda x: (str(x[2]), x[0], int(x[1]) if x[1].isdigit() else 0))
             for a, v in sorted(r.items())}
    saida['_sem_capitulo'] = dict(sorted(sem.items()))
    os.makedirs(os.path.dirname(SAIDA), exist_ok=True)
    with open(SAIDA, 'w', encoding='utf-8', newline='\n') as fh:
        fh.write('{\n' + ',\n'.join(f'  {json.dumps(k, ensure_ascii=False)}: {json.dumps(v, ensure_ascii=False)}'
                                    for k, v in saida.items()) + '\n}\n')
    print(dict(cont), '| capítulos com falas de batalha:', len(r))
    print('gravado:', os.path.relpath(SAIDA, T.RAIZ))


def carregar():
    return json.load(open(SAIDA, encoding='utf-8')) if os.path.exists(SAIDA) else {}


if __name__ == '__main__':
    gerar()
