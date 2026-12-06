"""Lotes de tradução sobre textos/: o que falta (PT null) sai em lotes, o tradutor devolve o PT e o lote volta.

Uso:
  python extrator/lotes.py resumo                         # traduzidos e pendentes por pasta de textos/
  python extrator/lotes.py novo <qtd> [prefixo] [--sem-memoria]
      próximas <qtd> pendências de textos/<prefixo> (ex.: historia/, itens/item.json). A memória de
      tradução resolve o que puder; o resto é listado para o tradutor:
        #glossário: termos do glossário presentes no lote ("EN = PT (gênero)")
        ## arquivo | container
        id|quem fala ou coluna|EN            (com «antes: …» em falas curtas da história)
      Grava traducao/lotes/L0001.json (o lote). O tradutor grava traducao/lotes/L0001_pt.json = {id: PT}.
  python extrator/lotes.py importar L0001
      leva o PT do lote (memória + L0001_pt.json) para textos/, só onde o EN ainda confere, e apaga o lote.
  python extrator/lotes.py importar-por-linha <arquivo.json>
      correções de falas específicas da história: {cena: {Id: {coluna: PT}}} (revisão por contexto).
Antes de importar, rode "python extrator/qa.py --lote L0001" e revise só o que for sinalizado.
"""
import collections, glob, json, os, sys
sys.stdout.reconfigure(encoding='utf-8')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import textos as T

LOTES = os.path.join(T.TRADUCAO, 'lotes')


def _abertos():
    """Itens que já estão em lotes não importados: {(arq, chave, linha, col)}."""
    r = set()
    for p in glob.glob(os.path.join(LOTES, 'L*.json')):
        if not p.endswith('_pt.json'):
            for x in json.load(open(p, encoding='utf-8')).values():
                r.add((x['arq'], x['chave'], x['linha'], x['col']))
    return r


def resumo():
    c = collections.defaultdict(collections.Counter)
    for arq, *_, pt, _ in T.entradas():
        pasta = '/'.join(arq.split('/')[:2]) if arq.startswith(('historia/', 'interface/telas')) else arq.split('/')[0]
        c[pasta]['traduzido' if pt is not None else 'pendente'] += 1
    for p in sorted(c):
        print(f"{p:45} traduzidos {c[p]['traduzido']:7}  pendentes {c[p]['pendente']:6}")
    print('total: traduzidos', sum(v['traduzido'] for v in c.values()), '| pendentes', sum(v['pendente'] for v in c.values()))


def novo(qtd, prefixo='', memoria=True):
    import glossario
    abertos = _abertos(); itens = []
    for arq in T.arquivos():
        if not arq.startswith(prefixo):
            continue
        for chave, cont in T.ler(os.path.join(T.TEXTOS, arq)).items():
            antes = ''
            for k, lin in cont.items():
                if k.startswith('_'):
                    continue
                for col, (en, pt) in ((c, v) for c, v in lin.items() if not c.startswith('_')):
                    if pt is None and (arq, chave, k, col) not in abertos:
                        itens.append(dict(arq=arq, chave=chave, linha=k, col=col, en=en, pt=None,
                                          quem=lin.get('_quem', ''), antes=antes))
                    antes = en
                if len(itens) >= qtd:
                    break
            if len(itens) >= qtd:
                break
        if len(itens) >= qtd:
            break
    if not itens:
        print('nada pendente em textos/' + prefixo); return
    os.makedirs(LOTES, exist_ok=True)
    n = 1 + max([int(os.path.basename(p)[1:5]) for p in glob.glob(os.path.join(LOTES, 'L[0-9][0-9][0-9][0-9]*.json'))] + [0])
    nome = f'L{n:04d}'
    lote = {str(i): x for i, x in enumerate(itens, 1)}
    cont = collections.Counter()
    if memoria:
        from memoria import Memoria, nomes_proprios
        m = Memoria(); nomes = nomes_proprios()
        for x in lote.values():
            t, pt = m.sugerir(x['en'], nomes)
            if t:
                x['pt'] = pt; x['memoria'] = t; cont[t] += 1
    json.dump({i: {k: v for k, v in x.items() if k != 'antes'} for i, x in lote.items()},
              open(os.path.join(LOTES, nome + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    resto = {i: x for i, x in lote.items() if x['pt'] is None}
    g = glossario.carregar(); termos = {}
    for x in resto.values():
        for t in glossario.termos_em(x['en'], g):
            termos[t['termo']] = t
    print(f'# lote {nome}: traduza para traducao/lotes/{nome}_pt.json = {{id: PT}}')
    if termos:
        print('#glossário: ' + '; '.join(glossario.formatar(termos.values())))
    ant = None
    for i, x in resto.items():
        grupo = (x['arq'], x['chave'])
        if grupo != ant:
            print(f"## {x['arq']} | {x['chave']}"); ant = grupo
        curto = x['antes'] and x['quem'] and (len(x['en']) < 45 or x['en'].endswith(('...', '?')) and len(x['en']) < 70)
        ctx = f"  «antes: {x['antes'][:160]}»" if curto else ''
        print(f"{i}|{x['quem'] or x['col']}|{x['en']}{ctx}".replace('\n', '\\n'))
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


def _gravar_mudancas(mudancas):
    """mudancas: {arq: [(chave, linha, col, en_esperado | None, pt)]}. Devolve contagem."""
    cont = collections.Counter()
    for arq, lst in mudancas.items():
        p = os.path.join(T.TEXTOS, arq); dados = T.ler(p)
        for chave, k, col, en, pt in lst:
            v = dados.get(chave, {}).get(k, {}).get(col)
            if v is None or (en is not None and v[0] != en):
                cont['EN mudou ou célula não existe'] += 1; continue
            if v[1] != pt:
                v[1] = pt; cont['gravados'] += 1
            else:
                cont['iguais'] += 1
        T.gravar(p, dados)
    return cont


def importar(nome):
    m = collections.defaultdict(list)
    for x in itens_com_pt(nome):
        m[x['arq']].append((x['chave'], x['linha'], x['col'], x['en'], x['pt']))
    cont = _gravar_mudancas(m)
    print(nome, dict(cont))
    for suf in ('.json', '_pt.json'):
        p = os.path.join(LOTES, nome + suf)
        if os.path.exists(p):
            os.remove(p)


def importar_por_linha(arquivo):
    """{cena: {Id: {coluna: PT}}}: cena = nome do container sem extensão (ex.: moviezx00101ba)."""
    onde = {}
    for arq in T.arquivos():
        if arq.startswith('historia/'):
            for chave in T.ler(os.path.join(T.TEXTOS, arq)):
                onde[os.path.basename(chave).split('.')[0]] = (arq, chave)
    m = collections.defaultdict(list); falta = 0
    for cena, linhas in json.load(open(arquivo, encoding='utf-8')).items():
        if cena not in onde:
            falta += 1; continue
        arq, chave = onde[cena]
        for k, cols in linhas.items():
            for col, pt in cols.items():
                m[arq].append((chave, str(k), col, None, pt))
    cont = _gravar_mudancas(m)
    print(os.path.basename(arquivo), dict(cont), '| cenas não encontradas:', falta)


if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'resumo'
    if cmd == 'resumo':
        resumo()
    elif cmd == 'novo':
        args = [a for a in sys.argv[2:] if not a.startswith('--')]
        novo(int(args[0]), args[1] if len(args) > 1 else '', '--sem-memoria' not in sys.argv)
    elif cmd == 'importar':
        importar(sys.argv[2])
    elif cmd == 'importar-por-linha':
        importar_por_linha(sys.argv[2])
    else:
        print(__doc__)
