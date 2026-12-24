"""Lotes de tradução sobre textos/, comuns a todos os jogos.

O que falta (PT null) sai em lotes, o tradutor devolve o PT e o lote volta. Cada jogo descreve os seus textos
num adaptador (classe com os atributos e métodos de `Jogo`, abaixo) e chama `main(jogo)` no seu
`extrator/lotes.py`. Os comandos, as mensagens e o formato dos lotes são os mesmos em todos os jogos.

Uso (a partir da pasta do jogo, com o Python do projeto):
  python extrator/lotes.py resumo [--arquivos]
      traduzidos e pendentes por pasta (ou por arquivo) e os lotes abertos.
  python extrator/lotes.py estado
      regrava no ROADMAP.md o bloco "Progresso", a linha de progresso de cada etapa e o "Mapa por arquivo"
      (🔄 parcial com %, ⬜ não iniciado) e a % dos README. Rode depois de importar lotes. Também roda o "glossario".
  python extrator/lotes.py glossario
      confere o glossario.json (formato comum) e regrava a tabela da seção 2 do TRANSLATION_GUIDE.md.
  python extrator/lotes.py novo <qtd> [prefixo] [--busca REGEX] [--desde COMMIT] [--sem-memoria]
      próximas <qtd> pendências de textos/<prefixo> (sem prefixo, na ordem de prioridade do jogo); com --busca, só
      as que casam com a expressão na chave ou no EN (ex.: --busca "story_map|main_story"); com --desde, só as
      que a atualização trouxe depois do commit dado (texto novo, EN mudado ou PT que voltou a null). A memória de
      tradução resolve o que puder; o resto é listado para o tradutor:
        #glossário: termos do glossário presentes no lote ("EN = PT (gênero) [notas]")
        ## grupo (arquivo, ou arquivo | container)
        id|quem fala ou coluna|EN            (com «antes: …» em falas curtas)
      Um EN que se repete no lote (com o mesmo quem fala) aparece uma vez só, com "(×N)" no fim: traduza uma vez,
      e o importar copia o PT para as outras N-1 ocorrências (gravar o id de uma delas no _pt.json vale mais).
      Um EN só de pontuação ("...", "!?", "—") já sai com o PT igual ao EN e não é listado.
      Grava traducao/lotes/L0001.json (o lote). O tradutor grava traducao/lotes/L0001_pt.json = {id: PT}.
  python extrator/lotes.py revisar <qtd> [prefixo] [--qa TIPO] [--busca REGEX] [--chaves k1,k2] [--desde COMMIT]
                                     [--sugerir | --regras ARQUIVO]
      lote de textos JÁ traduzidos, para corrigir: os sinalizados pelo último qa.py (--qa acento, --qa misto...),
      os que casam com a expressão (no EN ou no PT) ou as chaves dadas. Cada item mostra o EN e o PT atual
      ("  PT: ..."). O tradutor grava em L0001_pt.json só os ids que mudam; os outros ficam como estão. Um EN
      repetido (com o mesmo quem fala) aparece uma vez, com "(×N)": a correção gravada para ele vale para as
      repetições (um id gravado à parte fica com o PT próprio).
      --sugerir (para --qa acento/acento?): troca os '?' pela palavra acentuada mais comum de textos/ e os '?'
      soltos por "à", "—" ou "é" conforme o contexto, e já grava no L0001_pt.json os textos resolvidos por
      inteiro; lista só os que faltam. Confira o L0001_pt.json antes de importar (ex.: "dá"/"dê").
      --desde: só os textos cujo PT mudou desde o commit (ex.: origin/main, para corrigir só o que o branch traduziu).
      --regras (troca de um termo do glossário em muitos textos): arquivo JSON com uma lista de
      [regex do EN, regex do PT, substituição], aplicadas em ordem a cada PT cujo EN casa com a primeira ("" = todos;
      grupos com \\1). O lote só leva os textos que mudam, já gravados no L0001_pt.json, e a saída mostra quantos
      cada regra mudou, com exemplos. Confira, rode o qa.py --lote e importe. Grave o arquivo de regras em
      traducao/lotes/ (fora do git) e apague-o no fim.
  python extrator/lotes.py importar L0001
      leva o PT do lote (memória + L0001_pt.json) para textos/, só onde o EN ainda confere, e apaga o lote.
      Recusa o lote inteiro se o L0001_pt.json não for UTF-8/JSON válido ou se algum PT vier corrompido
      ("?" no lugar de acento, mojibake) ou se um EN só de pontuação ("...") recebeu um PT com palavras (ids
      trocados no _pt.json): corrija o arquivo e importe de novo. Recusa também na branch main
      (trabalhe num branch traducao/<jogo>-<area>; quem mantém o projeto libera com TRADUCOES_PERMITIR_MAIN=1).
  python extrator/lotes.py ver <prefixo ou chave> [--pendentes|--traduzidos] [--busca REGEX] [--limite N]
      lista arquivo|chave|...|EN|PT sem gravar nada (para consultar contexto, conferir uma área ou achar um termo).
  python extrator/lotes.py formatar
      regrava textos/ no formato do projeto, se algo foi gravado por fora.
Antes de importar, rode "python extrator/qa.py --lote L0001" e revise só o que for sinalizado.

Não escreva scripts para traduzir, consultar ou corrigir textos: estes comandos cobrem o fluxo. O PT do lote vai
num arquivo JSON gravado pela ferramenta de escrita de arquivos do agente, nunca por argumento, pipe ou echo no
terminal (o PowerShell troca acentos por "?").
"""
import collections
import glob
import json
import os
import re
import subprocess
import sys

