"""Lotes de tradução do CZN sobre textos/: o que falta (PT null) sai em lotes, o tradutor devolve o PT e o lote volta.

Uso (a partir de ChaosZeroNightmare/, com o Python 3.14 do projeto):
  python extrator/lotes.py resumo
      traduzidos e pendentes por pasta (e por arquivo com --arquivos).
  python extrator/lotes.py novo <qtd> [prefixo] [--sem-memoria]
      próximas <qtd> pendências. Sem prefixo, segue a ordem de prioridade (ORDEM): interface (ui_* antes), história principal,
      outras histórias, cenas, tabelas. Com prefixo, só textos/<prefixo> (ex.: historia/story_main_part1, interface/ui_).
      A memória resolve o que puder (mesmo EN já traduzido; textos sem nada a traduzir). O resto é listado:
        #glossário: termos do glossário presentes no lote ("EN = PT (gênero) [notas]")
        ## arquivo
        id|quem fala ou chave|EN                (com «antes: …» em falas curtas da história e das cenas)
      Grava traducao/lotes/L0001.json. O tradutor grava traducao/lotes/L0001_pt.json = {id: PT}.
  python extrator/lotes.py importar L0001
      leva o PT do lote (memória + L0001_pt.json) para textos/, só onde o EN ainda confere, e apaga o lote.
Antes de importar, rode "python extrator/qa.py --lote L0001" e revise o que for sinalizado.

O legado (textos/legado/, chaves enact@) não entra em lotes: o jogo não usa esses textos (teste D).
"""
import collections
import glob
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import textos as T  # noqa: E402

LOTES = os.path.join(T.TRADUCAO, 'lotes')
GLOSSARIO = os.path.join(T.RAIZ, 'glossario.json')
ORDEM = ('interface/ui_', 'interface/', 'historia/story_main', 'historia/', 'cenas/', 'tabelas/')
IGNORAR = ('legado/',)

# Nada a traduzir: só marcações, números, pontuação ou placeholders.
RE_VAZIO = re.compile(r'^(?:<[^>]*>|\{[^}]*\}|#[a-z_]+#|\[/?[a-z]{0,3}\]|\$[^$\s]+\$|[\W\d_])*$')


def glossario():
    import importlib.util
    spec = importlib.util.spec_from_file_location('common_glossario', os.path.join(os.path.dirname(T.RAIZ), 'common', 'glossario.py'))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m, m.carregar(GLOSSARIO)


def _abertos():
    """Itens em lotes ainda não importados: {(arq, chave)}."""
    r = set()
    for p in glob.glob(os.path.join(LOTES, 'L[0-9][0-9][0-9][0-9].json')):
        for x in json.load(open(p, encoding='utf-8')).values():
            r.add((x['arq'], x['chave']))
    return r


def _arquivos(prefixo=''):
    arqs = [a for a in T.arquivos() if not a.startswith(IGNORAR)]
    if prefixo:
        return [a for a in arqs if a.startswith(prefixo)]
    ordem = lambda a: (next((i for i, p in enumerate(ORDEM) if a.startswith(p)), len(ORDEM)), a)
    return sorted(arqs, key=ordem)


def resumo(por_arquivo=False):
    c = collections.defaultdict(collections.Counter)
    for arq in T.arquivos():
        pasta = arq if por_arquivo else arq.split('/')[0]
        for v in T.ler(arq).values():
            c[pasta]['ignorado' if arq.startswith(IGNORAR) else ('traduzido' if v[1] is not None else 'pendente')] += 1
    for p in sorted(c):
        extra = f"  (ignorados {c[p]['ignorado']})" if c[p]['ignorado'] else ''
        print(f"{p:45} traduzidos {c[p]['traduzido']:7}  pendentes {c[p]['pendente']:7}{extra}")
    print('total: traduzidos', sum(v['traduzido'] for v in c.values()), '| pendentes', sum(v['pendente'] for v in c.values()))
    abertos = glob.glob(os.path.join(LOTES, 'L[0-9][0-9][0-9][0-9].json'))
    if abertos:
        print('lotes abertos:', ' '.join(sorted(os.path.basename(p)[:-5] for p in abertos)))


class Memoria:
    """EN já traduzido em algum lugar de textos/ (vale a tradução mais usada)."""

    def __init__(self):
        votos = collections.defaultdict(collections.Counter)
        for arq in T.arquivos():
            if arq.startswith(IGNORAR):
                continue
            for v in T.ler(arq).values():
                if v[1] is not None and v[1] != v[0]:
                    votos[v[0]][v[1]] += 1
        self.exato = {en: c.most_common(1)[0][0] for en, c in votos.items()}

    def sugerir(self, en):
        if RE_VAZIO.match(en or ''):
            return 'manter', en
        if en in self.exato:
            return 'exato', self.exato[en]
        return None, None


