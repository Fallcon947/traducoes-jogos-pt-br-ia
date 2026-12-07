"""Lotes de tradução sobre textos/: o que falta (PT null) sai em lotes, o tradutor devolve o PT e o lote volta.

Uso:
  python extrator/lotes.py resumo                         # traduzidos e pendentes por pasta de textos/
  python extrator/lotes.py estado                         # grava STATUS.md (mapa por arquivo: ✅ 🔄 ⬜, %, pendentes)
                                                          # e o bloco "Progresso" do ROADMAP.md; rode depois de importar
  python extrator/lotes.py glossario                      # confere o glossario.json e regrava a seção 2 do guia
  python extrator/lotes.py novo <qtd> [prefixo] [--sem-memoria]
      próximas <qtd> pendências de textos/<prefixo> (ex.: historia/, itens/item.json). A memória de
      tradução resolve o que puder; o resto é listado para o tradutor:
        #glossário: termos do glossário presentes no lote ("EN = PT (gênero)")
        ## arquivo | container
        id|quem fala ou coluna|EN            (com «antes: …» em falas curtas da história)
      Grava traducao/lotes/L0001.json (o lote). O tradutor grava traducao/lotes/L0001_pt.json = {id: PT}.
  python extrator/lotes.py revisar <qtd> [prefixo] [--qa TIPO] [--busca REGEX] [--sugerir]
      lote de textos JÁ traduzidos, para corrigir: os sinalizados pelo último qa.py (--qa acento, --qa misto...)
      ou os que casam com a expressão (no EN ou no PT). Cada item mostra o EN e o PT atual ("  PT: ...").
      O tradutor grava em L0001_pt.json só os ids que mudam; os outros ficam como estão.
      --sugerir (para --qa acento/acento?): troca os '?' pela palavra acentuada mais comum de textos/ e os '?'
      soltos por "à", "—" ou "é" conforme o contexto, e já grava no L0001_pt.json os textos resolvidos por
      inteiro; lista só os que faltam. Confira o L0001_pt.json antes de importar (ex.: "dá"/"dê").
  python extrator/lotes.py importar L0001
      leva o PT do lote (memória + L0001_pt.json) para textos/, só onde o EN ainda confere, e apaga o lote.
      Recusa o lote inteiro se o L0001_pt.json não for UTF-8/JSON válido ou se algum PT vier corrompido
      ("?" no lugar de acento, mojibake): corrija o arquivo e importe de novo.
  python extrator/lotes.py importar-por-linha <arquivo.json>
      correções de falas específicas da história: {cena: {Id: {coluna: PT}}} (revisão por contexto).
  python extrator/lotes.py ver <prefixo> [--pendentes|--traduzidos] [--busca REGEX] [--limite N]
      lista arq|chave|linha|coluna|EN|PT sem gravar nada.
Antes de importar, rode "python extrator/qa.py --lote L0001" e revise só o que for sinalizado.

Não escreva scripts para traduzir, consultar ou corrigir textos: estes comandos cobrem o fluxo. O PT do lote vai
num arquivo JSON gravado pela ferramenta de escrita de arquivos do agente, nunca por argumento, pipe ou echo no
terminal (o PowerShell troca acentos por "?").
"""
import collections, glob, json, os, re, sys
sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import textos as T
sys.path.append(os.path.join(os.path.dirname(T.RAIZ), 'common'))
import integridade as I
import estado as E

LOTES = os.path.join(T.TRADUCAO, 'lotes')


def _abertos():
    """Itens que já estão em lotes não importados: {(arq, chave, linha, col)}."""
    r = set()
    for p in glob.glob(os.path.join(LOTES, 'L*.json')):
        if not p.endswith('_pt.json'):
            for x in json.load(open(p, encoding='utf-8')).values():
                r.add((x['arq'], x['chave'], x['linha'], x['col']))
    return r


def _area(arq):
    return '/'.join(arq.split('/')[:2]) if arq.startswith(('historia/', 'interface/telas')) else arq.split('/')[0]