from common import estado as E
from common import glossario as G
from common import integridade as I


class Jogo:
    """Adaptador de um jogo. Os jogos herdam desta classe e preenchem o que for diferente.

    Um texto ("célula") é um dict com arq, os campos de `CAMPOS`, en, pt e quem. É o mesmo formato dos itens
    dos lotes (traducao/lotes/L####.json) e do qa.json.
    """
    NOME = ''                 # nome do jogo (título de um ROADMAP.md novo)
    RAIZ = ''                 # pasta do jogo
    CAMPOS = ('chave',)       # o que identifica um texto dentro do arquivo
    IGNORAR = ()              # prefixos de textos/ fora dos lotes e do QA (contam como "ignorados" no resumo)
    ORDEM = ()                # prioridade dos lotes sem prefixo (prefixos de textos/)
    NOTA_ESTADO = ''          # nota do mapa por arquivo (ROADMAP.md)
    NOME_PARTE = 'parte'      # subdivisão no mapa por arquivo (se `parte` devolver algo)

    @property
    def TEXTOS(self):
        return os.path.join(self.RAIZ, 'textos')

    @property
    def TRADUCAO(self):
        return os.path.join(self.RAIZ, 'traducao')

    @property
    def LOTES(self):
        return os.path.join(self.TRADUCAO, 'lotes')

    @property
    def GLOSSARIO(self):
        return os.path.join(self.RAIZ, 'glossario.json')

    @property
    def GUIA(self):
        return os.path.join(self.RAIZ, 'TRANSLATION_GUIDE.md')

    # ---- leitura e gravação de textos/ (obrigatórios)
    def todos_arquivos(self):
        """Arquivos de textos/ (relativos, com /), em ordem alfabética."""
        return sorted(os.path.relpath(p, self.TEXTOS).replace('\\', '/')
                      for p in glob.glob(os.path.join(self.TEXTOS, '**', '*.json'), recursive=True))

    def ler(self, arq):
        with open(os.path.join(self.TEXTOS, arq), encoding='utf-8') as f:
            return json.load(f)

    def gravar(self, arq, dados):
        raise NotImplementedError

    def formatar(self, dados):
        """Conteúdo do arquivo no formato do projeto (o que `gravar` escreve)."""
        raise NotImplementedError

    def celulas(self, arq, dados=None):
        """Textos de um arquivo, em ordem (dicts como descrito na classe)."""
        raise NotImplementedError

    def valor(self, dados, item):
        """A lista [EN, PT, ...] de `item` dentro de `dados` (para gravar o PT), ou None."""
        raise NotImplementedError

    # ---- apresentação (opcionais)
    def area(self, arq):
        return arq.split('/')[0]

    def grupo(self, x):
        """Cabeçalho "## ..." dos lotes; a fala anterior («antes») não passa de um grupo para outro."""
        return x['arq']

    def rotulo(self, x):
        return x.get('quem') or x['chave']

    def parte(self, x):
        """Subdivisão do arquivo no mapa por arquivo do ROADMAP.md (ex.: tabela), ou None."""
        return None

    def memoria(self):
        """Objeto com sugerir(en) -> (tipo, pt) ou (None, None)."""
        from common.memoria import Memoria
        return Memoria(self.pares())

    # ---- derivados
    def arquivos(self, prefixo=''):
        """Arquivos que entram em lotes e no QA: os do prefixo, ou todos na ordem de prioridade."""
        arqs = [a for a in self.todos_arquivos() if not a.startswith(self.IGNORAR)] if self.IGNORAR \
            else self.todos_arquivos()
        if prefixo:
            return [a for a in arqs if a.startswith(prefixo)]
        if not self.ORDEM:
            return arqs
        return sorted(arqs, key=lambda a: (next((i for i, p in enumerate(self.ORDEM) if a.startswith(p)),
                                                len(self.ORDEM)), a))

    def entradas(self, prefixo=''):
        for arq in self.arquivos(prefixo):
            yield from self.celulas(arq)

    def pares(self):
        """(EN, PT) de tudo o que já está traduzido (PT diferente do EN)."""
        for x in self.entradas():
            if x['pt'] and x['pt'] != x['en']:
                yield x['en'], x['pt']

    def id(self, x):
        return (x['arq'],) + tuple(str(x[c]) for c in self.CAMPOS)

    def carregar_glossario(self):
        return G.carregar(self.GLOSSARIO)


