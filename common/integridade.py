"""Checagens de integridade das traduções, iguais para todos os jogos.

Pegam defeitos que o tradutor (pessoa ou agente) não vê no próprio texto:
  acento    – '?' no lugar de letra acentuada (texto que passou por um terminal sem UTF-8: "N?o", "ap?s", " ? ")
  mojibake  – UTF-8 lido como Latin-1 ("Ã©", "â€") ou caractere de substituição U+FFFD
  controle  – caractere de controle que o EN não tem
  neutra    – linguagem neutra ("juntes", "todes", "elu", "sozinhx", "amig@s"): não existe no português oficial
  misto     – palavras do inglês no meio do PT (tradução por substituição palavra a palavra: "moving cartas para the top")
  ordinal   – ordinal do inglês no PT ("tempo 14th"): use "14ª vez", "3º"
  europeu   – grafia de Portugal ("Ómega", "pandémica", "facto") e "está a brilhar" (use "está brilhando"): o projeto é em português do Brasil
  hora      – espaço dentro da hora ("08: 30 PM") ou hora sem os dois-pontos ("5 00 PM", "6, 55"), que o EN não tem
  data      – data na ordem do inglês ("Fevereiro 4, 2162", "dezembro de 20, 2160"): use "4 de fevereiro de 2162"
  possessivo – possessivo do inglês no PT ("Wanshi 's cabelos")
  espaco    – espaço que o EN não tem: "Mako- 3", "24 / 7", "(Olhe para Lucia )"
  milhar    – milhar com a vírgula do inglês ("7,000 de Soro"): use ponto ("7.000")
  repetida? – palavra repetida ("suave e suave", "azul azul"): suspeita fraca, porque às vezes a frase está certa
  marcas    – dupla: mesma marca de abertura repetida em sequência ("<#111><#111>"), que o EN não tem;
              enchimento: marca de cor vazia ou solta depois do ponto final, posta só para igualar a contagem do EN
              (reestruture a frase para as marcas envolverem os termos que o EN destaca)
  acento?   – suspeita mais fraca: '?' colado na palavra e seguido de minúscula ("est? ali")

`corrompido` devolve só os defeitos certos (acento, mojibake, controle, neutra): os importadores recusam o lote com eles.
`verificar` devolve todos, para o QA.
"""
import os
import re
import subprocess

LETRA = 'A-Za-zÀ-ÖØ-öø-ÿ'
_ACENTO = [
    re.compile(rf'[{LETRA}]\?+[{LETRA}]'),         # N?o, ap?s, Puni??o
    re.compile(rf'[{LETRA}]\?-(?:l[oa]s?|me|te|se|nos)\b'),   # ativ?-lo
    re.compile(rf'(?<![{LETRA}])(?:at|voc|tamb|algu|ningu|est|ent|ap|j)\?(?![{LETRA}])', re.I),   # at? 4 vezes, voc?!
    re.compile(r'(?:^|[\s>(“"])\?[a-zà-ÿ]'),       # ?ltima, ?rea
    re.compile(r'(?:^|\s)\?(?=\s)'),               # "quem ? o", "Galáctico ? Temporada"
]
_ACENTO_FRACO = re.compile(rf'[{LETRA}]\? [a-zà-ÿ]')   # "est? ali" (pode ser pergunta seguida de minúscula)
_COLADO = re.compile(rf'[{LETRA}]\?')
_MOJIBAKE = re.compile(r'Ã[\x80-\xbf‚ƒ„…†‡ˆ‰Š‹ŒŽ‘’“”•–—˜™š›œžŸ¡-¿]|Â[\xa0-\xbf]|â€|\ufffd')
_CONTROLE = re.compile(r'[\x00-\x08\x0b\x0c\x0e-\x1f\x7f]')
_DUPLA = re.compile(r'(<(?!br>)[^/<>][^<>]*>)\1')   # <br><br> é quebra de parágrafo, não erro
# Marcas postas só para igualar a contagem do EN: vazias ("<color=#f00> </color>") ou soltas depois do ponto final
_ENCHIMENTO = [re.compile(r'<color=[^>]*>\s*</color>'),
               re.compile(r'[.!?]\s*(?:</size>\s*)?(?:<color=[^>]*>[^<.!?]{0,25}</color>\s*)+(?:</size>)?\s*$')]

