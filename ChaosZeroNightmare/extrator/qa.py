"""QA e auditoria das traduções do CZN (EN -> PT). Só o que for sinalizado volta para revisão.

O motor e as checagens comuns ficam em ../common/qa.py (as mesmas no PGR). Verificações por texto:
  marcas      – <...>, {...}, #xx#, [c]/[fc]/[/], %s diferentes do EN (o montador recusa esses textos)
  glossario   – termo do glossário no EN sem a tradução padronizada no PT, ou uma das "variantes" (formas erradas) no PT
  glossario?  – suspeita mais fraca: só parte da tradução no PT; pode ser abreviação
  concordancia – artigo que não combina com o gênero do termo no glossário ("o Carta de Ataque")
  genero      – "(a)", "o(a)", "/a": o protagonista é o "Comandante" de qualquer gênero; reescreva sem marcar
  tamanho     – PT muito maior ou menor que o EN (possível corte ou alucinação)
  longo       – na interface, PT com mais de 1,6x os bytes do EN (botões e menus podem não caber)
  repeticao   – trecho repetido em loop
  ingles      – PT igual ao EN, com frase em inglês
  cifrao      – palavra-chave em inglês dentro de $...$ no PT ($Bind$): o jogo mostra o texto como está; traduza-a
  acento      – '?' no lugar de letra acentuada ("N?o", "ap?s", " ? "): o texto passou por um terminal sem UTF-8
  acento?     – suspeita mais fraca do mesmo defeito ("est? ali")
  mojibake    – UTF-8 lido como Latin-1 ("Ã©") ou U+FFFD; controle: caractere de controle que o EN não tem
  misto       – palavras do inglês no meio do PT ("moving cartas para the top"): retraduza a frase inteira
  ordinal     – ordinal do inglês no PT ("14th"); europeu: grafia de Portugal ("económica"); hora: "10: 00 AM"
  marcas:dupla – a mesma marca de abertura repetida em sequência

Uso (a partir de ChaosZeroNightmare/):
  python extrator/qa.py                 # todos os textos traduzidos + espaço no text.db
  python extrator/qa.py historia/       # só os arquivos de textos/ que começam com o prefixo
  python extrator/qa.py --lote L0001    # só um lote (traducao/lotes/L0001_pt.json)
Grava traducao/qa.json ({tipo: [{arq, chave, en, pt, quem, problema}]}) e imprime as contagens.
Para corrigir o que foi sinalizado, tire um lote de revisão: python extrator/lotes.py revisar <qtd> --qa <tipo>.
Na verificação completa, também avisa de arquivos de textos/ fora do formato do projeto (conserte com
"python extrator/lotes.py formatar") e de arquivos soltos (fora do git) na pasta do jogo.

Espaço: o text.db não pode crescer. O relatório mostra quantos bytes o PT acrescenta ao text.db e quanto
sobra da folga dos textos legados (enact@, ~917 KB, que o montador esvazia se precisar). Os story.db têm
folga de sobra (os outros idiomas das falas traduzidas são esvaziados).
"""
import collections
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(1, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
import textos as T  # noqa: E402
from lotes import JOGO  # noqa: E402
from common import qa as Q  # noqa: E402

MARCAS = re.compile(r'<[^>]*>|\{[^}]*\}|#[a-z_]+#|\[/?[a-z]{0,3}\]|\$[^$<>\n]+\$|%[0-9.]*[sdf]')
# palavra-chave de carta: "$Bind$", "$Morale#1$" (o número escolhe a variação do efeito); efeitos de texto
# (<$shake>) e ruído ($%!@#$) não casam
RE_CHAVE = re.compile(r"(?<!<)(?<!</)\$([A-Za-z][\w'’ :+!().-]*?)(#\d+)?\$")
# códigos do jogo: não são palavras do texto ("#result_damage_0#" não é "Damage", "<color_chaos>" não é "Chaos")
RE_CODIGO = re.compile(r'<(?!br>)[^<>]*>')
RE_VARIAVEL = re.compile(r'#[a-z][a-z0-9_]*#|\^[^^\s]+\^|\{[^{}]*\}|\b\w*[A-Za-z0-9][_@]\w[\w@]*')
FOLGA_LEGADO = 917222   # bytes liberados ao esvaziar os textos enact@ (build 196, teste D)
# valem para homens e mulheres ("a Chefe de Família"): o artigo segue a pessoa. Rei é a agente e também "o rei"
DOIS_GENEROS = {'Family Head', 'Boss', 'Captain', 'Chevalier', 'Controller', 'Hunter', 'Psionic', 'Ranger', 'Vanguard',
                'Forest Guide', "forest's proxy", 'Rei'}
_G = None
_MANTIDAS = None


def marcas(s):
    """Marcações do texto. O conteúdo de $...$ se traduz: dessas marcas conta só a quantidade."""
    return collections.Counter('$...$' if m[0] == '$' else m for m in MARCAS.findall(s or ''))


def visivel(en):
    """EN como o jogador o vê, sem cores nem variáveis (o conteúdo de $...$ fica)."""
    return RE_VARIAVEL.sub(' ', RE_CODIGO.sub('', en))


def chaves_em_ingles(en, pt):
    """Palavras-chave que ficaram em inglês dentro de $...$, menos as que têm o mesmo nome em PT ("Combo", "X")."""
    global _MANTIDAS
    if '$' not in en:
        return []
    if _MANTIDAS is None:
        _MANTIDAS = {x['en'].lower() for x in JOGO.celulas('tabelas/tooltip.json')
                     if x['chave'].startswith('tooltip@title@') and x['pt'] == x['en']}
    no_en = {m[1] for m in RE_CHAVE.finditer(en)}
    return [m[1] for m in RE_CHAVE.finditer(pt) if m[1] in no_en and m[1].lower() not in _MANTIDAS]


def _pular(t, en):
    # "haven't" não é o nome próprio Haven; no título do jogo, "Chaos" não se traduz
    return (t['termo'] == 'Haven' and re.search(r"\bhaven[’\']t\b", en, re.I)) or \
        (t['termo'] == 'Chaos' and 'Chaos Zero Nightmare' in en)


def verificar(en, pt, x=None):
    global _G
    if _G is None:
        _G = JOGO.carregar_glossario()
    arq = (x or {}).get('arq', '')
    p = []
    if marcas(en) != marcas(pt):
        p.append('marcas')
    limpo = visivel(en)
    p += Q.glossario(limpo, pt, _G, pular=_pular)
    p += [f"glossario:{t['termo']}" for t, v in Q.variantes(pt, _G, en=limpo)]
    p += [f'concordancia:{c}' for c in Q.concordancia(pt, _G, pular=DOIS_GENEROS)]
    if Q.neutro(pt, en):
        p.append('genero')
    if Q.tamanho(MARCAS.sub('', en), MARCAS.sub('', pt)):
        p.append('tamanho')
    if arq.startswith('interface/') and len(pt.encode()) > 1.6 * len(en.encode()) + 4:
        p.append('longo')
    if Q.repeticao(en, pt):
        p.append('repeticao')
    # os valores de interface/cv.json são nomes de dubladores e ficam romanizados
    if arq != 'interface/cv.json' and pt == en and Q.ingles(*[re.sub(r'\b(?:Sir|Lady)\b', ' ', MARCAS.sub('', en))] * 2, _G):
        p.append('ingles')
    if chaves_em_ingles(en, pt):
        p.append('cifrao')
    return p


def espaco():
    """Bytes que o PT acrescenta ao text.db (só textos com PT diferente do EN, fora do legado)."""
    extra = 0
    for arq in JOGO.arquivos():
        if T.espaco(arq) != 'text':
            continue
        for x in JOGO.celulas(arq):
            if x['pt'] is not None and x['pt'] != x['en']:
                extra += len(x['pt'].encode()) - len(x['en'].encode())
    return extra


def relatorio_espaco():
    e = espaco()
    print(f'text.db: o PT acrescenta {e:+d} bytes; folga dos textos legados {FOLGA_LEGADO} '
          f'({100 * max(e, 0) / FOLGA_LEGADO:.1f}% usada). Acima de 100%, é preciso encurtar textos.')


if __name__ == '__main__':
    Q.main(JOGO, verificar, relatorio_espaco)
