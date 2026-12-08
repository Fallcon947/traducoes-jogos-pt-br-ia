"""Pasta do jogo nesta máquina: argumento ou variável CZN_JOGO (veja common/ambiente.py e .env.example)."""
import os
import sys

_RAIZ_REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
if _RAIZ_REPO not in sys.path:
    sys.path.append(_RAIZ_REPO)
from common import ambiente as _ambiente  # noqa: E402


def jogo(argumento=None):
    """Pasta de instalação do Chaos Zero Nightmare (a que contém `bin/`)."""
    return _ambiente.pasta('CZN_JOGO', argumento)


def valor(variavel):
    """Variável obrigatória (ex.: CZN_CHAVE_XOR), do ambiente ou do .env da raiz."""
    return _ambiente.valor(variavel)


def gameres(argumento=None):
    """Pasta `gameres` do jogo, com barra no fim."""
    return os.path.join(jogo(argumento), 'bin', 'appdata', 'cznlive', 'gameres').replace('\\', '/') + '/'


def traducao():
    """common/traducao.py (traducao.json: versão da tradução e última versão do jogo traduzida)."""
    from common import traducao as m
    return m
