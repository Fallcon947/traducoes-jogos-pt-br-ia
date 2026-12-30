"""Glossário dos jogos: um glossario.json por jogo, no mesmo formato, e as funções que o leem.

O glossario.json da pasta do jogo é a fonte (edite-o à mão). A seção 2 do TRANSLATION_GUIDE.md é gerada dele
(`python extrator/lotes.py glossario`, que roda também no `estado`): não edite a tabela do guia.

Cada termo é um objeto com estes campos:

| Campo | Obrigatório | Conteúdo |
|---|---|---|
| termo | sim | forma em inglês, como aparece no jogo (singular; o plural e o possessivo já casam) |
| traducao | sim | forma em PT-BR a usar; igual ao termo quando fica em inglês |
| categoria | sim | uma de CATEGORIAS |
| genero | sim | "m", "f" ou null (para personagens, o gênero da pessoa; para os demais, o do substantivo em PT) |
| notas | sim | uso, contexto ou papel (para personagens: quem é, em poucas palavras); pode ser "" |
| variantes | sim | formas erradas já vistas no PT; o QA acusa quando aparecem sem a forma certa |
| status | sim | "aprovado" ou "proposta" (sugerida, aguardando o usuário) |
| traduzir | não | false = fica em inglês (nomes próprios); o QA confere que o termo aparece igual no PT |
| contexto | não | em que caso a tradução vale; obrigatório quando o termo tem mais de uma entrada (uma por sentido) |
| maiusculas | não | true = só casa com a grafia exata (nomes que também são palavras comuns, como "Order") |

    g = carregar(caminho)            # lista de termos, com 'padrao' (regex) compilado
    compilar(g)                      # compila 'padrao' numa lista já carregada
    termos_em(texto_en, g)           # termos presentes no texto (para mostrar num lote)
    formatar(termos)                 # linhas "EN = PT (masc.) [notas] [contexto: ...]"
    variantes_em(texto_pt, g)        # termos cujas variantes erradas aparecem no PT
    validar(g)                       # problemas de formato (lista de mensagens)
    atualizar_guia(guia, g)          # regrava a tabela da seção 2 do guia, entre GUIA_INICIO e GUIA_FIM
"""
import json
import re