def resumo():
    c = collections.defaultdict(collections.Counter)
    for arq, *_, pt, _ in T.entradas():
        c[_area(arq)]['traduzido' if pt is not None else 'pendente'] += 1
    for p in sorted(c):
        print(f"{p:45} traduzidos {c[p]['traduzido']:7}  pendentes {c[p]['pendente']:6}")
    print('total: traduzidos', sum(v['traduzido'] for v in c.values()), '| pendentes', sum(v['pendente'] for v in c.values()))


def estado():
    c = collections.defaultdict(lambda: [0, 0])
    partes = collections.defaultdict(lambda: collections.defaultdict(lambda: [0, 0]))
    for arq, chave, *_, pt, _ in T.entradas():
        c[arq][pt is None] += 1
        partes[arq][chave.rsplit('/', 1)[-1]][pt is None] += 1
    partes = {a: {p: tuple(v) for p, v in d.items()} for a, d in partes.items()}
    for linha in E.gerar(T.RAIZ, {a: tuple(v) for a, v in c.items()}, _area, 'Punishing: Gray Raven',
                         'Pendentes incluem marcadores e nomes que talvez fiquem em inglês; a memória dos lotes '
                         'marca esses como "manter". Para traduzir um arquivo ou tabela: '
                         '`python extrator/lotes.py novo <qtd> <arquivo>`.', partes, 'tabela'):
        print(linha)
    print('-> STATUS.md e bloco "Progresso" do ROADMAP.md')
    glossario_guia()


def glossario_guia():
    """Confere o glossario.json (formato comum) e regrava a tabela da seção 2 do TRANSLATION_GUIDE.md."""
    import glossario as GL
    g = json.load(open(GL.ARQ, encoding='utf-8'))
    for e in GL.comum.validar(g):
        print('glossário:', e)
    GL.comum.atualizar_guia(GL.GUIA, g)
    print(f'-> seção 2 do TRANSLATION_GUIDE.md ({len(g)} termos)')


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


def _linha(s):
    return (s or '').replace('\n', '\\n')


def ver(prefixo='', estado='', busca='', limite=200):
    """Lista arq|chave|linha|coluna|EN|PT de textos/<prefixo>, sem gravar nada."""
    rx = re.compile(busca, re.I) if busca else None
    n = 0
    for arq, chave, k, col, en, pt, lin in T.entradas():
        if not arq.startswith(prefixo):
            continue
        if (estado == 'pendentes' and pt is not None) or (estado == 'traduzidos' and pt is None):
            continue
        if rx and not (rx.search(en or '') or rx.search(pt or '')):
            continue
        quem = f" ({lin['_quem']})" if lin.get('_quem') else ''
        print(f'{arq}|{chave}|{k}|{col}{quem}|{_linha(en)}|{_linha(pt) if pt is not None else "(pendente)"}')
        n += 1
        if n >= limite:
            print(f'# parou em {limite} (use --limite N)')
            return
    print(f'# {n} texto(s)')