def novo(qtd, prefixo='', memoria=True):
    abertos = _abertos()
    itens = []
    for arq in _arquivos(prefixo):
        antes = ''
        for chave, v in T.ler(arq).items():
            if v[1] is None and (arq, chave) not in abertos:
                itens.append(dict(arq=arq, chave=chave, en=v[0], pt=None, quem=v[2] if len(v) > 2 else '', antes=antes))
            antes = v[0]
            if len(itens) >= qtd:
                break
        if len(itens) >= qtd:
            break
    if not itens:
        print('nada pendente em textos/' + prefixo)
        return
    os.makedirs(LOTES, exist_ok=True)
    n = 1 + max([int(os.path.basename(p)[1:5]) for p in glob.glob(os.path.join(LOTES, 'L[0-9][0-9][0-9][0-9]*.json'))] + [0])
    nome = f'L{n:04d}'
    lote = {str(i): x for i, x in enumerate(itens, 1)}
    cont = collections.Counter()
    if memoria:
        m = Memoria()
        for x in lote.values():
            t, pt = m.sugerir(x['en'])
            if t:
                x['pt'] = pt
                x['memoria'] = t
                cont[t] += 1
    json.dump({i: {k: v for k, v in x.items() if k != 'antes'} for i, x in lote.items()},
              open(os.path.join(LOTES, nome + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    resto = {i: x for i, x in lote.items() if x['pt'] is None}
    G, g = glossario()
    termos = {}
    for x in resto.values():
        for t in G.termos_em(x['en'], g):
            termos[t['termo']] = t
    print(f'# lote {nome}: traduza para traducao/lotes/{nome}_pt.json = {{id: PT}} (regras em GUIA_TRADUCAO.md)')
    if termos:
        print('#glossário: ' + '; '.join(G.formatar(termos.values())))
    ant = None
    for i, x in resto.items():
        if x['arq'] != ant:
            print(f"## {x['arq']}")
            ant = x['arq']
        curto = x['antes'] and x['quem'] and len(x['en']) < 45
        ctx = f"  «antes: {x['antes'][:160]}»" if curto else ''
        print(f"{i}|{x['quem'] or x['chave']}|{x['en']}{ctx}".replace('\n', '\\n'))
    print(f'#contagem: {len(resto)} para traduzir; memória resolveu {sum(cont.values())} {dict(cont)}')


def itens_com_pt(nome):
    """Itens do lote com o PT (memória ou do tradutor)."""
    lote = json.load(open(os.path.join(LOTES, nome + '.json'), encoding='utf-8'))
    p = os.path.join(LOTES, nome + '_pt.json')
    pts = json.load(open(p, encoding='utf-8')) if os.path.exists(p) else {}
    r = []
    for i, x in lote.items():
        pt = pts.get(i, x.get('pt'))
        if pt is not None:
            r.append(dict(x, pt=pt, id=i))
    return r


def importar(nome):
    por_arq = collections.defaultdict(list)
    for x in itens_com_pt(nome):
        por_arq[x['arq']].append(x)
    cont = collections.Counter()
    for arq, lst in por_arq.items():
        dados = T.ler(arq)
        for x in lst:
            v = dados.get(x['chave'])
            if v is None or v[0] != x['en']:
                cont['EN mudou ou chave não existe'] += 1
                continue
            if v[1] != x['pt']:
                v[1] = x['pt']
                cont['gravados'] += 1
            else:
                cont['iguais'] += 1
        T.gravar(os.path.join(T.TEXTOS, arq), dados)
    total = len(json.load(open(os.path.join(LOTES, nome + '.json'), encoding='utf-8')))
    cont['sem PT'] = total - sum(len(l) for l in por_arq.values())
    print(nome, dict(cont))
    for suf in ('.json', '_pt.json'):
        p = os.path.join(LOTES, nome + suf)
        if os.path.exists(p):
            os.remove(p)


if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'resumo'
    if cmd == 'resumo':
        resumo('--arquivos' in sys.argv)
    elif cmd == 'novo':
        args = [a for a in sys.argv[2:] if not a.startswith('--')]
        novo(int(args[0]), args[1] if len(args) > 1 else '', '--sem-memoria' not in sys.argv)
    elif cmd == 'importar':
        importar(sys.argv[2])
    else:
        print(__doc__)
