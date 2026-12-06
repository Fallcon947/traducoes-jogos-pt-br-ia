"""Revisão por contexto da história, capítulo por capítulo (itens de contexto/varredura.json).

Uso:
  python extrator/revisar.py capitulos [prefixo]
      tabela dos arquivos de textos/historia com itens a revisar: sinalizados pela varredura, correções
      parciais já sugeridas (contexto/por_linha_parcial) e se o capítulo já foi revisado
      (existe contexto/por_linha/<arquivo do capítulo>).
  python extrator/revisar.py capitulo "<arquivo>" [--janela 3] [--tipos comandante,genero_falante,...]
      ex.: revisar.py capitulo "historia/01 Historia principal/002 01 Graffiti Art.json"
      lista, na ordem da história, os itens do capítulo com as falas vizinhas.
  python extrator/revisar.py <inicio> <qtd> [--tipos ...] [--janela 3]      (lista corrida, todos os capítulos)

Formato (agrupado por cena):
  ## cena — nome da fase
  · id|quem|EN || PT                            (vizinhas, só para contexto)
  > id|coluna|quem|EN || PT   «tipo: nota»      (item sinalizado: decida se corrige)
      «sugestão: PT»                            (correção parcial já sugerida por um agente: confira)
A correção de um capítulo vai para contexto/por_linha/<arquivo do capítulo> no formato {cena: {Id: {coluna: PT}}};
depois: python extrator/lotes.py importar-por-linha "<esse arquivo>".
Gênero de quem fala: contexto/generos.json.
"""
import collections, glob, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import textos as T
sys.stdout.reconfigure(encoding='utf-8')
RAIZ = T.RAIZ
CONTEXTO = os.path.join(RAIZ, 'contexto')
TIPOS = ['comandante', 'comandante_ouvinte', 'genero_falante', 'genero_terceiro', 'tu', 'frame_ela']


def arg(n, p):
    return sys.argv[sys.argv.index(n) + 1] if n in sys.argv else p


def itens(tipos=None):
    d = json.load(open(os.path.join(CONTEXTO, 'varredura.json'), encoding='utf-8'))
    r = []; vistos = set()
    for t in tipos or TIPOS:
        for x in sorted(d.get(t, []), key=lambda x: (x['cena'], x['id'])):
            k = (x['cena'], x['id'], x['col'])
            if k not in vistos:
                vistos.add(k); r.append(dict(x, tipo=t))
    return r


def parciais():
    """{cena: {(id, col): PT}} das correções sugeridas e ainda não revisadas."""
    r = collections.defaultdict(dict)
    for p in sorted(glob.glob(os.path.join(CONTEXTO, 'por_linha_parcial', '*.json'))):
        for cena, linhas in json.load(open(p, encoding='utf-8')).items():
            for i, cols in linhas.items():
                for col, pt in cols.items():
                    r[cena][(int(i) if str(i).isdigit() else i, col)] = pt
    return r


def capitulos_da_historia():
    """{arquivo: [(cena, nome)]} na ordem dos arquivos de textos/historia."""
    r = {}
    for arq, chave, cont in T.todos():
        if T.FILMES in chave:
            r.setdefault(arq, []).append((os.path.basename(chave).split('.')[0], cont.get('_nome', '')))
    return r


def mostrar(cenas_ordem, por_cena, sugestoes, cenas, jan):
    quem_g = set()
    for cena, nome in cenas_ordem:
        xs = por_cena.get(cena, []); sug = sugestoes.get(cena, {})
        if not xs and not sug:
            continue
        linhas = cenas.get(cena, []); idx = {(l[0], l[2]): k for k, l in enumerate(linhas)}
        alvo = {(x['id'], x['col']): x for x in xs}
        ver = set()
        for chave in set(alvo) | set(sug):
            k = idx.get(chave)
            if k is not None:
                ver |= set(range(max(0, k - jan), min(len(linhas), k + jan + 1)))
        print(f'## {cena}' + (f' — {nome}' if nome else ''))
        ant = None
        for k in sorted(ver):
            if ant is not None and k != ant + 1:
                print('  …')
            ant = k
            i, t, col, quem, en, pt = linhas[k]
            quem_g.add(quem)
            e = en.replace('\n', '\\n'); p = pt.replace('\n', '\\n')
            x = alvo.get((i, col)); s = sug.get((i, col))
            if x or s:
                nota = f"   «{x['tipo']}: {x['nota']}»" if x else '   «sem sinal da varredura»'
                print(f'> {i}|{col}|{quem}|{e} || {p}{nota}')
                if s:
                    print(f"    «sugestão: {s.replace(chr(10), chr(92) + 'n')}»")
            else:
                print(f'· {i}|{quem}|{e} || {p}')
    gen = json.load(open(os.path.join(CONTEXTO, 'generos.json'), encoding='utf-8'))
    g = {q: gen[q][0] for q in sorted(quem_g) if q in gen}
    print('#gêneros: ' + ', '.join(f'{q}={v}' for q, v in g.items()))


def tabela(prefixo=''):
    caps = capitulos_da_historia(); sinal = collections.Counter(); sug = parciais()
    cena_arq = {c: a for a, cs in caps.items() for c, _ in cs}
    for x in itens():
        sinal[cena_arq.get(x['cena'])] += 1
    tot = [0, 0, 0]
    for arq, cs in caps.items():
        if not arq.startswith(prefixo):
            continue
        n_sug = sum(len(sug.get(c, {})) for c, _ in cs)
        if not sinal[arq] and not n_sug:
            continue
        feito = os.path.exists(os.path.join(CONTEXTO, 'por_linha', arq))
        print(f"{'[x]' if feito else '[ ]'} {arq:75} sinalizados {sinal[arq]:4}  sugestões {n_sug:4}")
        tot[0] += 1; tot[1] += sinal[arq]; tot[2] += n_sug
    print(f'#capítulos com itens: {tot[0]} | sinalizados {tot[1]} | sugestões {tot[2]}')


def main():
    jan = int(arg('--janela', 3)); tipos = arg('--tipos', None)
    tipos = tipos.split(',') if tipos else None
    if sys.argv[1] == 'capitulos':
        tabela(sys.argv[2] if len(sys.argv) > 2 and not sys.argv[2].startswith('--') else '')
        return
    cenas = T.cenas(); sug = parciais()
    if sys.argv[1] == 'capitulo':
        arq = sys.argv[2].replace('\\', '/')
        ordem = capitulos_da_historia().get(arq)
        if not ordem:
            print('arquivo não encontrado em textos/:', arq); return
        nomes = {c for c, _ in ordem}
        por_cena = collections.defaultdict(list)
        for x in itens(tipos):
            if x['cena'] in nomes:
                por_cena[x['cena']].append(x)
        mostrar(ordem, por_cena, {c: sug[c] for c in nomes if c in sug}, cenas, jan)
        print(f'#capítulo {arq}: {sum(map(len, por_cena.values()))} sinalizados, '
              f'{sum(len(sug.get(c, {})) for c in nomes)} sugestões | grave em contexto/por_linha/{arq}')
        return
    ini, n = int(sys.argv[1]), int(sys.argv[2])
    todos = itens(tipos); lst = todos[ini:ini + n]
    por_cena = collections.defaultdict(list)
    for x in lst:
        por_cena[x['cena']].append(x)
    mostrar([(c, '') for c in por_cena], por_cena, {}, cenas, jan)
    print(f'#itens {ini}-{ini + len(lst)} de {len(todos)}')


if __name__ == '__main__':
    main()