# Palavras do inglês que não existem (ou quase nunca aparecem soltas) em português.
INGLES = frozenset('''the of and with will would should could is are was were been being that this these those your you
from which when where while into onto upon each every their there they them its it's has have had not cannot can't don't
doesn't isn't won't regardless obtained guaranteed probability maintained favorited moving using supporting meeting
activating gaining performing creating increasing upgrading inflicting defeating quickly multiple enemies allies targets
enemy ally target turn turns card cards damage attack attacks if than per after before during until through'''.split())
_PALAVRA = re.compile(rf"[{LETRA}']+")
# Nome próprio: palavras com maiúscula ligadas por conectivos ("Shadow of the Moon", "Commence the Hunt")
_NOME = re.compile(r"[A-Z][\w'’-]*(?:[ :]+(?:(?:of|the|and|in|on|upon|to|a|an|for|with|from|at|de|till|under|beyond|against|without|into|over|by|as)\s+)*[A-Z0-9][\w'’-]*)+")
_GAGUEJO = re.compile(rf'(?<![{LETRA}])([{LETRA}]{{1,3}})-(?=\1)', re.I)   # "Is-isso"
_PLURAL = re.compile(r'\(\w{1,3}\)')   # adicional(is), carta(s)
_SEM_TEXTO = re.compile(r'<[^>]*>|\[[^\]]*\]|\{[^}]*\}|\$[^$\s]+\$|【[^】]*】|%[0-9.]*[sdf]|#[a-z][a-z0-9_]*#|\^[^^\s]+\^'
                        r'|\b[a-z0-9]+(?:[_@][a-z0-9]+)+\b|\brock and roll\b')   # códigos do jogo (card_filter)
_ORDINAL = re.compile(r'(?<![\w.])\d+(?:st|nd|rd|th)(?!\w)')
# Grafias que só existem em Portugal (lista fechada: "também", "alguém" e "história" levam agudo nos dois países)
_EUROPEU = re.compile(r'(?<!\w)(?:ómega|(?:pand|epid|acad|pol)émic[oa]s?|génios?|géneros?|géneses?|genéticamente|fenómenos?|'
                      r'(?:econ|anat|astron|at)ómic[oa]s?|autónom[oa]s?|electrónic[oa]s?|eletrónic[oa]s?|h[eé]terómer[oa]s?|'
                      r'factos?|óptim[oa]s?|direcç(?:ão|ões)|acç(?:ão|ões)|projectos?|equipas|ecrãs?|connosco|registos?)(?!\w)', re.I)
_HORA = re.compile(r'(?<!\d)\d{1,2}: \d{2}(?!\d)')
_HORA_EN = re.compile(r'(?<!\d)\d{1,2}:\d{2}(?!\d)')

_HORAS_EN = re.compile(r'(?<![\d:.])\d{1,2}:\d{2}(?::\d{2})?(?![\d:])')
_MES = '(?:janeiro|fevereiro|março|abril|maio|junho|julho|agosto|setembro|outubro|novembro|dezembro)'
_DATA = re.compile(rf'(?<!\w){_MES} (?:(?:de )?\d{{1,2}}, ?\d{{4}}|\d{{1,2}}(?!\w| ?[h:]))', re.I)
_POSSESSIVO = re.compile(r"([^\W\d_]+) ?[’']s(?= [a-zà-ÿ])")
_ESPACO = [re.compile(r'(?<!\w)[A-Za-z]{1,12}- \d+(?!\w)'),      # Mako- 3
           re.compile(r'\d (?:/ ?|/)\d|\d/ \d'),                 # 24 / 7
           re.compile(r'\( |(?<=\S) \)')]                       # ( Lucia chamando )
