"""Lotes de tradução do CZN sobre textos/: o que falta (PT null) sai em lotes, o tradutor devolve o PT e o lote volta.

Uso (a partir de ChaosZeroNightmare/, com o Python 3.14 do projeto):
  python extrator/lotes.py resumo
      traduzidos e pendentes por pasta (e por arquivo com --arquivos).
  python extrator/lotes.py estado
      grava STATUS.md (mapa por arquivo: ✅ completo, 🔄 parcial com %, ⬜ não iniciado) e o bloco "Progresso" do
      ROADMAP.md. Rode depois de importar lotes. Também roda o "glossario".
  python extrator/lotes.py glossario
      confere o glossario.json (formato comum) e regrava a tabela da seção 2 do TRANSLATION_GUIDE.md.
  python extrator/lotes.py novo <qtd> [prefixo] [--sem-memoria]
      próximas <qtd> pendências. Sem prefixo, segue a ordem de prioridade (ORDEM): interface (ui_* antes), história principal,
      outras histórias, cenas, tabelas. Com prefixo, só textos/<prefixo> (ex.: historia/story_main_part1, interface/ui_).
      A memória resolve o que puder (mesmo EN já traduzido; textos sem nada a traduzir). O resto é listado:
        #glossário: termos do glossário presentes no lote ("EN = PT (gênero) [notas]")
        ## arquivo
        id|quem fala ou chave|EN                (com «antes: …» em falas curtas da história e das cenas)
      Grava traducao/lotes/L0001.json. O tradutor grava traducao/lotes/L0001_pt.json = {id: PT}.
  python extrator/lotes.py revisar <qtd> [prefixo] [--qa TIPO] [--busca REGEX] [--chaves k1,k2] [--sugerir]
      lote de textos JÁ traduzidos, para corrigir: os sinalizados pelo último qa.py (--qa acento, --qa misto...),
      os que casam com a expressão (no EN ou no PT) ou as chaves dadas. Cada item mostra o EN e o PT atual
      ("  PT: ..."). O tradutor grava em L0001_pt.json só os ids que mudam; os outros ficam como estão.
      --sugerir (para --qa acento/acento?): troca os '?' pela palavra acentuada mais comum de textos/ e os '?'
      soltos por "à", "—" ou "é" conforme o contexto, e já grava no L0001_pt.json os textos resolvidos por
      inteiro; lista só os que faltam. Confira o L0001_pt.json antes de importar (ex.: "dá"/"dê").
  python extrator/lotes.py importar L0001
      leva o PT do lote (memória + L0001_pt.json) para textos/, só onde o EN ainda confere, e apaga o lote.
      Recusa o lote inteiro se o L0001_pt.json não for UTF-8/JSON válido ou se algum PT vier corrompido
      ("?" no lugar de acento, mojibake): corrija o arquivo e importe de novo.
  python extrator/lotes.py ver <prefixo ou chave> [--pendentes|--traduzidos] [--busca REGEX] [--limite N]
      lista arq|chave|EN|PT sem gravar nada (para consultar contexto, conferir uma área ou achar um termo).
  python extrator/lotes.py formatar
      regrava textos/ no formato do projeto (UTF-8, uma linha por texto, LF), se algo foi gravado por fora.
Antes de importar, rode "python extrator/qa.py --lote L0001" e revise o que for sinalizado.

Não escreva scripts para traduzir, consultar ou corrigir textos: estes comandos cobrem o fluxo. O PT do lote vai
num arquivo JSON gravado pela ferramenta de escrita de arquivos do agente, nunca por argumento, pipe ou echo no
terminal (o PowerShell troca acentos por "?").

O legado (textos/legado/, chaves enact@) não entra em lotes: o jogo não usa esses textos (teste D).
"""
import collections
import glob
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')
sys.stderr.reconfigure(encoding='utf-8')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import textos as T  # noqa: E402
sys.path.append(os.path.join(os.path.dirname(T.RAIZ), 'common'))   # no fim: não encobre os módulos do jogo
import integridade as I  # noqa: E402
import estado as E  # noqa: E402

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


