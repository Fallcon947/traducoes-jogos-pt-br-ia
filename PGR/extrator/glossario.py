"""Glossário do PGR: lê o glossario.json da pasta do jogo (formato comum, ../common/glossario.py).

O glossario.json é a fonte: edite-o à mão. A seção 2 do TRANSLATION_GUIDE.md é gerada dele por
`python extrator/lotes.py glossario` (que roda também no `estado`).

Como módulo:
    g = carregar()                    # lista de termos, com 'padrao' (regex) compilado
    termos_em(texto_en, g)            # só os termos presentes no texto (para injetar num lote)
    formatar(termos)                  # linhas compactas "EN = PT (gênero) [notas]"
"""
import importlib.util
import json
import os

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ARQ = os.path.join(RAIZ, 'glossario.json')
GUIA = os.path.join(RAIZ, 'TRANSLATION_GUIDE.md')


def _carregar_comum():
    """common/glossario.py (mesmo nome deste módulo: carregado pelo caminho)."""
    spec = importlib.util.spec_from_file_location('common_glossario', os.path.join(os.path.dirname(RAIZ), 'common', 'glossario.py'))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


comum = _carregar_comum()


def carregar():
    with open(ARQ, encoding='utf-8') as f:
        return comum.compilar(json.load(f))


termos_em = comum.termos_em
formatar = comum.formatar
