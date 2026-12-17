"""Memória de tradução do PGR: o motor é o comum (../common/memoria.py: exato, manter, modelo); aqui ficam as
regras do jogo: o que conta como variável e o que não se traduz.

  manter  – só símbolos/números, onomatopeia, rótulo interno em chinês, ou só nome(s) próprio(s) (quem fala
            nas cenas e termos do glossário mantidos em inglês);
  modelo  – variáveis: tags, {0}, %s, 【kuroname】 e números.
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from common import glossario as G  # noqa: E402
from common.memoria import Memoria as _Memoria  # noqa: E402

import textos as T  # noqa: E402

# variáveis: tags, placeholders, 【...】, números (com . , : %)
RE_VAR = re.compile(r'<[^<>]+>|\{\d+\}|%[sd]|【[^】]*】|\d+(?:[.,:]\d+)*%?')
ONOMATOPEIAS = {'ah', 'ahh', 'oh', 'ohh', 'hmm', 'hm', 'mm', 'mmm', 'hmph', 'huh', 'uh', 'um', 'umm', 'ugh',
                'eh', 'heh', 'hehe', 'haha', 'hahaha', 'ha', 'tsk', 'tch', 'ow', 'argh', 'aah', 'ahem',
                'phew', 'whoa', 'wah', 'eek', 'gah', 'grr', 'zzz', 'shh', 'psst', 'ooh', 'aha', 'nn', 'ngh'}
RE_SO_SIMBOLOS = re.compile(r'^[\W\d_]*$')
# Rótulos internos em chinês que vazaram para o EN (títulos de vídeo, partes de chefes): ficam como estão.
RE_CJK = re.compile(r"[\u3400-\u9fff]")


def manter_original(en, nomes=()):
    """Texto que não se traduz: só símbolos/números, onomatopeia, ou só nome(s) próprio(s)."""
    s = RE_VAR.sub(' ', en).strip()
    if RE_SO_SIMBOLOS.match(s) or RE_CJK.search(s):
        return True
    palavras = re.findall(r"[A-Za-z][A-Za-z'.-]*", s)
    if palavras and all(p.lower().strip(".'-") in ONOMATOPEIAS for p in palavras):
        return True
    limpo = re.sub(r'[\s.!?…,~—-]+', ' ', s).strip()
    return bool(limpo) and limpo in nomes


def nomes_proprios():
    """Nomes de quem fala nas cenas + termos do glossário mantidos em inglês."""
    n = {l[3] for ls in T.cenas().values() for l in ls if l[3]}
    n |= {g['termo'] for g in G.carregar(os.path.join(T.RAIZ, 'glossario.json')) if g['termo'] == g['traducao']}
    return {x for x in n if x and not re.search(r'\b(Child|Man|Woman|Soldier|Voice|Guard|Girl|Boy)\b', x)}


def Memoria(pares):
    nomes = nomes_proprios()
    return _Memoria(pares, manter=lambda en: manter_original(en, nomes), variaveis=RE_VAR)