def linha(s):
    return (s or '').replace('\n', '\\n')


# ------------------------------------------------------------------ git: em que branch se está trabalhando

def _git(raiz, *args):
    try:
        r = subprocess.run(['git', '-C', raiz, *args], capture_output=True, text=True, timeout=20)
    except (OSError, subprocess.SubprocessError):
        return None
    return r.stdout.strip() if r.returncode == 0 else None


def conferir_branch(jogo, acao):
    """Na main, recusa gravar (acao='importar'); fora dela, avisa se o branch está atrás da origin/main."""
    branch = _git(jogo.RAIZ, 'rev-parse', '--abbrev-ref', 'HEAD')
    if branch is None:
        return
    if branch == 'main' and os.environ.get('TRADUCOES_PERMITIR_MAIN') != '1':
        if acao == 'importar':
            sys.exit('recusado: você está na branch main. Crie um branch antes de importar:\n'
                     '  git switch -c traducao/<jogo>-<area>\n'
                     'e envie por pull request (CONTRIBUTING.md, seção 6). O lote continua em traducao/lotes/.')
        print('# AVISO: você está na branch main; crie um branch (git switch -c traducao/<jogo>-<area>) antes '
              'de importar.', file=sys.stderr)
        return
    if _git(jogo.RAIZ, 'rev-parse', '--verify', '-q', 'origin/main') is None:
        return
    atras = _git(jogo.RAIZ, 'rev-list', '--count', 'HEAD..origin/main')
    if atras and atras != '0':
        print(f'# AVISO: o branch {branch} está {atras} commit(s) atrás da origin/main (última vez que você '
              'buscou). Rode "git fetch origin" e "git merge origin/main" antes de continuar; se o branch já '
              'entrou na main, crie um novo a partir dela.', file=sys.stderr)


# ------------------------------------------------------------------ lotes

def abertos(jogo):
    """Textos que já estão em lotes não importados: {id}."""
    r = set()
    for p in glob.glob(os.path.join(jogo.LOTES, 'L[0-9][0-9][0-9][0-9].json')):
        with open(p, encoding='utf-8') as f:
            for x in json.load(f).values():
                r.add(jogo.id(x))
    return r


def proximo_nome(jogo):
    os.makedirs(jogo.LOTES, exist_ok=True)
    n = 1 + max([int(os.path.basename(p)[1:5])
                 for p in glob.glob(os.path.join(jogo.LOTES, 'L[0-9][0-9][0-9][0-9]*.json'))] + [0])
    return f'L{n:04d}'


def _curto(x):
    """Fala curta (ou que termina em "..."/"?"): mostra a anterior como contexto."""
    en = x['en'] or ''
    return bool(x['antes'] and x['quem'] and (len(en) < 45 or en.endswith(('...', '?')) and len(en) < 70))


