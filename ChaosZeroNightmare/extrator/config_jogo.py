"""Pasta do jogo nesta máquina: argumento ou variável CZN_JOGO (veja common/ambiente.py e .env.example)."""
import importlib.util
import os

_RAIZ_REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
_spec = importlib.util.spec_from_file_location('common_ambiente', os.path.join(_RAIZ_REPO, 'common', 'ambiente.py'))
_ambiente = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(_ambiente)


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
    spec = importlib.util.spec_from_file_location('common_traducao', os.path.join(_RAIZ_REPO, 'common', 'traducao.py'))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m
