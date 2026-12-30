"""QA automático (EN -> PT), comum a todos os jogos. Só o que for sinalizado volta para revisão.

Cada jogo escreve a sua função `verificar(en, pt, x)` (x = o texto inteiro: arq, chave, quem...) com as
checagens próprias (marcações, regras de gênero, espaço) e usa as daqui, que valem para todos:

  glossario(en, pt, g, ...)   termo do glossário no EN sem a tradução padronizada no PT (todas as palavras dela)
  variantes(pt, g, en=...)    forma errada já vista (campo "variantes" do glossário) no PT
  concordancia(pt, g)         artigo que não combina com o gênero do termo ("o Contaminação de Chaos")
  neutro(pt, en)              "(a)", "o(a)", "/a": o protagonista não leva marca de gênero
  tamanho(en, pt)             PT muito maior ou menor que o EN (possível corte ou alucinação)
  repeticao(en, pt)           trecho repetido em loop
  ingles(en, pt, g)           PT igual ao EN, com frase em inglês (menos nomes que o glossário mantém)
  + common/integridade.verificar: acento corrompido, mojibake, controle, inglês misturado, marcas duplicadas

`main(jogo, verificar, depois)` roda a linha de comando:
  python extrator/qa.py                 # todos os textos traduzidos de textos/
  python extrator/qa.py historia/       # só os arquivos de textos/ que começam com o prefixo
  python extrator/qa.py --lote L0001    # só um lote (traducao/lotes/L0001_pt.json)
Grava traducao/qa.json ({tipo: [{arq, chave, ..., en, pt, problema}]}) e imprime só as contagens.
Na verificação completa, também avisa de arquivos de textos/ fora do formato e de arquivos soltos (fora do git).
Para corrigir o que foi sinalizado: python extrator/lotes.py revisar <qtd> --qa <tipo>.
"""
import collections
import functools
import json
import os
import re
import sys
import unicodedata

from common import glossario as G
from common import integridade as I
from common import lotes as L

RE_NEUTRO = re.compile(r'\b\w+ ?\((?:a|as|o|os)\)|\b\w+[oa]/[ao]s?\b')
RE_MARCA = re.compile(r'<[^<>]*>')
RE_LOOP = re.compile(r'(.{6,}?)(?:\W*\1){3,}', re.S)
RE_LOOP_EN = re.compile(r'(.{2,}?)(?:\W*\1){3,}', re.S)   # "WHY WHY WHY WHY": a repetição já vem do EN
RE_FRASE_EN = re.compile(r'[A-Za-z]{3,}\s+[A-Za-z]{3,}')


LIGACOES = frozenset('de da do das dos e a o as os em no na nos nas ao aos à às para por com até sem um uma'.split())


@functools.lru_cache(maxsize=None)
def raizes(traducao):
    """Padrão com o começo de cada palavra da tradução, menos as de ligação: aceita flexões ("Construto" casa
    "Construtos") e confere o termo inteiro ("Projeto Winter" não casa "Projeto Inverno"). Use em `sem_acento(pt)`."""
    palavras = [p for p in re.findall(r'\w+', traducao.lower()) if p not in LIGACOES] or [traducao.lower()]
    return tuple(re.compile(_raiz(p)) for p in palavras)


_FIM_VERBO = r'[aeio](?:m|s|u|r(?:em|am|ao)?|d[oa]s?|ndo|mos)?(?![a-z])|en(?:h[ao]|cao|coes)'


def _raiz(p):
    """Regex do começo da palavra, sem acento, comum às flexões: Fiel/fiéis, Reter/retém/retida, Congelamento/congelem."""
    p = sem_acento(p)
    if len(p) > 10 and p.endswith('mento'):
        return re.escape(p[:-6])
    if len(p) >= 5 and p[-2:] in ('ar', 'er', 'ir'):
        # raiz curta: exige uma terminação de verbo ("Reter" casa "retém", não "retorno")
        return re.escape(p[:-2]) if len(p) > 6 else rf'(?<![a-z])(?:re|des)?{re.escape(p[:-2])}(?:{_FIM_VERBO})'
    if len(p) >= 4 and p.endswith('il'):
        return re.escape(p[:-2]) + '(?:il|is|eis)'
    if len(p) >= 4 and p.endswith('l'):
        return re.escape(p[:-1]) + '(?:l|is)'
    return re.escape(p[:max(4, len(p) - 2)])