def resumo(jogo, por_arquivo=False):
    c = collections.defaultdict(collections.Counter)
    for arq in jogo.todos_arquivos():
        pasta = arq if por_arquivo else jogo.area(arq)
        ignorado = bool(jogo.IGNORAR) and arq.startswith(jogo.IGNORAR)
        for x in jogo.celulas(arq):
            c[pasta]['ignorado' if ignorado else ('traduzido' if x['pt'] is not None else 'pendente')] += 1
    for p in sorted(c):
        extra = f"  (ignorados {c[p]['ignorado']})" if c[p]['ignorado'] else ''
        print(f"{p:45} traduzidos {c[p]['traduzido']:7}  pendentes {c[p]['pendente']:7}{extra}")
    print('total: traduzidos', sum(v['traduzido'] for v in c.values()),
          '| pendentes', sum(v['pendente'] for v in c.values()))
    lotes = glob.glob(os.path.join(jogo.LOTES, 'L[0-9][0-9][0-9][0-9].json'))
    if lotes:
        print('lotes abertos:', ' '.join(sorted(os.path.basename(p)[:-5] for p in lotes)))


def estado(jogo):
    c = collections.defaultdict(lambda: [0, 0])
    partes = collections.defaultdict(lambda: collections.defaultdict(lambda: [0, 0]))
    for x in jogo.entradas():
        c[x['arq']][x['pt'] is None] += 1
        p = jogo.parte(x)
        if p is not None:
            partes[x['arq']][p][x['pt'] is None] += 1
    partes = {a: {p: tuple(v) for p, v in d.items()} for a, d in partes.items()} or None
    for ln in E.gerar(jogo.RAIZ, {a: tuple(v) for a, v in c.items()}, jogo.area, jogo.NOME, jogo.NOTA_ESTADO,
                      partes, jogo.NOME_PARTE):
        print(ln)
    print('-> ROADMAP.md (Progresso, progresso de cada etapa e Mapa por arquivo) e % dos README.md')
    glossario_guia(jogo)


def glossario_guia(jogo):
    """Confere o glossario.json (formato comum) e regrava a tabela da seção 2 do TRANSLATION_GUIDE.md."""
    with open(jogo.GLOSSARIO, encoding='utf-8') as f:
        g = json.load(f)
    for e in G.validar(g):
        print('glossário:', e)
    G.atualizar_guia(jogo.GUIA, g)
    print(f'-> seção 2 do TRANSLATION_GUIDE.md ({len(g)} termos)')


def _antes_de(jogo, commit, arq):
    """{id: (EN, PT)} de textos/<arq> no commit dado ({} se o arquivo não existia)."""
    rel = os.path.relpath(os.path.join(jogo.TEXTOS, arq), jogo.RAIZ).replace('\\', '/')
    try:
        r = subprocess.run(['git', '-C', jogo.RAIZ, 'show', f'{commit}:./{rel}'], capture_output=True,
                           encoding='utf-8', timeout=60)
    except (OSError, subprocess.SubprocessError):
        r = None
    if not r or r.returncode != 0:
        return {}
    return {jogo.id(x): (x['en'], x['pt']) for x in jogo.celulas(arq, json.loads(r.stdout))}