_MILHAR = re.compile(r'(?<![\d.,])\d{1,3}(?:,\d{3})+(?![\d,])')
# só minúsculas: "Epifanias e Epifanias Divinas" e "Zero e Zero" são nomes
_REPETIDA = re.compile(r'(?<![\w-])(?!(?:muit[oa]s?|mais|cada|vezes|centenas|milhares|tempos?|anos?|dias?|horas?|para|quando|fazer|como|assim|'
                       r'amanhã|nada|tudo|segue|passo|pouco)(?!\w))([a-zà-ÿ]{4,})(?: e)? \1(?![\w-])')
_REPETIDA_EN = re.compile(r"\b([\w']+)\b(?:\W+|,? and )\1\b", re.I)
_A_INFINITIVO = re.compile(r'(?<!\w)(?:estou|estás?|estamos|estão|estava[ms]?|estávamos|esteve|estiveram|estar) a '
                           r'(?!(?:par|mar|mulher|líder|qualquer)(?!\w))[a-zà-ÿ]+[aeiô]r(?:-\w+)*(?!\w)', re.I)

# Linguagem neutra: palavras em "-e" (lista fechada: "cidade" e "grandes" também terminam assim) e em "-x"/"-@"
_NEUTRA = re.compile(
    r'(?<!\w)(?i:elus?|delus?|nelus?|aquelus?|todes|juntes|nosses|vosses|mesmes?|algumes|nenhumes?|outres|'
    r'(?:bem-)?vindes|(?:amigu|inimigu|companheir|pioneir|cavalheir|guerreir|prisioneir|menin|garot|filh|alun|sozinh|'
    r'querid|obrigad|cansad|ocupad|preparad|errad|perdid|ferid|feriad|animad|preocupad|enganad|namorad|convidad|'
    r'solda?d|empregad|unid|adult|irman|pront|sincer)es?)(?!\w)'
    r'|(?<!\w)(?=[a-zà-ÿ]*[aeiouà-ÿ][a-zà-ÿ]*x)[a-zà-ÿ]{2,}(?:nh|[tdgrnl])xs?(?!\w)'
    r'|(?<!\w)[a-zà-ÿ]{3,}@s?(?![\w#@!$%&*.])')


def _sem_nomes(en, pt):
    """PT sem marcas e sem trechos copiados do EN que começam com maiúscula (nomes: "Shadow of the Moon")."""
    pt = _SEM_TEXTO.sub(' ', pt)
    en = _SEM_TEXTO.sub(' ', en or '')
    nomes = {m.group() for i in range(len(en)) if en[i].isupper() and (i == 0 or not en[i - 1].isalnum())
             for m in [_NOME.match(en, i)] if m}
    trechos = set()
    for m in nomes:   # o nome e seus prefixos que terminam em palavra com maiúscula ("Where Nightmares Dwell: Chapter 24")
        partes = m.split(' ')
        trechos.update(' '.join(partes[:n]).rstrip(':') for n in range(1, len(partes) + 1) if partes[n - 1][:1].isupper())
    for m in sorted(trechos, key=len, reverse=True):
        pt = re.sub(r'(?<!\w)' + re.escape(m) + r'(?!\w)', ' ', pt)
    return _PLURAL.sub(' ', pt)


def ingles_no_pt(en, pt):
    """Palavras do inglês que sobraram no PT (fora de marcas e de nomes copiados do EN)."""
    if not pt or pt == en or INGLES.isdisjoint(_PALAVRA.findall(pt.lower())):
        return []
    return [w for w in _PALAVRA.findall(_GAGUEJO.sub(' ', _sem_nomes(en, pt))) if w.lower() in INGLES and not (len(w) > 1 and w.isupper())]