def _proximo_nome():
    os.makedirs(LOTES, exist_ok=True)
    n = 1 + max([int(os.path.basename(p)[1:5]) for p in glob.glob(os.path.join(LOTES, 'L[0-9][0-9][0-9][0-9]*.json'))] + [0])
    return f'L{n:04d}'


def _linha(s):
    return (s or '').replace('\n', '\\n')


def ver(alvo, estado='', busca='', limite=200):
    """Lista arq|chave|EN|PT de um prefixo de textos/ (ou de uma chave exata), sem gravar nada."""
    rx = re.compile(busca, re.I) if busca else None
    n = 0
    arqs = _arquivos(alvo) or _arquivos()
    for arq in arqs:
        for chave, v in T.ler(arq).items():
            if not arq.startswith(alvo) and chave != alvo:
                continue
            if (estado == 'pendentes' and v[1] is not None) or (estado == 'traduzidos' and v[1] is None):
                continue
            if rx and not (rx.search(v[0] or '') or rx.search(v[1] or '')):
                continue
            quem = f' ({v[2]})' if len(v) > 2 and v[2] else ''
            print(f'{arq}|{chave}{quem}|{_linha(v[0])}|{_linha(v[1]) if v[1] is not None else "(pendente)"}')
            n += 1
            if n >= limite:
                print(f'# parou em {limite} (use --limite N)')
                return
    print(f'# {n} texto(s)')