def novo(jogo, qtd, prefixo='', memoria=True, busca='', desde=''):
    conferir_branch(jogo, 'novo')
    if desde and _git(jogo.RAIZ, 'rev-parse', '--verify', desde + '^{commit}') is None:
        sys.exit(f'--desde: commit {desde} não encontrado')
    ab = abertos(jogo)
    rx = re.compile(busca, re.I) if busca else None
    mudados = None
    if desde:    # só os arquivos que mudaram desde o commit podem ter pendências novas
        saida = _git(jogo.RAIZ, 'diff', '--name-only', '--relative', desde, '--', 'textos') or ''
        mudados = {os.path.relpath(os.path.join(jogo.RAIZ, p), jogo.TEXTOS).replace('\\', '/')
                   for p in saida.splitlines()}
    itens = []
    for arq in jogo.arquivos(prefixo):
        if mudados is not None and arq not in mudados:
            continue
        antes, grupo = '', None
        velho = _antes_de(jogo, desde, arq) if desde else None
        for x in jogo.celulas(arq):
            if velho is not None and x['pt'] is None:
                v = velho.get(jogo.id(x))
                if v and v[0] == x['en'] and v[1] is None:   # já estava pendente antes da atualização
                    antes = x['en']
                    continue
            if jogo.grupo(x) != grupo:
                antes, grupo = '', jogo.grupo(x)
            chave = jogo.id(x)
            chaves = chave if isinstance(chave, tuple) else (chave,)
            if rx and not (any(rx.search(str(c)) for c in chaves) or rx.search(x['en'] or '')):
                antes = x['en']
                continue
            if x['pt'] is None and jogo.id(x) not in ab:
                itens.append(dict(x, antes=antes))
            antes = x['en']
            if len(itens) >= qtd:
                break
        if len(itens) >= qtd:
            break
    if not itens:
        print('nada pendente em textos/' + prefixo)
        return
    nome = proximo_nome(jogo)
    lote = {str(i): x for i, x in enumerate(itens, 1)}
    cont = collections.Counter()
    for x in lote.values():
        if so_pontuacao(x['en']):    # "...", "!?", "—": o PT é o próprio EN, sem passar pelo tradutor
            x['pt'] = x['en']
            x['memoria'] = 'pontuacao'
            cont['pontuacao'] += 1
    if memoria:
        m = jogo.memoria()
        for x in lote.values():
            if x['pt'] is not None:
                continue
            t, pt = m.sugerir(x['en'])
            if t:
                x['pt'] = pt
                x['memoria'] = t
                cont[t] += 1
    repetidos = marcar_repetidos(lote)
    with open(os.path.join(jogo.LOTES, nome + '.json'), 'w', encoding='utf-8') as f:
        json.dump({i: {k: v for k, v in x.items() if k != 'antes'} for i, x in lote.items()}, f,
                  ensure_ascii=False, indent=0)
    resto = {i: x for i, x in lote.items() if x['pt'] is None and 'igual' not in x}
    g = jogo.carregar_glossario()
    termos = {}
    for x in resto.values():
        for t in G.termos_em(x['en'], g):
            termos[t['termo'], t['traducao']] = t   # um termo pode ter uma entrada por sentido
    print(f'# lote {nome}: traduza para traducao/lotes/{nome}_pt.json = {{id: PT}} (regras em TRANSLATION_GUIDE.md)')
    if termos:
        print('#glossário: ' + '; '.join(G.formatar(termos.values())))
    ant = None
    for i, x in resto.items():
        if jogo.grupo(x) != ant:
            ant = jogo.grupo(x)
            print(f'## {ant}')
        ctx = f"  «antes: {x['antes'][:160]}»" if _curto(x) else ''
        vezes = f'  (×{repetidos[i] + 1})' if repetidos.get(i) else ''
        print(f"{i}|{jogo.rotulo(x)}|{x['en']}{ctx}{vezes}".replace('\n', '\\n'))
    print(f'#contagem: {len(resto)} para traduzir; {sum(repetidos.values())} repetido(s) no lote (recebem o PT '
          f'do primeiro); memória resolveu {sum(cont.values())} {dict(cont)}')


def so_pontuacao(en):
    """EN sem nenhuma letra ou número ("...", "!?", "……", "—"): não tem o que traduzir."""
    return bool(en and en.strip()) and not re.search(r'\w', en)


def marcar_repetidos(lote, revisao=False):
    """Marca com "igual": <id> cada item sem PT cujo EN (e quem fala) repete o de um item anterior do lote: só o
    primeiro é listado para o tradutor, e o importar copia o PT dele para os outros. Num lote de revisão
    (`revisao=True`) vale também para os itens com PT: a correção gravada para o primeiro vale para as repetições.
    Devolve {id do primeiro: cópias}."""
    primeiro = {}
    copias = collections.Counter()
    for i, x in lote.items():
        if x.get('pt') is not None and not revisao:
            continue
        chave = (x['en'], x.get('quem') or '')
        if chave in primeiro:
            x['igual'] = primeiro[chave]
            copias[primeiro[chave]] += 1
        else:
            primeiro[chave] = i
    return copias


def ver(jogo, alvo='', estado='', busca='', limite=200):
    """Lista arquivo|chave|...|EN|PT de um prefixo de textos/ (ou de uma chave exata), sem gravar nada."""
    rx = re.compile(busca, re.I) if busca else None
    n = 0
    for arq in jogo.arquivos(alvo) or jogo.arquivos():
        for x in jogo.celulas(arq):
            if not arq.startswith(alvo) and x['chave'] != alvo:
                continue
            if (estado == 'pendentes' and x['pt'] is not None) or (estado == 'traduzidos' and x['pt'] is None):
                continue
            if rx and not (rx.search(x['en'] or '') or rx.search(x['pt'] or '')):
                continue
            quem = f" ({x['quem']})" if x.get('quem') else ''
            ident = '|'.join(str(x[c]) for c in jogo.CAMPOS)
            pt = linha(x['pt']) if x['pt'] is not None else '(pendente)'
            print(f"{arq}|{ident}{quem}|{linha(x['en'])}|{pt}")
            n += 1
            if n >= limite:
                print(f'# parou em {limite} (use --limite N)')
                return
    print(f'# {n} texto(s)')