def corrompido(en, pt):
    """Defeitos certos, que impedem gravar: ['acento'|'mojibake'|'controle'|'neutra', ...]."""
    en = en or ''
    p = []
    if any(r.search(pt) and not r.search(en) for r in _ACENTO):
        p.append('acento')
    if _MOJIBAKE.search(pt) and not _MOJIBAKE.search(en):
        p.append('mojibake')
    if _CONTROLE.search(pt) and not _CONTROLE.search(en):
        p.append('controle')
    if _NEUTRA.search(pt) and not _NEUTRA.search(en):
        p.append('neutra')
    return p


def _hora_sem_pontos(en, pt):
    """O EN tem uma hora que o PT escreve sem os dois-pontos ("5 00 PM", "6, 55", "00 00 03")."""
    return any(h not in pt and re.search(r'(?<![\d,.])' + '(?: |, )'.join(h.split(':')) + r'(?![\d,])', pt)
               for h in _HORAS_EN.findall(en))


def verificar(en, pt):
    """Todos os defeitos de integridade, para o QA."""
    en = en or ''
    p = corrompido(en, pt)
    if ('acento' not in p and len(_ACENTO_FRACO.findall(pt)) > len(_ACENTO_FRACO.findall(en))
            and len(_COLADO.findall(pt)) > len(_COLADO.findall(en))):   # "Chrome? & Wanshi?" já tem '?' no EN
        p.append('acento?')
    ing = ingles_no_pt(en, pt)
    if ing:
        p.append('misto:' + ' '.join(sorted(set(w.lower() for w in ing))[:5]))
    if _ORDINAL.search(pt) and _ORDINAL.search(_sem_nomes(en, pt)):
        p.append('ordinal')
    m = _EUROPEU.search(pt)
    if m and m.group() not in en:
        p.append('europeu:' + m.group().lower())
    if m := _A_INFINITIVO.search(pt):
        p.append('europeu:' + m.group().lower())
    if ':' in en and (_HORA.search(pt) and _HORA_EN.search(en) and not _HORA.search(en) or _hora_sem_pontos(en, pt)):
        p.append('hora')
    if (m := _DATA.search(pt)) and m.group() not in en:
        p.append('data')
    if "'s" in pt or '’s' in pt:
        limpo = _sem_nomes(en, pt)
        if any(m.group(1).lower() != 'let' for m in _POSSESSIVO.finditer(limpo)):
            p.append('possessivo')
    if any(len(r.findall(pt)) > len(r.findall(en)) for r in _ESPACO):
        p.append('espaco')
    if ',' in pt and any(n in _MILHAR.findall(en) for n in _MILHAR.findall(pt)):
        p.append('milhar')
    if (m := _REPETIDA.search(pt)) and not _REPETIDA_EN.search(en):
        p.append('repetida?:' + m.group(1))
    if _DUPLA.search(pt) and not _DUPLA.search(en):
        p.append('marcas:dupla')
    if any(len(r.findall(pt)) > len(r.findall(en)) for r in _ENCHIMENTO):
        p.append('marcas:enchimento')
    return p


# ---------------------------------------------------------------- sugestão de acentos ('?' -> letra)
_MIN = 'áàâãéêíóôõúüç'
_TOKEN = re.compile(rf'(?<![{LETRA}?])[{LETRA}?]*[{LETRA}][{LETRA}?]*')


def vocabulario(textos_pt):
    """Contagem das palavras dos PT sem '?' (base para sugerir a letra que o '?' substituiu)."""
    import collections
    v = collections.Counter()
    for pt in textos_pt:
        if pt and '?' not in pt:
            v.update(_PALAVRA.findall(pt))
    return v


