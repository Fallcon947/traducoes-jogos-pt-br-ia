"""Textos do CZN: caminhos, agrupamento das chaves em arquivos e leitura/gravação de textos/.

Cada arquivo de textos/ é um JSON plano {chave: [EN, PT]} na ordem do text.db do jogo, uma linha por texto.
PT null = falta traduzir; PT igual ao EN = mantido em inglês de propósito.
"""
import json
import os
import re

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEXTOS = os.path.join(RAIZ, 'textos')
TRADUCAO = os.path.join(RAIZ, 'traducao')
EXTRACAO = os.path.join(RAIZ, 'extracao')
TEXT_DB = 'text/en/text.db'
MINIMO = 30   # grupos menores que isso vão para <categoria>/_outros.json

_CENA = re.compile(r'^[a-z]{0,3}\d')
_CAPITULO = re.compile(r'^(.*?s\d\d)')


def grupo(chave):
    """(categoria, arquivo) de uma chave do text.db."""
    if '@' in chave:
        p, resto = chave.split('@', 1)
        if _CENA.match(p):
            m = _CAPITULO.match(p)
            return 'cenas', m.group(1) if m else p.split('_')[0]
        if p == 'enact':
            return 'legado', '_'.join(resto.split('@')[0].split('_')[:2])
        return 'tabelas', p.split('_')[0]
    if chave.startswith('err:'):
        return 'interface', 'erros'
    partes = chave.split('_')
    return 'interface', '_'.join(partes[:2]) if partes[0] == 'ui' and len(partes) > 1 else partes[0]


def agrupar(chaves):
    """{(categoria, arquivo): [chaves]} juntando os grupos pequenos em _outros."""
    g = {}
    for k in chaves:
        g.setdefault(grupo(k), []).append(k)
    final = {}
    for (cat, arq), ks in g.items():
        destino = (cat, arq) if len(ks) >= MINIMO else (cat, '_outros')
        final.setdefault(destino, []).extend(ks)
    return final


def caminho(cat, arq):
    return os.path.join(TEXTOS, cat, re.sub(r'[^\w.-]', '_', arq) + '.json')


def arquivos(base=None):
    """Caminhos de todos os JSON de textos/ (ou de base), relativos a ela."""
    base = base or TEXTOS
    res = []
    for raiz, _, nomes in os.walk(base):
        for n in nomes:
            if n.endswith('.json'):
                res.append(os.path.relpath(os.path.join(raiz, n), base).replace(os.sep, '/'))
    return sorted(res)


def ler(rel, base=None):
    with open(os.path.join(base or TEXTOS, rel), encoding='utf-8') as f:
        return json.load(f)


def formatar(dados):
    """Conteúdo de um arquivo de textos/: uma linha por texto, para diffs legíveis."""
    linhas = ['  %s: %s' % (json.dumps(k, ensure_ascii=False), json.dumps(v, ensure_ascii=False))
              for k, v in dados.items()]
    return '{\n' + ',\n'.join(linhas) + '\n}\n'


def gravar(path, dados):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8', newline='\n') as f:
        f.write(formatar(dados))


def espaco(rel):
    """Espaço de nomes das chaves de um arquivo: 'text' (text.db) ou 'story:<banco>' (roteiros)."""
    if rel.startswith('historia/'):
        return 'story:' + os.path.splitext(os.path.basename(rel))[0]
    return 'text'


def todos(base=None):
    """{espaço: {chave: [EN, PT, ...]}} de todos os arquivos."""
    res = {}
    for rel in arquivos(base):
        res.setdefault(espaco(rel), {}).update(ler(rel, base))
    return res


# ---------------------------------------------------------------- quem fala (roteiros dos story.db)
# O campo talker dos roteiros vem em coreano; o nome em inglês está no text.db em actor@name@<coreano>.
FIXOS = {'주인공': 'Protagonista', '남주인공': 'Protagonista', '여주인공': 'Protagonista', '함장': 'Protagonista',
         '어린 함장': 'Protagonista (criança)', '나레이션': 'Narração', '3인칭': 'Narração', '효과음': 'Efeito sonoro'}
TIPOS = {'CHAPTER': '[capítulo]', 'LOCATION': '[local]', 'ENDING': '[fim]', 'NARRATION': 'Narração'}


def _nome(base, nomes):
    """Nome em inglês de um falante sem parênteses; None se não achar."""
    if base in FIXOS:
        return FIXOS[base]
    if 'actor@name@' + base in nomes:
        return nomes['actor@name@' + base]
    m = re.match(r'^(.*?)[\s_]*([A-Z]|\d+)[？?]?$', base)          # figurante: "해적 A" -> "Pirate A"
    if m and m.group(1) != base:
        n = _nome(m.group(1), nomes)
        if n:
            return n + ' ' + m.group(2)
    partes = base.split()
    for i in range(1, len(partes)):                                 # roupa/época: "수영복 올가" -> "Olga"
        n = _nome(' '.join(partes[i:]), nomes)
        if n:
            return n
    for i in range(len(partes) - 1, 0, -1):                         # sufixo: "나르쟈 신규" -> "Narja"
        n = _nome(' '.join(partes[:i]), nomes)
        if n:
            return n
    return None


def falante(talker, name, tipo, nomes):
    """Rótulo de quem fala, em português/inglês, para o 3º item das linhas dos roteiros.

    nomes: {chave do text.db: EN}. Nomes não resolvidos ficam em coreano entre aspas, para não perder a pista.
    """
    if tipo in TIPOS:
        return TIPOS[tipo]
    bruto = (name or talker or '').strip()
    if not bruto:
        return 'Narração' if tipo == 'CAPTION' else ''
    if '|' in bruto:                                                # fala em grupo
        return ' + '.join(falante(p, '', '', nomes) for p in bruto.split('|'))
    if '//' in bruto:                                               # "título // (nome)": o nome real vem no fim
        bruto = bruto.split('//')[-1].strip()
        bruto = re.sub(r'^.*?:', '', bruto.strip('()')).strip() or bruto
    pensamento = bool(re.match(r'^[({].*[)}]$', bruto)) and bruto not in ('{주인공}', '{(주인공)}')
    base = re.sub(r'[(){}]', '', bruto).strip()
    base = re.sub(r'\s*(독백|정면)$', '', base)
    n = _nome(base, nomes) or '"%s"' % base
    if tipo in ('CHOICE', 'SCORE_CHOICE_L', 'SCORE_CHOICE_R', 'CHAT_CHOICE1', 'CHAT_CHOICE2'):
        return n + ' (escolha)'
    if (pensamento or tipo in ('CAPTION', 'MONO')) and n not in ('Narração',):
        return n + ' (pensamento)'
    return n