def ler_regras(caminho):
    """Regras de troca: lista JSON de [regex do EN, regex do PT, substituição]. Encerra se alguma não servir."""
    try:
        with open(caminho, encoding='utf-8') as f:
            brutas = json.load(f)
        regras = [(re.compile(en), re.compile(pt), por) for en, pt, por in brutas]
        for _, pt, por in regras:
            re.compile(pt.pattern + '|').sub(por, '')   # confere os grupos citados na substituição
    except (OSError, ValueError, TypeError, IndexError, re.error) as e:
        sys.exit(f'--regras: {caminho} não serve ({e}). Formato: [["regex do EN", "regex do PT", "substituição"], ...]')
    return regras


def agrupar_regras(regras):
    """[(regex do EN, índices das regras com ela)]: cada regex do EN é testada uma vez por texto, mesmo repetida."""
    indices = collections.defaultdict(list)
    for n, (rx_en, _, _) in enumerate(regras):
        indices[rx_en].append(n)
    return list(indices.items())


def aplicar_regras(regras, grupos, en, pt):
    """(PT com as trocas, índices das regras que mudaram algo). `grupos` vem de agrupar_regras."""
    usadas = []
    for n in sorted(n for rx_en, ns in grupos if rx_en.search(en or '') for n in ns):
        _, rx_pt, por = regras[n]
        novo_pt = rx_pt.sub(por, pt)
        if novo_pt != pt:
            pt = novo_pt
            usadas.append(n)
    return pt, usadas


def revisar(jogo, qtd, prefixo='', qa='', busca='', chaves='', sugerir=False, regras='', desde=''):
    """Lote de textos já traduzidos para correção (do último qa.json, de uma busca ou de chaves)."""
    lista = set(c.strip() for c in chaves.split(',') if c.strip())
    if not (qa or busca or lista or regras):
        sys.exit('diga o que revisar: --qa TIPO, --busca REGEX, --chaves k1,k2 ou --regras ARQUIVO')
    if sugerir and regras:
        sys.exit('use --sugerir ou --regras, não os dois')
    if desde and _git(jogo.RAIZ, 'rev-parse', '--verify', desde + '^{commit}') is None:
        sys.exit(f'--desde: commit {desde} não encontrado')
    trocas = ler_regras(regras) if regras else []
    grupos = agrupar_regras(trocas)
    conferir_branch(jogo, 'revisar')
    problemas = {}
    if qa:
        caminho = os.path.join(jogo.TRADUCAO, 'qa.json')
        if not os.path.exists(caminho):
            sys.exit('rode antes: python extrator/qa.py')
        with open(caminho, encoding='utf-8') as f:
            for tipo, lst in json.load(f).items():
                if tipo == qa or tipo.split(':')[0] == qa:
                    for x in lst:
                        problemas.setdefault(jogo.id(x), x['problema'])
        if not problemas:
            print(f'nada com o tipo "{qa}" no último qa.json')
            return
    rx = re.compile(busca, re.I) if busca else None
    ab = abertos(jogo)
    itens, pts, exemplos = [], {}, collections.defaultdict(list)
    velho, arq_velho = {}, None
    for x in jogo.entradas(prefixo):
        i = jogo.id(x)
        if x['pt'] is None or i in ab:
            continue
        if qa and i not in problemas:
            continue
        if rx and not (rx.search(x['en'] or '') or rx.search(x['pt'])):
            continue
        if lista and x['chave'] not in lista:
            continue
        if desde:
            if x['arq'] != arq_velho:
                velho, arq_velho = _antes_de(jogo, desde, x['arq']), x['arq']
            if velho.get(i, (None, None))[1] == x['pt']:
                continue
        if trocas:
            novo_pt, usadas = aplicar_regras(trocas, grupos, x['en'], x['pt'])
            if novo_pt == x['pt']:
                continue
            pts[str(len(itens) + 1)] = novo_pt
            for n in usadas:
                exemplos[n].append((x['pt'], novo_pt))
        itens.append(dict(x, revisao=problemas.get(i, 'revisao')))
        if len(itens) >= qtd:
            break
    if not itens:
        print('nada para revisar com esses filtros')
        return
    nome = proximo_nome(jogo)
    lote = {str(i): x for i, x in enumerate(itens, 1)}
    resolvidos = {}
    if trocas:
        with open(os.path.join(jogo.LOTES, nome + '_pt.json'), 'w', encoding='utf-8', newline='\n') as f:
            json.dump(pts, f, ensure_ascii=False, indent=1)
        with open(os.path.join(jogo.LOTES, nome + '.json'), 'w', encoding='utf-8') as f:
            json.dump(lote, f, ensure_ascii=False, indent=0)
        print(f'# lote de revisão {nome}: {len(pts)} texto(s) já corrigidos no {nome}_pt.json (confira, rode o '
              'qa.py --lote e importe)')
        for n, (rx_en, rx_pt, por) in enumerate(trocas):
            print(f'regra {n + 1}: {len(exemplos[n])} texto(s)  {rx_pt.pattern} → {por}')
            for a, b in exemplos[n][:2]:
                print(f'  - {linha(a)[:160]}\n  + {linha(b)[:160]}')
        return
    if sugerir:
        vocab = I.vocabulario(x['pt'] for x in jogo.entradas())
        resolvidos = I.preencher_sugestoes(lote, vocab, os.path.join(jogo.LOTES, nome + '_pt.json'))
    repetidos = {} if sugerir else marcar_repetidos(lote, revisao=True)
    with open(os.path.join(jogo.LOTES, nome + '.json'), 'w', encoding='utf-8') as f:
        json.dump(lote, f, ensure_ascii=False, indent=0)
    print(f'# lote de revisão {nome}: grave em traducao/lotes/{nome}_pt.json = {{id: PT corrigido}} só os ids que '
          'mudam (regras em TRANSLATION_GUIDE.md)')
    if sugerir:
        print(f'# --sugerir: {len(resolvidos)} acento(s) resolvidos já estão no {nome}_pt.json (confira com qa.py '
              '--lote); abaixo, só os que faltam, com a sugestão parcial')
    ant = None
    for i, x in lote.items():
        if i in resolvidos or 'igual' in x:
            continue
        if jogo.grupo(x) != ant:
            ant = jogo.grupo(x)
            print(f'## {ant}')
        motivo = f"  [{x['revisao']}]" if x['revisao'] != 'revisao' else ''
        vezes = f'  (×{repetidos[i] + 1})' if repetidos.get(i) else ''
        sug = f"\n  SUGESTÃO: {linha(x['sugestao'])}" if 'sugestao' in x else ''
        print(f"{i}|{jogo.rotulo(x)}|{linha(x['en'])}{motivo}{vezes}\n  PT: {linha(x['pt'])}{sug}")
    n_rep = sum(repetidos.values())
    print(f'#contagem: {len(lote) - len(resolvidos) - n_rep} para revisar' +
          (f'; {n_rep} repetido(s) no lote (a correção do primeiro vale para eles)' if n_rep else ''))