CATEGORIAS = {
    'tratamento': 'Tratamento e títulos',
    'personagem': 'Personagens',
    'faccao': 'Facções, organizações e espécies',
    'lugar': 'Lugares e naves',
    'conceito': 'Conceitos do mundo',
    'modo': 'Modos, menus e sistemas',
    'combate': 'Combate e efeitos',
    'carta': 'Cartas e classes',
    'atributo': 'Atributos',
    'interface': 'Interface',
}
CAMPOS = ('termo', 'traducao', 'categoria', 'genero', 'notas', 'variantes', 'status')
GUIA_INICIO = '<!-- glossario:inicio (gerado de glossario.json por lotes.py glossario; não edite à mão) -->'
GUIA_FIM = '<!-- glossario:fim -->'
# Padrão do glossário, igual em todos os guias (vai no topo do bloco gerado).
PADRAO = '''### 2.1. Como usar

- Use a coluna "PT-BR (usar)"; "(manter)" quer dizer que fica em inglês. Cada sentido de um termo tem uma só tradução.
- Uma palavra com mais de um sentido tem uma linha por sentido, e a coluna "Contexto" diz em que caso cada uma vale.
  Leia a frase antes de escolher a linha. O QA aceita a tradução de qualquer uma delas: o sentido certo é com você.
  Se o sentido não estiver em nenhuma linha, traduza pelo contexto, mesmo que o QA sinalize.
- O lote mostra, na linha `#glossário`, os termos que aparecem nos textos dele.
- O QA sinaliza o texto em que o termo do EN não aparece com a tradução padronizada (tipo `glossario`; `glossario?` se
  só parte dela aparece), o artigo que não combina com a coluna "Gênero" (`concordancia`) e o texto que usa uma das
  formas da coluna "Variantes (corrigir)" (`glossario` no CZN, `variante` no PGR). Para corrigir:
  `lotes.py revisar <qtd> --qa <tipo>`.
- Termos com * são propostas, ainda não aprovadas pelo usuário. Use-as, mas não as trate como definitivas.

### 2.2. O que entra no glossário

| Categoria (`categoria`) | O que vai nela |
|---|---|
{categorias}

Entram também as palavras comuns que o jogo usa como termo (com `maiusculas: true`). Não entram frases
inteiras, nomes de itens ou de cartas avulsos, nem palavras sem sentido especial no jogo.

### 2.3. Formato de cada termo (`glossario.json`)

| Campo | Obrigatório | Conteúdo |
|---|---|---|
| `termo` | sim | como aparece no EN (com a grafia do jogo) |
| `traducao` | sim | a forma em PT-BR; igual ao `termo` quando fica em inglês |
| `categoria` | sim | uma das categorias de 2.2 |
| `genero` | sim | `"m"`, `"f"` ou `null`; nos personagens, o gênero da pessoa, para a concordância |
| `notas` | sim | quem é ou o que é, plural, artigo, contexto; `""` se não houver |
| `variantes` | sim | formas erradas já vistas no PT, que o QA aponta; `[]` se não houver |
| `status` | sim | `"aprovado"` (decidido pelo usuário) ou `"proposta"` |
| `contexto` | não | em que caso a tradução vale; obrigatório quando o termo tem mais de uma entrada (uma por sentido) |
| `traduzir` | não | `false`: fica em inglês |
| `maiusculas` | não | `true`: casa só com a grafia exata ("Order", "Heal") e não com a palavra comum |

### 2.4. Como mudar

1. Edite o `glossario.json` (nunca a tabela abaixo). Termo novo entra com `"status": "proposta"`. Se a palavra tiver
   outro sentido, crie outra entrada com o mesmo `termo` e preencha o `contexto` de todas.
2. Rode `python extrator/lotes.py glossario`: ele valida os campos e regrava esta seção.
3. Só o usuário aprova: troque para `"aprovado"` quando ele decidir e registre a decisão no guia.
4. Ao trocar a tradução de um termo, ponha a forma antiga em `variantes` e corrija os textos pelo QA.

### 2.5. Termos'''
DESCRICOES = {
    'tratamento': 'como os personagens chamam o protagonista; títulos e formas de tratamento',
    'personagem': 'todo personagem com fala ou citado: nome, gênero e quem é (uma linha)',
    'faccao': 'facções, organizações, esquadrões, espécies e inimigos recorrentes',
    'lugar': 'cidades, regiões, naves e estações',
    'conceito': 'conceitos do mundo e da história (energias, doenças, eventos, tecnologias)',
    'modo': 'modos de jogo, menus e sistemas',
    'combate': 'mecânicas, efeitos e estados de combate',
    'carta': 'classes e tipos de carta ou de unidade',
    'atributo': 'atributos e estatísticas',
    'interface': 'palavras de interface que se repetem em muitos textos',
}


def compilar(g):
    for x in g:
        base = re.escape(x['termo']).replace(r'\ ', r'[\s-]')
        if x['termo'].endswith('y'):   # Memory/Memories
            base = base[:-1] + '(?:y|ies)'
        flags = 0 if x.get('maiusculas') else re.I
        x['padrao'] = re.compile(r'(?<![A-Za-z])' + base + r"(?:s|es|'s)?(?![A-Za-z])", flags)
        # começo do termo em minúsculas: filtro barato antes da regex (o QA passa por centenas de milhares de textos)
        x['chave'] = re.split(r'[\s-]', x['termo'].lower())[0].rstrip('y')
    return g


def carregar(caminho):
    with open(caminho, encoding='utf-8') as f:
        return compilar(json.load(f))


def termos_em(texto, g):
    """Termos presentes no texto. Um termo que só aparece dentro de outro mais longo (Faint em "Faint Memory")
    não conta: vale o mais longo."""
    texto = texto or ''
    baixo = texto.lower()
    achados = [(x, [m.span() for m in x['padrao'].finditer(texto)]) for x in g if x.get('chave', '') in baixo]
    achados = [(x, s) for x, s in achados if s]
    longos = [(len(x['termo']), a, b) for x, s in achados for a, b in s]
    return [x for x, spans in achados
            if any(not any(n > len(x['termo']) and a2 <= a and b <= b2 for n, a2, b2 in longos) for a, b in spans)]


def traducoes(g):
    """Traduções de cada termo: mais de uma quando ele tem uma entrada por sentido."""
    r = {}
    for x in g:
        r.setdefault(x['termo'], []).append(x['traducao'])
    return r


def formatar(termos):
    out = []
    for x in termos:
        s = f"{x['termo']} = {x['traducao']}"
        if x.get('genero'):
            s += f" ({'masc.' if x['genero'] == 'm' else 'fem.'})"
        if x.get('notas'):
            s += f" [{x['notas']}]"
        if x.get('contexto'):
            s += f" [contexto: {x['contexto']}]"
        if x.get('status') == 'proposta':
            s += ' {proposta}'
        out.append(s)
    return out