def revisar(qtd, prefixo='', qa='', busca='', sugerir=False):
    """Lote de textos já traduzidos para correção (do último qa.json ou de uma busca)."""
    if not (qa or busca):
        sys.exit('diga o que revisar: --qa TIPO ou --busca REGEX')
    problemas = {}
    if qa:
        caminho = os.path.join(T.TRADUCAO, 'qa.json')
        if not os.path.exists(caminho):
            sys.exit('rode antes: python extrator/qa.py')
        for tipo, lst in json.load(open(caminho, encoding='utf-8')).items():
            if tipo == qa:
                for x in lst:
                    problemas.setdefault((x['arq'], x['chave'], str(x['linha']), x['col']), x['problema'])
        if not problemas:
            print(f'nada com o tipo "{qa}" no último qa.json'); return
    rx = re.compile(busca, re.I) if busca else None
    abertos = _abertos(); itens = []
    for arq, chave, k, col, en, pt, lin in T.entradas():
        if pt is None or not arq.startswith(prefixo) or (arq, chave, k, col) in abertos:
            continue
        if qa and (arq, chave, str(k), col) not in problemas:
            continue
        if rx and not (rx.search(en or '') or rx.search(pt)):
            continue
        itens.append(dict(arq=arq, chave=chave, linha=k, col=col, en=en, pt=pt, quem=lin.get('_quem', ''),
                          revisao=problemas.get((arq, chave, str(k), col), 'revisao')))
        if len(itens) >= qtd:
            break
    if not itens:
        print('nada para revisar com esses filtros'); return
    os.makedirs(LOTES, exist_ok=True)
    n = 1 + max([int(os.path.basename(p)[1:5]) for p in glob.glob(os.path.join(LOTES, 'L[0-9][0-9][0-9][0-9]*.json'))] + [0])
    nome = f'L{n:04d}'
    lote = {str(i): x for i, x in enumerate(itens, 1)}
    resolvidos = {}
    if sugerir:
        vocab = I.vocabulario(pt for *_, pt, _ in T.entradas())
        resolvidos = I.preencher_sugestoes(lote, vocab, os.path.join(LOTES, nome + '_pt.json'))
    json.dump(lote, open(os.path.join(LOTES, nome + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    print(f'# lote de revisão {nome}: grave em traducao/lotes/{nome}_pt.json = {{id: PT corrigido}} só os ids que mudam')
    if sugerir:
        print(f'# --sugerir: {len(resolvidos)} acento(s) resolvidos já estão no {nome}_pt.json (confira com qa.py --lote); '
              'abaixo, só os que faltam, com a sugestão parcial')
    ant = None
    for i, x in lote.items():
        if i in resolvidos:
            continue
        if (x['arq'], x['chave']) != ant:
            print(f"## {x['arq']} | {x['chave']}"); ant = (x['arq'], x['chave'])
        motivo = f"  [{x['revisao']}]" if x['revisao'] != 'revisao' else ''
        sug = f"\n  SUGESTÃO: {_linha(x['sugestao'])}" if 'sugestao' in x else ''
        print(f"{i}|{x['quem'] or x['col']}|{_linha(x['en'])}{motivo}\n  PT: {_linha(x['pt'])}{sug}")
    print(f'#contagem: {len(lote) - len(resolvidos)} para revisar')


def itens_com_pt(nome):
    """Itens do lote com o PT (memória ou do tradutor)."""
    lote = json.load(open(os.path.join(LOTES, nome + '.json'), encoding='utf-8'))
    p = os.path.join(LOTES, nome + '_pt.json')
    pts = I.ler_pt(p, lote) if os.path.exists(p) else {}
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
    itens = itens_com_pt(nome)
    I.recusar_corrompidos(nome, itens)
    m = collections.defaultdict(list)
    for x in itens:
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
    I.recusar_corrompidos(os.path.basename(arquivo), [dict(id=f'{c}/{k}', chave=col, en='', pt=pt)
                                                       for lst in m.values() for c, k, col, _, pt in lst if pt])
    cont = _gravar_mudancas(m)
    print(os.path.basename(arquivo), dict(cont), '| cenas não encontradas:', falta)


if __name__ == '__main__':
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'resumo'
    if cmd == 'resumo':
        resumo()
    elif cmd == 'estado':
        estado()
    elif cmd == 'glossario':
        glossario_guia()
    elif cmd == 'novo':
        args = [a for a in sys.argv[2:] if not a.startswith('--')]
        novo(int(args[0]), args[1] if len(args) > 1 else '', '--sem-memoria' not in sys.argv)
    elif cmd == 'importar':
        importar(sys.argv[2])
    elif cmd == 'importar-por-linha':
        importar_por_linha(sys.argv[2])
    elif cmd in ('ver', 'revisar'):
        args, opc = [], {}
        it = iter(sys.argv[2:])
        for a in it:
            if a in ('--pendentes', '--traduzidos'):
                opc['estado'] = a[2:]
            elif a == '--sugerir':
                opc['sugerir'] = True
            elif a.startswith('--'):
                opc[a[2:]] = next(it, '')
            else:
                args.append(a)
        if cmd == 'ver':
            ver(args[0] if args else '', opc.get('estado', ''), opc.get('busca', ''), int(opc.get('limite', 200)))
        else:
            revisar(int(args[0]), args[1] if len(args) > 1 else '', opc.get('qa', ''), opc.get('busca', ''), 'sugerir' in opc)
    else:
        print(__doc__)