def itens_com_pt(jogo, nome):
    """Itens do lote com o PT (memória ou do tradutor). Um item marcado "igual" (repetido no lote) recebe o PT do
    primeiro, a menos que o tradutor tenha gravado um PT para o próprio id. Recusa o lote se um EN só de
    pontuação ("...") recebeu um PT com palavras: é sinal de ids trocados no _pt.json (a fala de outro item)."""
    with open(os.path.join(jogo.LOTES, nome + '.json'), encoding='utf-8') as f:
        lote = json.load(f)
    p = os.path.join(jogo.LOTES, nome + '_pt.json')
    pts = I.ler_pt(p, lote) if os.path.exists(p) else {}
    r = []
    trocados = []
    for i, x in lote.items():
        pt = pts.get(i)
        if pt is None and x.get('igual') in lote:   # repetido: o PT gravado para o primeiro
            pt = pts.get(x['igual'])
        if pt is None:   # o PT do próprio item (memória ou, na revisão, o atual)
            pt = x.get('pt')
        if pt is not None and so_pontuacao(x['en']) and re.search(r'\w', pt):
            trocados.append(i)
        if pt is not None:
            r.append(dict(x, pt=pt, id=i))
    if trocados:
        raise SystemExit(f'{nome}: {len(trocados)} texto(s) só de pontuação receberam um PT com palavras (ids '
                         f'{", ".join(trocados[:20])}). Provavelmente os ids do {nome}_pt.json estão trocados: confira '
                         'esses itens e os vizinhos, deixe o PT deles igual ao EN (ou apague o id) e rode de novo.')
    return r