def _melhor(tok, vocab, inicio):
    for a, b in (('??es', 'ções'), ('??o', 'ção')):
        if tok.endswith(a) and '?' not in tok[:-len(a)]:
            return tok[:-len(a)] + b
    if tok.count('?') > 3:
        return None
    maius = len(tok.replace('?', '')) > 1 and tok.replace('?', '').isupper()
    res = ['']
    for i, ch in enumerate(tok):
        opcoes = (_MIN.upper() if maius or (i == 0 and inicio) else _MIN) if ch == '?' else ch
        res = [r + c for r in res for c in opcoes]
    cand = sorted((vocab[r], r) for r in res if vocab[r])
    if len(cand) > 1 and cand[-2][0] * 10 >= cand[-1][0]:
        return None   # ambíguo ("d?" = dá ou dê): fica para revisão
    return cand[-1][1] if cand else None


# "à" antes destas palavras ("à frente", "à esquerda"); o resto dos '?' soltos vira "—" ou "é" (veja _soltos)
_CRASE = frozenset('''frente esquerda direita distância reserva queima-roupa vontade medida procura espera parte
mão disposição noite tarde beira volta deriva tona mercê sua minha nossa primeira última seguinte'''.split())
_SOLTO = re.compile(r'(?:(?<=\s)|^)\?(?=\s)')
_TRACO_EN = re.compile(r'—|\s[-–]\s')
# depois destes verbos o '?' solto é "à" ("volta à Forma Primária")
_ANTES_CRASE = frozenset('volta voltam voltar retorna retornar vai ir leva levar chega chegar devido graças junto igual'.split())


def _soltos(pt, en):
    """Troca os '?' soltos (" ? "): "à" antes de _CRASE; "—" depois de "Lv.9"/"Nv. 9" ou quando o EN tem
    travessão ou " - " ainda não usado e a palavra seguinte começa com maiúscula ou marca; senão "é"."""
    tracos = len(_TRACO_EN.findall(en or ''))
    saida, ini = [], 0
    for m in _SOLTO.finditer(pt):
        antes, depois = pt[:m.start()].rstrip(), pt[m.end():].lstrip()
        prox = re.match(r"[\w-]+", re.sub(r'^(?:<[^>]*>\s*)+', '', depois))
        ant = antes.split()[-1].lower() if antes.split() else ''
        if (prox and prox.group().lower() in _CRASE) or ant in _ANTES_CRASE:
            c = 'à'
        elif re.search(r'(?:Lv|Nv)\.\s?\d+$', antes) or (tracos and depois[:1] and (depois[0].isupper() or depois[0] == '<' or antes.endswith('>'))):
            c, tracos = '—', tracos - 1
        else:
            c = 'É' if not antes or antes[-1] in '.!?…"“' or antes.endswith('<br>') else 'é'
        saida += [pt[ini:m.start()], c]
        ini = m.end()
    return ''.join(saida) + pt[ini:]


def sugerir_acentos(pt, vocab, en=None):
    """PT com os '?' dentro ou no início de palavras trocados pela palavra acentuada mais comum do vocabulário,
    "4? golpe" por "4º golpe" e, se `en` vier, os '?' soltos (" ? ") por "à", "—" ou "é" (_soltos)."""
    pt = re.sub(r'(?<=\d)\?(?= [a-zà-ÿ])', 'º', pt)

    def troca(m):
        tok = m.group()
        antes = pt[:m.start()].rstrip()
        ultima = antes.split()[-1] if antes.split() else ''
        inicio = (not antes or antes[-1] in '.!?>:“"' or antes.endswith('<br>')
                  or (len(ultima) > 2 and ultima[:1].isupper() and tok[0] == '?'))   # nome composto: "Trovão ?gneo" -> "Ígneo"
        miolo = tok.rstrip('?')
        depois = pt[m.end():]
        if miolo != tok and '?' not in miolo and vocab[miolo] and re.match(r'(?:\s*$|\s+[A-ZÀ-Ö"“]|<)', depois):
            return tok   # pergunta de verdade: "Quer continuar? Certo!"
        for alvo, resto in ((tok, ''), (miolo, tok[len(miolo):])):
            if '?' in alvo:
                b = _melhor(alvo, vocab, inicio)
                if b:
                    return b + resto
            elif not resto or vocab[alvo]:
                break
        return tok
    pt = _TOKEN.sub(troca, pt)
    return _soltos(pt, en) if en is not None else pt


