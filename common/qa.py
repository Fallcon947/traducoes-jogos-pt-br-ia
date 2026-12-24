"""QA automático (EN -> PT), comum a todos os jogos. Só o que for sinalizado volta para revisão.

Cada jogo escreve a sua função `verificar(en, pt, x)` (x = o texto inteiro: arq, chave, quem...) com as
checagens próprias (marcações, regras de gênero, espaço) e usa as daqui, que valem para todos:

  glossario(en, pt, g, ...)   termo do glossário no EN sem a tradução padronizada no PT
  variantes(pt, g)            forma errada já vista (campo "variantes" do glossário) no PT
  neutro(pt)                  "(a)", "o(a)", "/a": o protagonista não leva marca de gênero
  tamanho(en, pt)             PT muito maior ou menor que o EN (possível corte ou alucinação)
  repeticao(en, pt)           trecho repetido em loop
  ingles(en, pt)              PT igual ao EN, com frase em inglês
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
import json
import os
import re
import sys

from common import glossario as G
from common import integridade as I
from common import lotes as L

RE_NEUTRO = re.compile(r'\b\w+ ?\((?:a|as|o|os)\)|\b\w+[oa]/[ao]s?\b')
RE_LOOP = re.compile(r'(.{6,}?)(?:\W*\1){3,}', re.S)
RE_FRASE_EN = re.compile(r'[A-Za-z]{3,}\s+[A-Za-z]{3,}')


def raiz_traducao(traducao):
    """Começo da primeira palavra da tradução (aceita flexões: "Construto" casa "Construtos")."""
    palavra = traducao.split()[0]
    return palavra.lower()[:max(4, len(palavra) - 2)]


def glossario(en, pt, g, pular=None, exigir_mantidos=True):
    """Termos do glossário no EN sem a tradução no PT: ['glossario:<termo>', ...].

    pular(termo, en) -> True ignora o termo naquele texto. Termos que ficam em inglês (traduzir: false ou
    tradução igual ao termo) exigem o termo no PT se `exigir_mantidos`; senão, são ignorados. Um termo com mais de
    uma entrada (uma por sentido) passa se o PT tiver a tradução de qualquer uma."""
    ptl = pt.lower()
    r, certos = [], set()
    for t in G.termos_em(en, g):
        if pular and pular(t, en):
            continue
        if t.get('traduzir') is False or t['traducao'] == t['termo']:
            ok = not exigir_mantidos or t['termo'].lower() in ptl
        else:
            ok = raiz_traducao(t['traducao']) in ptl
        if ok:
            certos.add(t['termo'])
        elif t['termo'] not in r:
            r.append(t['termo'])
    return [f'glossario:{t}' for t in r if t not in certos]


def variantes(pt, g, minimo=4, pular=()):
    """Formas erradas do glossário no PT, sem a forma certa: [(termo, variante), ...]."""
    r = []
    certas = G.traducoes(g)
    for t in g:
        if t['termo'] in pular:
            continue
        for v in t.get('variantes', ()):
            if len(v) >= minimo and v not in certas[t['termo']] and not any(c in pt for c in certas[t['termo']]) \
                    and re.search(r'(?<!\w)' + re.escape(v) + r'(?!\w)', pt):
                r.append((t, v))
                break
    return r


def neutro(pt):
    return bool(RE_NEUTRO.search(pt))


def tamanho(en, pt, minimo=25):
    return len(en) >= minimo and not (0.45 <= len(pt) / max(1, len(en)) <= 2.2)


def repeticao(en, pt):
    return bool(RE_LOOP.search(pt)) and not RE_LOOP.search(en)


def ingles(en, pt):
    return pt == en and bool(RE_FRASE_EN.search(en))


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