def gravar_mudancas(jogo, itens, conferir_en=True):
    """Grava o PT de cada item (dict com arq, CAMPOS, en e pt) onde o EN ainda confere. Devolve as contagens."""
    cont = collections.Counter()
    por_arq = collections.defaultdict(list)
    for x in itens:
        por_arq[x['arq']].append(x)
    for arq, lst in por_arq.items():
        dados = jogo.ler(arq)
        for x in lst:
            v = jogo.valor(dados, x)
            if v is None or (conferir_en and v[0] != x['en']):
                cont['EN mudou ou texto não existe'] += 1
                continue
            if v[1] != x['pt']:
                v[1] = x['pt']
                cont['gravados'] += 1
            else:
                cont['iguais'] += 1
        jogo.gravar(arq, dados)
    return cont


def importar(jogo, nome):
    conferir_branch(jogo, 'importar')
    itens = itens_com_pt(jogo, nome)
    I.recusar_corrompidos(nome, itens)
    cont = gravar_mudancas(jogo, itens)
    with open(os.path.join(jogo.LOTES, nome + '.json'), encoding='utf-8') as f:
        sem_pt = len(json.load(f)) - len(itens)
    if sem_pt:
        cont['sem PT'] = sem_pt
    print(nome, dict(cont))
    for suf in ('.json', '_pt.json'):
        p = os.path.join(jogo.LOTES, nome + suf)
        if os.path.exists(p):
            os.remove(p)


def fora_do_formato(jogo):
    """Arquivos de textos/ fora do formato de `jogo.gravar` (UTF-8, uma linha por texto, LF)."""
    ruins = []
    for arq in jogo.todos_arquivos():
        with open(os.path.join(jogo.TEXTOS, arq), 'rb') as f:
            bruto = f.read()
        try:
            certo = jogo.formatar(json.loads(bruto.decode('utf-8'))).encode('utf-8')
        except ValueError:   # inclui UnicodeDecodeError
            ruins.append(arq + ' (UTF-8 ou JSON inválido)')
            continue
        if bruto != certo:
            ruins.append(arq)
    return ruins


def formatar(jogo):
    n = 0
    for arq in fora_do_formato(jogo):
        if arq.endswith(')'):
            print('não dá para regravar (conserte à mão):', arq)
            continue
        with open(os.path.join(jogo.TEXTOS, arq), 'rb') as f:
            dados = json.loads(f.read().decode('utf-8-sig'))
        jogo.gravar(arq, dados)   # com o arquivo já fechado: no Windows, não dá para substituir um arquivo aberto
        n += 1
        print('regravado:', arq)
    print(f'{n} arquivo(s) regravado(s)')


# ------------------------------------------------------------------ linha de comando

def _opcoes(argv):
    args, opc = [], {}
    it = iter(argv)
    for a in it:
        if a in ('--pendentes', '--traduzidos'):
            opc['estado'] = a[2:]
        elif a in ('--sugerir', '--sem-memoria', '--arquivos'):
            opc[a[2:]] = True
        elif a.startswith('--'):
            opc[a[2:]] = next(it, '')
        else:
            args.append(a)
    return args, opc


def main(jogo, extras=None, doc=None):
    """Roda o comando de sys.argv. `extras` = {comando: função(argumentos)} próprios do jogo."""
    for s in (sys.stdout, sys.stderr):
        s.reconfigure(encoding='utf-8')
    cmd = sys.argv[1] if len(sys.argv) > 1 else 'resumo'
    args, opc = _opcoes(sys.argv[2:])
    if extras and cmd in extras:
        extras[cmd](sys.argv[2:])
    elif cmd == 'resumo':
        resumo(jogo, 'arquivos' in opc)
    elif cmd == 'estado':
        estado(jogo)
    elif cmd == 'glossario':
        glossario_guia(jogo)
    elif cmd == 'novo' and args:
        novo(jogo, int(args[0]), args[1] if len(args) > 1 else '', 'sem-memoria' not in opc, opc.get('busca', ''),
             opc.get('desde', ''))
    elif cmd == 'importar' and args:
        importar(jogo, args[0])
    elif cmd == 'ver':
        ver(jogo, args[0] if args else '', opc.get('estado', ''), opc.get('busca', ''), int(opc.get('limite', 200)))
    elif cmd == 'revisar' and args:
        revisar(jogo, int(args[0]), args[1] if len(args) > 1 else '', opc.get('qa', ''), opc.get('busca', ''),
                opc.get('chaves', ''), 'sugerir' in opc, opc.get('regras', ''), opc.get('desde', ''))
    elif cmd == 'formatar':
        formatar(jogo)
    else:
        print(doc or __doc__)
