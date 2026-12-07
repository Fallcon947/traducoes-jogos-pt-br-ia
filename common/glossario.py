"""Glossário comum aos jogos: lista de termos {termo, traducao, genero, notas, variantes, ...} num JSON.

Cada jogo tem o seu glossario.json na pasta do jogo. Este módulo só lê, procura e formata; quem gera o JSON
é o jogo (o PGR o gera da tabela do TRANSLATION_GUIDE.md; o CZN o edita direto).

    g = carregar(caminho)            # lista de termos, com 'padrao' (regex) compilado
    compilar(g)                      # compila 'padrao' numa lista já carregada
    termos_em(texto_en, g)           # termos presentes no texto (para mostrar num lote)
    formatar(termos)                 # linhas "EN = PT (masc.) [notas]"

Campos opcionais usados pelo CZN: 'status' ("proposta" até o usuário aprovar), 'categoria', 'traduzir'
(False = manter o termo em inglês) e 'maiusculas' (True = só casa com a grafia exata, para nomes que
também são palavras comuns, como "Order" ou "Void").
"""
import json
import re


def compilar(g):
    for x in g:
        base = re.escape(x['termo']).replace(r'\ ', r'[\s-]')
        if x['termo'].endswith('y'):   # Memory/Memories
            base = base[:-1] + '(?:y|ies)'
        flags = 0 if x.get('maiusculas') else re.I
        x['padrao'] = re.compile(r'(?<![A-Za-z])' + base + r"(?:s|es|'s)?(?![A-Za-z])", flags)
    return g


def carregar(caminho):
    with open(caminho, encoding='utf-8') as f:
        return compilar(json.load(f))


def termos_em(texto, g):
    """Termos presentes no texto. Um termo que só aparece dentro de outro mais longo (Faint em "Faint Memory")
    não conta: vale o mais longo."""
    texto = texto or ''
    achados = [(x, [m.span() for m in x['padrao'].finditer(texto)]) for x in g]
    achados = [(x, s) for x, s in achados if s]
    longos = [(len(x['termo']), a, b) for x, s in achados for a, b in s]
    return [x for x, spans in achados
            if any(not any(n > len(x['termo']) and a2 <= a and b <= b2 for n, a2, b2 in longos) for a, b in spans)]


def formatar(termos):
    out = []
    for x in termos:
        s = f"{x['termo']} = {x['traducao']}"
        if x.get('genero'):
            s += f" ({'masc.' if x['genero'] == 'm' else 'fem.'})"
        if x.get('notas'):
            s += f" [{x['notas']}]"
        if x.get('status') == 'proposta':
            s += ' {proposta}'
        out.append(s)
    return out