def revisar(qtd, prefixo='', qa='', busca='', chaves='', sugerir=False):
    """Lote de textos já traduzidos para correção (do qa.json, de uma busca ou de chaves)."""
    abertos = _abertos()
    problemas = {}
    if qa:
        caminho = os.path.join(T.TRADUCAO, 'qa.json')
        if not os.path.exists(caminho):
            sys.exit('rode antes: python extrator/qa.py')
        for tipo, lst in json.load(open(caminho, encoding='utf-8')).items():
            if tipo == qa or tipo.split(':')[0] == qa:
                for x in lst:
                    problemas.setdefault((x['arq'], x['chave']), x['problema'])
        if not problemas:
            print(f'nada com o tipo "{qa}" no último qa.json')
            return
    rx = re.compile(busca, re.I) if busca else None
    lista = set(c.strip() for c in chaves.split(',') if c.strip())
    itens = []
    for arq in _arquivos(prefixo):
        for chave, v in T.ler(arq).items():
            if v[1] is None or (arq, chave) in abertos:
                continue
            if qa and (arq, chave) not in problemas:
                continue
            if rx and not (rx.search(v[0] or '') or rx.search(v[1])):
                continue
            if lista and chave not in lista:
                continue
            if not (qa or rx or lista):
                continue
            itens.append(dict(arq=arq, chave=chave, en=v[0], pt=v[1], quem=v[2] if len(v) > 2 else '',
                              revisao=problemas.get((arq, chave), 'revisao')))
            if len(itens) >= qtd:
                break
        if len(itens) >= qtd:
            break
    if not (qa or rx or lista):
        sys.exit('diga o que revisar: --qa TIPO, --busca REGEX ou --chaves k1,k2')
    if not itens:
        print('nada para revisar com esses filtros')
        return
    nome = _proximo_nome()
    lote = {str(i): x for i, x in enumerate(itens, 1)}
    resolvidos = {}
    if sugerir:
        vocab = I.vocabulario(v[1] for a in _arquivos() for v in T.ler(a).values())
        resolvidos = I.preencher_sugestoes(lote, vocab, os.path.join(LOTES, nome + '_pt.json'))
    json.dump(lote, open(os.path.join(LOTES, nome + '.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    print(f'# lote de revisão {nome}: grave em traducao/lotes/{nome}_pt.json = {{id: PT corrigido}} só os ids que mudam '
          f'(regras em TRANSLATION_GUIDE.md)')
    if sugerir:
        print(f'# --sugerir: {len(resolvidos)} acento(s) resolvidos já estão no {nome}_pt.json (confira com qa.py --lote); '
              'abaixo, só os que faltam, com a sugestão parcial')
    ant = None
    for i, x in lote.items():
        if i in resolvidos:
            continue
        if x['arq'] != ant:
            print(f"## {x['arq']}")
            ant = x['arq']
        motivo = f"  [{x['revisao']}]" if x['revisao'] != 'revisao' else ''
        sug = f"\n  SUGESTÃO: {_linha(x['sugestao'])}" if 'sugestao' in x else ''
        print(f"{i}|{x['quem'] or x['chave']}|{_linha(x['en'])}{motivo}\n  PT: {_linha(x['pt'])}{sug}")
    print(f'#contagem: {len(lote) - len(resolvidos)} para revisar')


def estado():
    c = {}
    for arq in T.arquivos():
        if arq.startswith(IGNORAR):
            continue
        vs = list(T.ler(arq).values())
        trad = sum(v[1] is not None for v in vs)
        c[arq] = (trad, len(vs) - trad)
    nota = ('O legado (`textos/legado/`) fica de fora: o jogo não usa esses textos. Para traduzir um arquivo: '
            '`python extrator/lotes.py novo <qtd> <arquivo>`.')
    for linha in E.gerar(T.RAIZ, c, lambda a: a.split('/')[0], 'Chaos Zero Nightmare', nota):
        print(linha)
    print('-> STATUS.md e bloco "Progresso" do ROADMAP.md')
    glossario_guia()


def glossario_guia():
    """Confere o glossario.json (formato comum) e regrava a tabela da seção 2 do TRANSLATION_GUIDE.md."""
    G, _ = glossario()
    g = json.load(open(GLOSSARIO, encoding='utf-8'))
    for e in G.validar(g):
        print('glossário:', e)
    G.atualizar_guia(os.path.join(T.RAIZ, 'TRANSLATION_GUIDE.md'), g)
    print(f'-> seção 2 do TRANSLATION_GUIDE.md ({len(g)} termos)')


def formatar():
    n = 0
    for arq in T.arquivos():
        caminho = os.path.join(T.TEXTOS, arq)
        bruto = open(caminho, 'rb').read()
        dados = json.loads(bruto.decode('utf-8-sig'))
        if bruto != T.formatar(dados).encode('utf-8'):
            T.gravar(caminho, dados)
            n += 1
            print('regravado:', arq)
    print(f'{n} arquivo(s) regravado(s)')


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
    nome = _proximo_nome()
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
    print(f'# lote {nome}: traduza para traducao/lotes/{nome}_pt.json = {{id: PT}} (regras em TRANSLATION_GUIDE.md)')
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
    pts = I.ler_pt(p, lote) if os.path.exists(p) else {}
    r = []
    for i, x in lote.items():
        pt = pts.get(i, x.get('pt'))
        if pt is not None:
            r.append(dict(x, pt=pt, id=i))
    return r


def importar(nome):
    itens = itens_com_pt(nome)
    I.recusar_corrompidos(nome, itens)
    por_arq = collections.defaultdict(list)
    for x in itens:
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
    elif cmd == 'estado':
        estado()
    elif cmd == 'glossario':
        glossario_guia()
    elif cmd == 'novo':
        args = [a for a in sys.argv[2:] if not a.startswith('--')]
        novo(int(args[0]), args[1] if len(args) > 1 else '', '--sem-memoria' not in sys.argv)
    elif cmd == 'importar':
        importar(sys.argv[2])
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
            revisar(int(args[0]), args[1] if len(args) > 1 else '', opc.get('qa', ''), opc.get('busca', ''),
                    opc.get('chaves', ''), 'sugerir' in opc)
    elif cmd == 'formatar':
        formatar()
    else:
        print(__doc__)