def variantes_em(texto, g):
    """Termos cuja variante errada aparece no PT sem a forma certa (de nenhum dos sentidos do termo)."""
    texto = texto or ''
    certas = traducoes(g)
    achados = []
    for x in g:
        for v in x.get('variantes', ()):
            if len(v) > 3 and v not in certas[x['termo']] and not any(c in texto for c in certas[x['termo']]) \
                    and re.search(r'(?<!\w)' + re.escape(v) + r'(?!\w)', texto):
                achados.append(x)
                break
    return achados


def validar(g):
    erros, vistos = [], {}
    for i, x in enumerate(g):
        nome = x.get('termo', f'#{i}')
        falta = [c for c in CAMPOS if c not in x]
        if falta:
            erros.append(f'{nome}: faltam {", ".join(falta)}')
        if x.get('categoria') not in CATEGORIAS:
            erros.append(f'{nome}: categoria {x.get("categoria")!r} fora de {", ".join(CATEGORIAS)}')
        if x.get('genero') not in ('m', 'f', None):
            erros.append(f'{nome}: genero deve ser "m", "f" ou null')
        if x.get('status') not in ('aprovado', 'proposta'):
            erros.append(f'{nome}: status deve ser "aprovado" ou "proposta"')
        if not isinstance(x.get('variantes', []), list):
            erros.append(f'{nome}: variantes deve ser uma lista')
        if not isinstance(x.get('contexto', ''), str):
            erros.append(f'{nome}: contexto deve ser um texto')
        vistos.setdefault(nome.lower(), []).append(x)
    for entradas in vistos.values():   # um termo com mais de um sentido: uma entrada por sentido, com contexto
        if len(entradas) < 2:
            continue
        nome = entradas[0].get('termo')
        if not all(x.get('contexto') for x in entradas):
            erros.append(f'{nome}: repetido; preencha o contexto de todas as entradas')
        if len({(x.get('traducao') or '').lower() for x in entradas}) < len(entradas):
            erros.append(f'{nome}: repetido com a mesma tradução')
    return erros


def _celula(s):
    return (s or '').replace('|', '\\|').replace('\n', ' ')


def tabela(g):
    """Linhas Markdown da seção 2 do guia: um bloco por categoria, na ordem de CATEGORIAS."""
    gen = {'m': 'masc.', 'f': 'fem.', None: ''}
    cats = '\n'.join(f'| {t} (`{c}`) | {DESCRICOES[c]} |' for c, t in CATEGORIAS.items())
    linhas = PADRAO.format(categorias=cats).split('\n') + ['']
    linhas += [f'{len(g)} termos ({sum(x.get("status") == "aprovado" for x in g)} aprovados; os marcados com * são '
              'propostas, à espera do usuário). "(manter)" = fica em inglês.']
    for cat, titulo in CATEGORIAS.items():
        termos = sorted((x for x in g if x.get('categoria') == cat), key=lambda x: x['termo'].lower())
        if not termos:
            continue
        linhas += ['', f'**{titulo}**', '', '| Inglês | PT-BR (usar) | Gênero | Notas | Contexto | Variantes (corrigir) |',
                   '|---|---|---|---|---|---|']
        for x in termos:
            pt = '(manter)' if x.get('traduzir') is False or x['traducao'] == x['termo'] else x['traducao']
            marca = '*' if x.get('status') == 'proposta' else ''
            linhas.append(f"| {_celula(x['termo'])}{marca} | {_celula(pt)} | {gen.get(x.get('genero'), '')} | "
                          f"{_celula(x.get('notas'))} | {_celula(x.get('contexto')) or '—'} | "
                          f"{_celula(', '.join(x.get('variantes') or [])) or '—'} |")
    return linhas


def atualizar_guia(caminho, g):
    """Regrava a tabela entre GUIA_INICIO e GUIA_FIM no guia (os marcadores precisam existir)."""
    texto = _ler(caminho, encoding='utf-8')
    if GUIA_INICIO not in texto or GUIA_FIM not in texto:
        raise SystemExit(f'{caminho}: faltam os marcadores do glossário ({GUIA_INICIO} ... {GUIA_FIM})')
    bloco = '\n'.join([GUIA_INICIO] + tabela(g) + [GUIA_FIM])
    texto = re.sub(re.escape(GUIA_INICIO) + r'.*?' + re.escape(GUIA_FIM), lambda m: bloco, texto, flags=re.S)
    with open(caminho, 'w', encoding='utf-8', newline='\n') as f:
        f.write(texto)


def _ler(caminho, encoding):
    with open(caminho, encoding=encoding) as f:
        return f.read()
