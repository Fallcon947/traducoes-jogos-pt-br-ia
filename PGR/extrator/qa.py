"""QA automático do PGR (EN -> PT). Só as linhas sinalizadas voltam para revisão.

O motor e as checagens comuns ficam em ../common/qa.py (as mesmas no CZN). Verificações:
  tags        – tags, placeholders ({0}, %s, 【kuroname】) e \\n literais diferentes do EN, ou, na ênfase da
                narração (<figura>, traduzida), "<" e ">" a mais ou a menos ou com espaço novo ("< Zayin >")
  glossario   – termo do glossário no EN sem a tradução padronizada no PT
  variante    – forma errada do glossário (campo "variantes") no PT
  comandante  – "(a)", "o(a)", "/a" ou particípio/adjetivo com gênero referido ao Comandante
  tamanho     – PT muito maior ou menor que o EN (possível corte ou alucinação)
  repeticao   – trecho repetido em loop
  ingles      – PT igual ao EN sem ser caso de "manter original"
  acento      – '?' no lugar de letra acentuada ("voc?", "ap?s", " ? "): o texto passou por um terminal sem UTF-8
  acento?     – suspeita mais fraca do mesmo defeito ("est? ali")
  mojibake    – UTF-8 lido como Latin-1 ("Ã©") ou U+FFFD; controle: caractere de controle que o EN não tem
  misto       – palavras do inglês no meio do PT ("the", "will"... fora de nomes): retraduza a frase inteira
  marcas      – a mesma tag de abertura repetida em sequência
Para corrigir o que foi sinalizado: python extrator/lotes.py revisar <qtd> --qa <tipo>.

Uso:
  python extrator/qa.py                 # todos os textos traduzidos de textos/
  python extrator/qa.py historia/01     # só os arquivos de textos/ que começam com o prefixo
  python extrator/qa.py --lote L0001    # só um lote (traducao/lotes/L0001_pt.json)
Grava traducao/qa.json ({tipo: [{arq, chave, linha, col, en, pt, quem, problema}]}), fora do git.
Imprime só as contagens; os detalhes vão para o arquivo.
"""
import collections
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(1, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from lotes import JOGO  # noqa: E402
from memoria import manter_original  # noqa: E402
from common import qa as Q  # noqa: E402

# Marcas de verdade (rich text do Unity e <Icon=...>), placeholders e \n literais. "<figura>" e "<GO JOIN THEM>" na
# narração são ênfase do texto e são traduzidos; os colchetes 【】 de textos em chinês ou japonês também.
RE_TAG = re.compile(r'</?(?:b|i|u|s|size|color|material|quad|sprite|icon|phonetic|sup|sub|mark|align|alpha|font|voffset|'
                    r'link|br|nobr|lowercase|uppercase|smallcaps|cspace|mspace|space|indent|line-height|pos|width|'
                    r'margin|rotate|style|gradient)(?=[=/>]|\s+\w+=)[^<>]*>|\{\d+\}|%[sd]|【[A-Za-z_]+】|\\n', re.I)
# Na ênfase, o PT mantém os sinais do EN: quantos "<" e ">" e nenhum espaço novo junto deles ("< Zayin >", "< < ... > >")
RE_ESPACO = re.compile(r'<\s+[^\s<>]|[^\s<>]\s+>')
# Comandante + (verbo de ligação) + palavra com gênero
RE_CMD = re.compile(r'\bComandante\b(?:,\s+você)?\s+(?:\w+\s+){0,2}?(?:está|estava|esteve|parece|parecia|ficou|fica|foi|é|era|'
                    r'anda|continua|permanece|se sente|sentiu-se)\s+(?:muito\s+|tão\s+|bem\s+)?'
                    r'(\w+(?:ado|ada|ido|ida|oso|osa|ado|eiro|eira|inho|inha))\b', re.I)
RE_CMD_VOC = re.compile(r'\b(?:o|a)\s+Comandante\s+(?:é|está|parece)\s+(\w+(?:ado|ada|ido|ida))\b', re.I)
RE_NEUTRO = re.compile(r'\b\w+\((?:a|as|o|os)\)|\b\w+[oa]/[ao]s?\b')
SEM_GLOSSARIO = {'squad', 'EMP', 'Agent', 'Scavenger'}
_G = None


def _tags(s):
    # o valor de <phonetic=...> é traduzido de propósito: compara só o nome da tag
    c = collections.Counter(re.sub(r'^<phonetic=.*', '<phonetic>', t.lower()) for t in RE_TAG.findall(s))
    c.update({'#<': s.count('<'), '#>': s.count('>'), '#espaço': len(RE_ESPACO.findall(s))})
    return c


def verificar(en, pt, x=None):
    global _G
    if _G is None:
        _G = JOGO.carregar_glossario()
    p = []
    if _tags(en) != _tags(pt):
        p.append('tags')
    p += Q.glossario(en, pt, _G, pular=lambda t, en: t['termo'] in SEM_GLOSSARIO, exigir_mantidos=False)
    p += [f'variante:{v}' for t, v in Q.variantes(pt, _G, minimo=5, pular={'frame'})]
    if RE_NEUTRO.search(pt):
        p.append('comandante:(a)')
    if re.search(r'\bCommandant\b', en):
        for m in list(RE_CMD.finditer(pt)) + list(RE_CMD_VOC.finditer(pt)):
            p.append(f'comandante:{m.group(1)}')
            break
    if not re.search(r'[぀-鿿]', en) and Q.tamanho(en, pt):
        p.append('tamanho')
    if Q.repeticao(en, pt):
        p.append('repeticao')
    if pt == en and not manter_original(en) and re.search(r'[a-z]{3,}\s+[a-z]{3,}', en):
        p.append('ingles')
    return p


if __name__ == '__main__':
    Q.main(JOGO, verificar)
