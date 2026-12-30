"""QA automático do PGR (EN -> PT). Só as linhas sinalizadas voltam para revisão.

O motor e as checagens comuns ficam em ../common/qa.py (as mesmas no CZN). Verificações:
  tags        – tags, placeholders ({0}, %s, 【kuroname】) e \\n literais diferentes do EN, ou, na ênfase da
                narração (<figura>, traduzida), "<" e ">" a mais ou a menos ou com espaço novo ("< Zayin >")
  glossario   – termo do glossário no EN sem a tradução padronizada no PT, ou com parte dela em inglês ("Projeto Winter")
  glossario?  – suspeita mais fraca: só parte da tradução no PT; pode ser abreviação ("o vírus", por "Vírus Punishing")
  variante    – forma errada do glossário (campo "variantes") no PT
  concordancia – artigo que não combina com o gênero do termo no glossário ("o Contaminação de Chaos")
  ordem       – nome da organização antes do substantivo, na ordem do inglês ("Kurono soldados" = "soldados da Kurono")
  comandante  – "(a)", "o(a)", "/a" ou particípio/adjetivo com gênero referido ao Comandante
  tamanho     – PT muito maior ou menor que o EN (possível corte ou alucinação)
  repeticao   – trecho repetido em loop
  ingles      – PT igual ao EN sem ser caso de "manter original"
  acento      – '?' no lugar de letra acentuada ("voc?", "ap?s", " ? "): o texto passou por um terminal sem UTF-8
  acento?     – suspeita mais fraca do mesmo defeito ("est? ali")
  mojibake    – UTF-8 lido como Latin-1 ("Ã©") ou U+FFFD; controle: caractere de controle que o EN não tem
  misto       – palavras do inglês no meio do PT ("the", "will"... fora de nomes): retraduza a frase inteira
  ordinal     – ordinal do inglês no PT ("14th"); europeu: grafia de Portugal ("Ómega", "económica"); hora: "10: 00 AM"
  marcas      – a mesma tag de abertura repetida em sequência
  legenda     – TSV de textos/legendas/ fora do formato (cabeçalho e id da VideoConfig, colunas, tempos em ordem e
                sem sobreposição, CRLF/BOM), com texto corrompido ou variante do glossário, ou fora do indice.json
                (só na verificação completa ou com o prefixo "legendas")
Para corrigir o que foi sinalizado: python extrator/lotes.py revisar <qtd> --qa <tipo>.

Uso:
  python extrator/qa.py                 # todos os textos traduzidos de textos/
  python extrator/qa.py historia/01     # só os arquivos de textos/ que começam com o prefixo
  python extrator/qa.py --lote L0001    # só um lote (traducao/lotes/L0001_pt.json)
Grava traducao/qa.json ({tipo: [{arq, chave, linha, col, en, pt, quem, problema}]}), fora do git.
Imprime só as contagens; os detalhes vão para o arquivo.
"""
import collections
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(1, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
from lotes import JOGO  # noqa: E402
from memoria import manter_original  # noqa: E402
from common import qa as Q  # noqa: E402
from common import integridade as I  # noqa: E402

# Marcas de verdade (rich text do Unity e <Icon=...>), placeholders e \n literais. "<figura>" e "<GO JOIN THEM>" na
# narração são ênfase do texto e são traduzidos; os colchetes 【】 de textos em chinês ou japonês também.
RE_TAG = re.compile(r'</?(?:b|i|u|s|size|color|material|quad|sprite|icon|phonetic|sup|sub|mark|align|alpha|font|voffset|'
                    r'link|br|nobr|lowercase|uppercase|smallcaps|cspace|mspace|space|indent|line-height|pos|width|'
                    r'margin|rotate|style|gradient)(?=[=/>]|\s+\w+=)[^<>]*>|\{\d+\}|%[sd]|【[A-Za-z_]+】|\\n', re.I)
# Na ênfase, o PT mantém os sinais do EN: quantos "<" e ">" e nenhum espaço novo junto deles ("< Zayin >", "< < ... > >")
RE_ESPACO = re.compile(r'<\s+[^\s<>]|[^\s<>]\s+>')
# Comandante + (verbo de ligação) + palavra com gênero
RE_CMD = re.compile(r'(?<!\bd[oae] )(?<!\bentre )\bComandante\b(?:,\s+você)?\s+(?:\w+\s+){0,2}?(?:está|estava|esteve|parece|parecia|ficou|fica|foi|é|era|'
                    r'anda|continua|permanece|se sente|sentiu-se)\s+(?:muito\s+|tão\s+|bem\s+)?'
                    r'(\w+(?:ado|ada|ido|ida|oso|osa|ado|eiro|eira|inho|inha))\b', re.I)
# "o sinal do Comandante está bloqueado": o adjetivo é do sinal. "Comandante Simon foi resgatado": é outra pessoa.
RE_OUTRO_CMD = re.compile(r'\b[Cc]omandante\s+(?!Gray Raven\b)[A-ZÀ-Ý]')
RE_CMD_VOC = re.compile(r'\b(?:o|a)\s+Comandante\s+(?:é|está|parece)\s+(\w+(?:ado|ada|ido|ida))\b', re.I)
RE_NEUTRO = re.compile(r'\b\w+\((?:a|as|o|os)\)|\b\w+[oa]/[ao]s?\b')
# Texto dentro de marcas (<phonetic=Commandant>, <//COMMANDANT>) não é a fala: o glossário não vale nele
RE_ANOTACAO = re.compile(r'<phonetic=[^<>]*>|<//[^<>]*>|</?(?:size|color|link)[^<>]*>', re.I)
# valem para homens e mulheres ("uma Constructo", "uma Atacante"): o artigo segue a pessoa
DOIS_GENEROS = {'Construct', 'Mechanoid', 'Conductor', 'Attacker', 'Tank', 'Amplifier', 'Support', 'Vanguard',
                'Annihilator', 'Observer', 'Breaker', 'Overlinker'}
# nome de pessoa e de organização ("o Chaofeng", "a Chaofeng"; "a Leibowitz Company"): o artigo segue o sentido
PESSOA_E_GRUPO = {'Chaofeng', 'Leibowitz'}
SEM_GLOSSARIO = {'squad', 'EMP', 'Agent', 'Scavenger'}
# Outras traduções certas, pelo sentido (campo "contexto" do glossário) ou por abreviação: o PT com uma delas passa.
ACEITA = {t: re.compile(r, re.I) for t, r in {
    'Support': r'\bapoi|\breforç|\bajud',
    'Breaker': r'\bquebra|\bromp',
    'Teleport': r'\bteleport(?:a|e|ou)',              # o verbo é "teleportar-se"
    'Berserk': r'\bfurios[oa]s?\b',
    'Construct': r'\bconstru(?!ct|tos?\b)',           # verbo: "Construct 8 buildings"
    'Commandant': r'\bcomand(?:o|a|ar|ava|ou)\b',     # "quem comanda", "no comando": sem marcar gênero
    'Madam': r'\bsenhora\b',
    'Conductor': r'\bmaestro\b|\bmaquinista\b',
    'Sage': r'\bsálvias?\b',
    'Tank': r'\baquários?\b',
    'Punishing Virus': r'\bvírus\b',
    'Red Tide': r'\bmarés?\b',
    'Conservation Area': r'\báreas?\b',
    'Omega Weapon': r'\barmas?\b',
    'Signature Move': r'\bassinaturas?\b',
    'Signal Orb': r'\borbes?\b',
}.items()}
# ... menos onde o EN fala da classe do personagem ("Attacker/Support", "Breaker Construct"): aí vale só o glossário
_CLASSES = 'Attacker|Tank|Amplifier|Vanguard|Annihilator|Observer|Breaker|Overlinker|Support'
RE_CLASSE = {t: re.compile(rf'\b{t}s?[ -](?:class|type|role|Constructs?|characters?|Omniframes?)\b|'
                           rf'\b{t}s?\b(?:,| or| and|/|,? &) ?\b(?!{t})(?:{_CLASSES})s?\b|'
                           rf'\b(?!{t})(?:{_CLASSES})s?\b(?:,| or| and|/|,? &) ?{t}s?\b|\bclass:? {t}\b', re.I)
             for t in ('Support', 'Breaker', 'Tank')}
# Podem virar pronome ou sujeito oculto numa boa tradução: sem rastro do termo no PT ("Construto", "Corruptos"), é só suspeita ("glossario?")
OMITE = {'Commandant', 'Construct', 'Hetero-Creature', 'Corrupted', 'Mechanoid', 'Sage'}
# "Kurono soldados", "Cerberus Comandante": em português, o substantivo vem antes ("soldados da Kurono")
RE_ORDEM = re.compile(r'(?<![\w-])(?<!pediram a )((?:Babylonia|Gray Raven|Kowloong|Pulao|Strike Hawk|Cerberus|Kurono|Egret|WGAA) '
                      r'(?:Constructos?|Comandantes?|membros?|soldad[oa]s?|tripulantes?|líder(?:es)?|forças|tropas?|naves?|'
                      r'navios?|equipes?|salas?|salão|esquadr(?:ão|ões)|uniformes?|veículos?|pesquisador(?:es|as?)?|'
                      r'cientistas?|representantes?))(?!\w)', re.I)
_G = None


def _tags(s):
    # o valor de <phonetic=...> é traduzido de propósito: compara só o nome da tag
    c = collections.Counter(re.sub(r'^<phonetic=.*', '<phonetic>', t.lower()) for t in RE_TAG.findall(s))
    c.update({'#<': s.count('<'), '#>': s.count('>'), '#espaço': len(RE_ESPACO.findall(s))})
    return c


def _glossario(en, pt):
    """O glossário comum, menos o que o PGR aceita pelo sentido (ACEITA) e com as omissões como suspeita (OMITE)."""
    r = []
    ptl = pt.lower()
    for p in Q.glossario(en, pt, _G, pular=lambda t, en: t['termo'] in SEM_GLOSSARIO, exigir_mantidos=False):
        tipo, termo = p.split(':', 1)
        if termo in ACEITA and ACEITA[termo].search(pt) and not (termo in RE_CLASSE and RE_CLASSE[termo].search(en)):
            continue
        if tipo == 'glossario' and termo in OMITE and termo.lower()[:6] not in ptl:
            p = 'glossario?:' + termo
        r.append(p)
    return r


def _curto(en, pt):
    """EN curto encolhe muito em português coloquial ("Which book are you looking for?" = "Que livro?")."""
    return len(en) < 60 and 0.3 <= len(pt) / len(en) <= 2.2


def verificar(en, pt, x=None):
    global _G
    if _G is None:
        _G = JOGO.carregar_glossario()
    p = []
    if _tags(en) != _tags(pt):
        p.append('tags')
    visivel = RE_ANOTACAO.sub(' ', en)
    p += _glossario(visivel, pt)
    p += [f'variante:{v}' for t, v in Q.variantes(pt, _G, minimo=5, pular={'frame'}, en=visivel)]
    p += [f'concordancia:{c}' for c in Q.concordancia(pt, _G, pular=DOIS_GENEROS | PESSOA_E_GRUPO)]
    m = RE_ORDEM.search(RE_ANOTACAO.sub('', pt))
    if m:
        p.append('ordem:' + m.group(1))
    if RE_NEUTRO.search(pt):
        p.append('comandante:(a)')
    if re.search(r'\bCommandant\b', en):
        for m in list(RE_CMD.finditer(pt)) + list(RE_CMD_VOC.finditer(pt)):
            if RE_OUTRO_CMD.search(m.group()):
                continue
            p.append(f'comandante:{m.group(1)}')
            break
    if not re.search(r'[぀-鿿]', en) and Q.tamanho(en, pt) and not _curto(en, pt):
        p.append('tamanho')
    if Q.repeticao(en, pt):
        p.append('repeticao')
    if pt == en and not manter_original(en) and re.search(r'[a-z]{3,}\s+[a-z]{3,}', en):
        p.append('ingles')
    return p


RE_CABECALHO = re.compile(r'^# PGR PT-BR \| .+ \| VideoConfig (\d+)$')


def legendas(pasta=None, indice=None):
    """Confere os TSVs de textos/legendas/ (fora dos lotes, sem EN ao lado). Devolve [{arq, linha, pt, problema}].

    Formato: UTF-8 sem BOM, quebra LF, cabeçalho "# PGR PT-BR | <título> | VideoConfig <id>" com o id do nome do
    arquivo (o id da tabela VideoConfig, não o número do .usm) e linhas "início<TAB>fim<TAB>texto" em segundos,
    com início < fim, em ordem e sem sobreposição. O texto passa pela integridade (acentos, mojibake, inglês) e pelas
    variantes do glossário. Cada TSV precisa estar em traducao/indice.json ("legendas") e vice-versa.
    """
    global _G
    if _G is None:
        _G = JOGO.carregar_glossario()
    pasta = pasta or os.path.join(JOGO.TEXTOS, 'legendas')
    if indice is None:
        with open(os.path.join(JOGO.TRADUCAO, 'indice.json'), encoding='utf-8') as f:
            indice = json.load(f).get('legendas', {})
    res = []

    def prob(arq, linha, problema, pt=''):
        res.append(dict(arq='legendas/' + arq, chave=arq, linha=str(linha), col='', en='', pt=pt, quem='',
                        problema=problema))

    nomes = sorted(n for n in os.listdir(pasta) if n.endswith('.tsv')) if os.path.isdir(pasta) else []
    for n in nomes:
        with open(os.path.join(pasta, n), 'rb') as f:
            dados = f.read()
        try:
            txt = dados.decode('utf-8')
        except UnicodeDecodeError:
            prob(n, 0, 'legenda:utf8')
            continue
        if txt.startswith('﻿'):
            prob(n, 1, 'legenda:bom')
        if '\r' in txt:
            prob(n, 0, 'legenda:crlf')
        linhas = txt.lstrip('﻿').replace('\r\n', '\n').split('\n')
        m = RE_CABECALHO.match(linhas[0]) if linhas else None
        if not m:
            prob(n, 1, 'legenda:cabecalho', linhas[0] if linhas else '')
        elif m.group(1) + '.tsv' != n:
            prob(n, 1, 'legenda:id', linhas[0])
        fim_ant, ini_ant = 0.0, -1.0
        for i, l in enumerate(linhas[1:], 2):
            if not l.strip():
                continue
            partes = l.split('\t')
            if len(partes) != 3:
                prob(n, i, 'legenda:colunas', l)
                continue
            try:
                ini, fim = float(partes[0]), float(partes[1])
            except ValueError:
                prob(n, i, 'legenda:tempo', l)
                continue
            texto = partes[2]
            if not texto.strip():
                prob(n, i, 'legenda:vazia', l)
            if not ini < fim:
                prob(n, i, 'legenda:intervalo', l)
            if ini < ini_ant:
                prob(n, i, 'legenda:ordem', l)
            elif ini < fim_ant - 1e-6:
                prob(n, i, 'legenda:sobreposta', l)
            ini_ant, fim_ant = ini, max(fim, fim_ant)
            for p in I.verificar('', texto):
                prob(n, i, 'legenda:' + p, texto)
            for t, v in Q.variantes(texto, _G, minimo=5, pular={'frame'}):
                prob(n, i, f'legenda:variante:{v}', texto)
    for n in sorted(set(nomes) - set(indice)):
        prob(n, 0, 'legenda:fora_do_indice')
    for n in sorted(set(indice) - set(nomes)):
        prob(n, 0, 'legenda:sem_arquivo')
    return res


def depois():
    """Na verificação completa, junta as legendas ao qa.json (tipo "legenda")."""
    caminho = os.path.join(JOGO.TRADUCAO, 'qa.json')
    res = {}
    if os.path.exists(caminho):
        with open(caminho, encoding='utf-8') as f:
            res = json.load(f)
    achados = legendas()
    res['legenda'] = achados
    if not achados:
        res.pop('legenda')
    with open(caminho, 'w', encoding='utf-8') as f:
        json.dump(res, f, ensure_ascii=False, indent=1)
    n = len([x for x in os.listdir(os.path.join(JOGO.TEXTOS, 'legendas')) if x.endswith('.tsv')])
    print(f'legendas: {n} arquivo(s) | sinalizadas: {len(achados)} -> traducao/qa.json (tipo "legenda")')


if __name__ == '__main__':
    Q.main(JOGO, verificar, depois)