def preencher_sugestoes(lote, vocab, caminho_pt):
    """Lote de revisão: grava em caminho_pt ({id: PT}) as sugestões de acento que resolvem o texto inteiro e
    anota em cada item 'sugestao' (o PT sugerido, mesmo parcial). Devolve quantos ficaram resolvidos."""
    import json
    pts = {}
    for i, x in lote.items():
        s = sugerir_acentos(x['pt'], vocab, x['en'] or '')
        if s != x['pt']:
            x['sugestao'] = s
            if not corrompido(x['en'], s) and len(_ACENTO_FRACO.findall(s)) <= len(_ACENTO_FRACO.findall(x['en'] or '')):
                pts[i] = s
    if pts:
        with open(caminho_pt, 'w', encoding='utf-8', newline='\n') as f:
            json.dump(pts, f, ensure_ascii=False, indent=1)
    return pts


def ler_pt(caminho, lote):
    """Lê o {id: PT} de um lote (traducao/lotes/Lxxxx_pt.json) e encerra com uma mensagem clara se ele não servir."""
    import json
    import sys
    nome = os.path.basename(caminho)
    try:
        with open(caminho, 'rb') as f:
            pts = json.loads(f.read().decode('utf-8-sig'))
    except UnicodeDecodeError as e:
        sys.exit(f'{nome} não está em UTF-8 ({e}). Grave o arquivo com a ferramenta de escrita de arquivos do agente.')
    except ValueError as e:
        sys.exit(f'{nome} não é um JSON válido: {e}')
    if not isinstance(pts, dict) or any(not isinstance(v, (str, type(None))) for v in pts.values()):
        sys.exit(f'{nome} deve ser um objeto {{"id": "PT", ...}}')
    sobra = [i for i in pts if i not in lote]
    if sobra:
        sys.exit(f'{nome} tem ids que não existem no lote: {", ".join(sobra[:10])}')
    return pts


def recusar_corrompidos(nome, itens):
    """Encerra sem importar nada se algum item ({id, chave, en, pt}) vier com caracteres corrompidos."""
    import sys
    ruins = [(x, corrompido(x['en'], x['pt'])) for x in itens]
    ruins = [(x, p) for x, p in ruins if p]
    if not ruins:
        return
    print(f'{nome}: nada importado. {len(ruins)} texto(s) com caracteres corrompidos (o texto passou por um terminal '
          'sem UTF-8?) ou linguagem neutra ("juntes": use o masculino no plural misto). Corrija no _pt.json e importe de novo:')
    for x, p in ruins[:30]:
        print(f"  {x['id']}|{x['chave']}|{','.join(p)}|{x['pt'][:120]!r}")
    sys.exit(1)


def arquivos_soltos(pasta, permitidos=()):
    """Arquivos fora do git (e não ignorados) na pasta de um jogo: scripts e listas temporárias esquecidos."""
    try:
        r = subprocess.run(['git', 'ls-files', '--others', '--exclude-standard', '--', '.'], cwd=pasta,
                           capture_output=True, text=True, encoding='utf-8')
    except OSError:
        return []
    return [a for a in r.stdout.splitlines() if a and not a.startswith(tuple(permitidos))]


def avisar_soltos(pasta, permitidos=()):
    soltos = arquivos_soltos(pasta, permitidos)
    if soltos:
        print(f'AVISO: {len(soltos)} arquivo(s) fora do git em {os.path.basename(pasta)}/ '
              f'(ex.: {", ".join(soltos[:5])}). Scripts e listas temporárias não ficam no repositório: apague-os.')
    return soltos
