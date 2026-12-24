"""Quebras de linha nas telas que cortam palavras no meio (usado por montar.py; não muda textos/).

Algumas telas do jogo quebram a linha na letra que não cabe (CHARACTER_WRAP), sem respeitar a palavra. Para os
grupos de telas.json com "quebra": "letra", o montador troca por <br> o espaço antes da palavra que não caberia,
medindo o texto com a fonte do próprio jogo (font/font_main.ttf).

telas.json: lista de {grupo (prefixo da chave), tela e caixa (wnd/<tela>.csb), largura da caixa, fonte (tamanho),
quebra: letra|palavra, confirmado}. Para achar os valores, veja "Telas e quebra de linha" no AGENTS.md.
"""
import json
import os
import re
import struct

ARQUIVO = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'telas.json')
FONTE = 'font/font_main.ttf'
MARGEM = 0.98           # folga para o arredondamento do jogo
_BR = re.compile(r'(<br>)')
_TAG = re.compile(r'<[^>]*>')


def telas(caminho=ARQUIVO):
    with open(caminho, encoding='utf-8') as f:
        return json.load(f)


class Fonte:
    """Largura das letras de um TTF, em relação ao tamanho da fonte (tabelas cmap formato 4 e hmtx)."""

    def __init__(self, dados):
        def u(fmt, o):
            return struct.unpack_from('>' + fmt, dados, o)
        tab = {dados[12 + 16 * i:16 + 16 * i]: u('I', 20 + 16 * i)[0] for i in range(u('H', 4)[0])}
        upm = u('H', tab[b'head'] + 18)[0]
        n = u('H', tab[b'hhea'] + 34)[0]
        self.larguras = {}
        cmap = tab[b'cmap']
        for i in range(u('H', cmap + 2)[0]):
            s = cmap + u('HHI', cmap + 4 + 8 * i)[2]
            if u('H', s)[0] != 4:
                continue
            sc = u('H', s + 6)[0] // 2
            fins, inis = u(f'{sc}H', s + 14), u(f'{sc}H', s + 16 + 2 * sc)
            deltas, ro = u(f'{sc}H', s + 16 + 4 * sc), s + 16 + 6 * sc
            desvios = u(f'{sc}H', ro)
            for k in range(sc):
                for c in range(inis[k], min(fins[k], 0xFFFE) + 1):
                    g = c
                    if desvios[k]:
                        g = u('H', ro + 2 * k + desvios[k] + 2 * (c - inis[k]))[0]
                        if not g:
                            continue
                    g = (g + deltas[k]) & 0xFFFF
                    if g:
                        self.larguras[c] = u('H', tab[b'hmtx'] + 4 * min(g, n - 1))[0] / upm

    def medir(self, texto):
        """Largura do texto sem as marcas <...>; letra fora da fonte conta como 1 (a mais larga)."""
        return sum(self.larguras.get(ord(c), 1.0) for c in _TAG.sub('', texto))


def quebrar(texto, medir, limite):
    """Troca por <br> o espaço antes de cada palavra que passaria do limite. O resto do texto não muda."""
    partes = _BR.split(texto)
    for i in range(0, len(partes), 2):
        linhas, atual = [], None
        for palavra in re.split(r' (?![^<>]*>)', partes[i]):     # espaço dentro de <...> não separa
            junto = palavra if atual is None else atual + ' ' + palavra
            if atual is not None and medir(junto) > limite and medir(atual):
                linhas.append(atual)
                atual = palavra
            else:
                atual = junto
        partes[i] = '<br>'.join(linhas + [atual])
    return ''.join(partes)


def aplicar(mapa, dados_fonte, lista=None):
    """{chave: (EN, PT)} com as quebras nos grupos "letra", e quantos textos mudaram. Lê a fonte só se precisar."""
    grupos = [t for t in (telas() if lista is None else lista) if t['quebra'] == 'letra']
    novo, mudou, fonte = dict(mapa), 0, None
    for chave, (en, pt) in mapa.items():
        t = next((t for t in grupos if chave.startswith(t['grupo'])), None)
        if not t:
            continue
        fonte = fonte or Fonte(dados_fonte())
        com_quebra = quebrar(pt, fonte.medir, t['largura'] / t['fonte'] * MARGEM)
        if com_quebra != pt:
            novo[chave] = (en, com_quebra)
            mudou += 1
    return novo, mudou