def sem_acento(s):
    """Texto em minúsculas e sem acentos."""
    if s.isascii():
        return s.lower()
    return ''.join(c for c in unicodedata.normalize('NFD', s.lower()) if not unicodedata.combining(c))


def glossario(en, pt, g, pular=None, exigir_mantidos=True):
    """Termos do glossário no EN sem a tradução no PT: ['glossario:<termo>', ...].

    pular(termo, en) -> True ignora o termo naquele texto. Termos que ficam em inglês (traduzir: false ou
    tradução igual ao termo) exigem o termo no PT se `exigir_mantidos`; senão, são ignorados. Um termo com mais de
    uma entrada (uma por sentido) passa se o PT tiver a tradução de qualquer uma.
    Se o PT só tem parte da tradução, sai 'glossario?:<termo>', suspeita mais fraca: pode ser abreviação ("o vírus",
    por "o Vírus Punishing"). Com palavra do termo ainda em inglês ("Projeto Winter"), é 'glossario'."""
    ptl, liso = pt.lower(), None
    faltam, certos = {}, set()
    for t in G.termos_em(en, g):
        if pular and pular(t, en):
            continue
        tipo = 'glossario'
        if t.get('traduzir') is False or t['traducao'] == t['termo']:
            ok = not exigir_mantidos or t['termo'].lower() in ptl
        else:
            liso = sem_acento(pt) if liso is None else liso
            achadas = [bool(r.search(liso)) for r in raizes(t['traducao'])]
            ok = all(achadas)
            if any(achadas) and not sobra_ingles(t['termo'], t['traducao'], ptl):
                tipo = 'glossario?'
        if ok:
            certos.add(t['termo'])
        else:
            faltam.setdefault(t['termo'], tipo)
    return [f'{tipo}:{t}' for t, tipo in faltam.items() if t not in certos]


def sobra_ingles(termo, traducao, ptl):
    """Alguma palavra do termo, que a tradução não mantém, ficou em inglês no PT (em minúsculas)."""
    fica = set(re.findall(r'\w+', traducao.lower()))
    return any(len(p) > 3 and p not in fica and re.search(rf'(?<!\w){p}(?!\w)', ptl)
               for p in re.findall(r'\w+', termo.lower()))


_CACHE = {}


def _indice(g, nome, montar):
    """Índice de um glossário já carregado, montado uma vez só."""
    chave = (id(g), len(g), nome)
    if chave not in _CACHE:
        _CACHE[chave] = (g, montar())   # guarda `g` para o id() não ser reaproveitado
    return _CACHE[chave][1]


def variantes(pt, g, minimo=4, pular=(), en=None):
    """Formas erradas do glossário no PT: [(termo, variante), ...].

    Uma forma certa em outro ponto do texto não esconde a errada: "Projeto Inverno... Projeto Winter" é sinalizado.
    Com `en`, só conta a variante cujo termo está no EN ("pingar" por "dripping" não é erro de "Ping")."""
    def montar():
        certas = G.traducoes(g)
        return [(t, v, re.compile(r'(?<!\w)' + re.escape(v) + r'(?!\w)'),
                 certas[t['termo']])
                for t in g for v in t.get('variantes', ()) if v not in certas[t['termo']]]
    r, vistos = [], set()
    for t, v, padrao, certas in _indice(g, 'variantes', montar):
        if v not in pt or len(v) < minimo or t['termo'] in pular or id(t) in vistos:
            continue
        if len(certas) > 1 and any(c in pt for c in certas):
            continue   # termo com vários sentidos: a forma errada de um pode ser palavra comum ao lado de outro
        resto = pt
        for c in certas:   # a forma certa pode conter a errada ("Projeto" em "Projeto Inverno")
            if v in c:
                resto = resto.replace(c, ' ')
        if padrao.search(resto) and (en is None or t['padrao'].search(en)):
            r.append((t, v))
            vistos.add(id(t))
    return r


_ART_M = 'o os do dos no nos ao aos pelo pelos um esse este aquele nosso meu seu'
_ART_F = 'da das na nas à às pela pelas uma essa esta aquela nossa minha sua'   # "a" fica de fora: também é preposição


def concordancia(pt, g, pular=()):
    """Artigo ou pronome do gênero errado logo antes de um termo do glossário: ['do Contaminação de Chaos', ...].

    `pular`: termos que valem para pessoas dos dois gêneros ("uma Constructo", "a Chefe de Família")."""
    def montar():
        generos = {}
        for t in g:
            # nome em inglês que só vale num contexto ("Cradle": personagem ou grupo) não tem um gênero só
            if t['termo'] not in pular and not (t.get('contexto') and t['traducao'] == t['termo']):
                generos.setdefault(t['traducao'], set()).add(t.get('genero'))
        r = {}
        for genero, artigos in (('f', _ART_M), ('m', _ART_F)):
            termos = sorted((t for t, s in generos.items() if s == {genero}), key=len, reverse=True)
            if termos:
                r[genero] = re.compile(r'(?<![\w-])(?<!em )((?i:' + '|'.join(artigos.split()) + r'))\s+["“\'‘$\[]?('
                                       + '|'.join(map(re.escape, termos)) + r')(?![\w-]|[\'’]s\b)')   # "da Hugo\'s Solutions": o nome é parte de outro
        return r
    limpo = RE_MARCA.sub('', pt)
    return [f'{m.group(1)} {m.group(2)}' for p in _indice(g, ('concordancia', *sorted(pular)), montar).values() for m in p.finditer(limpo)]


def neutro(pt, en=''):
    """Marca de gênero no PT; não conta se o EN já tem a mesma ("Open the box (o)")."""
    return any(not m.group().endswith(')') or m.group()[m.group().index('('):] not in en for m in RE_NEUTRO.finditer(pt))


def tamanho(en, pt, minimo=25):
    return len(en) >= minimo and not (0.45 <= len(pt) / max(1, len(en)) <= 2.2)


def repeticao(en, pt):
    # a regex é lenta em textos longos: só vale testá-la onde começa um trecho de 6 letras que aparece 4 vezes ou mais
    trechos = [pt[i:i + 6] for i in range(len(pt) - 5)]
    if len(trechos) - len(set(trechos)) < 3:
        return False
    vezes = collections.Counter(trechos)
    return any(vezes[t] > 3 and RE_LOOP.match(pt, i) for i, t in enumerate(trechos)) and not RE_LOOP_EN.search(en)


def ingles(en, pt, g=()):
    """PT igual ao EN, com frase em inglês. Com o glossário, não conta o que é só nome mantido ("Sir Judas...")."""
    if pt != en or not RE_FRASE_EN.search(en):
        return False
    inteiro = en
    for t in sorted(G.termos_em(en, g), key=lambda t: len(t['termo']), reverse=True):
        if t.get('traduzir') is False or t['traducao'] == t['termo']:
            en = t['padrao'].sub(' . ', en)
    if en != inteiro and re.search(r'(?<![\w\'’])[a-z]{3,}', en):   # nome mantido no meio de uma frase
        return True
    # "*bang bang*", "Heh heh...": a mesma palavra repetida é som, não frase
    return any(len(set(m.group().lower().split())) > 1 for m in RE_FRASE_EN.finditer(en))


def rodar(jogo, itens, verificar, saida):
    res = collections.defaultdict(list)
    cont = collections.Counter()
    for x in itens:
        for prob in verificar(x['en'], x['pt'], x) + I.verificar(x['en'], x['pt']):
            tipo = prob.split(':')[0]
            cont[tipo] += 1
            res[tipo].append(dict(x, problema=prob))
    os.makedirs(os.path.dirname(saida), exist_ok=True)
    with open(saida, 'w', encoding='utf-8') as f:
        json.dump(res, f, ensure_ascii=False, indent=1)
    print('verificados:', len(itens), '| sinalizados por tipo:', dict(cont), '->',
          os.path.relpath(saida, jogo.RAIZ).replace('\\', '/'))
    return res


def main(jogo, verificar, depois=None):
    """Linha de comando do qa.py. `depois()` roda no fim da verificação completa (relatórios do jogo)."""
    for s in (sys.stdout, sys.stderr):
        s.reconfigure(encoding='utf-8')
    a = sys.argv[1] if len(sys.argv) > 1 else ''
    if a == '--lote':
        itens = L.itens_com_pt(jogo, sys.argv[2])
    else:
        itens = [x for x in jogo.entradas(a) if x['pt'] is not None]
    rodar(jogo, itens, verificar, os.path.join(jogo.TRADUCAO, 'qa.json'))
    if a != '--lote':
        ruins = L.fora_do_formato(jogo)
        if ruins:
            print(f'AVISO: {len(ruins)} arquivo(s) de textos/ fora do formato do projeto ({", ".join(ruins[:5])}). '
                  'Rode "python extrator/lotes.py formatar"; só grave em textos/ pelo lotes.py.')
        I.avisar_soltos(jogo.RAIZ)
        if depois:
            depois()
