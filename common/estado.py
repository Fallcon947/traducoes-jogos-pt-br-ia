"""Progresso da tradução no ROADMAP.md, igual para todos os jogos.

`gerar` recebe a contagem de textos por arquivo de `textos/` e regrava, no `<Jogo>/ROADMAP.md`, três tipos de bloco
gerado (o resto do roadmap é escrito à mão e fica como está):
  - "Progresso", no topo, entre `INICIO` e `FIM`: totais e a tabela por área (criado antes do primeiro "##");
  - o progresso de cada etapa, numa linha `<!-- etapa: <prefixos> -->...<!-- /etapa -->` escrita à mão na etapa:
    os prefixos (caminhos em `textos/`, separados por espaço; `!prefixo` exclui) dizem quais arquivos ela cobre,
    e o script põe entre os marcadores a % e os pendentes desses arquivos;
  - "Mapa por arquivo", no fim, entre `MAPA_INICIO` e `MAPA_FIM`: cada área com pendências e seus arquivos
    (✅ completo, 🔄 parcial com %, ⬜ não iniciado), os que faltam primeiro; no PGR também as tabelas.
Também põe a % no README.md do jogo e na linha dele no README.md da raiz.

As etiquetas ficam no roadmap, não no nome dos arquivos: os caminhos de `textos/` são chaves usadas pelo
extrator, pelos lotes e pelo montador. Quem chama é `python extrator/lotes.py estado`; não edite os blocos
gerados à mão.
"""
import collections
import datetime
import os
import re

INICIO = '<!-- estado:inicio (gerado por lotes.py estado; não edite à mão) -->'
FIM = '<!-- estado:fim -->'
MAPA_INICIO = '<!-- mapa:inicio (gerado por lotes.py estado; não edite à mão) -->'
MAPA_FIM = '<!-- mapa:fim -->'
ETAPA = re.compile(r'(<!-- etapa:([^>]*?)-->)(.*?)(<!-- /etapa -->)')
PROGRESSO_INICIO = '<!-- progresso:inicio (gerado por lotes.py estado) -->'
PROGRESSO_FIM = '<!-- progresso:fim -->'
COMPLETO, PARCIAL, NADA = '✅', '🔄', '⬜'
ANCORA_MAPA = 'ROADMAP.md#mapa-por-arquivo'


def _n(x):
    return f'{x:,}'.replace(',', '.')


def _pct(t, total):
    if not total:
        return '—'
    p = 100 * t / total
    if 99.95 <= p < 100:
        p = 99.9   # não arredonda para 100% o que ainda tem pendência
    return f'{p:.1f}%'.replace('.', ',')


def etiqueta(trad, pend):
    return COMPLETO if not pend else (NADA if not trad else PARCIAL)


def _linha_area(nome, c):
    tot = c['trad'] + c['pend']
    falta = c[PARCIAL] + c[NADA]
    return (f"| {nome} | {_pct(c['trad'], tot)} | {_n(c['trad'])} / {_n(tot)} | {_n(c['pend'])} | "
            f"{c[COMPLETO]} / {c[PARCIAL]} / {c[NADA]} | {falta} |")


def _somar(contagem, area):
    areas = collections.defaultdict(collections.Counter)
    total = collections.Counter()
    for arq, (trad, pend) in contagem.items():
        e = etiqueta(trad, pend)
        for c in (areas[area(arq)], total):
            c['trad'] += trad
            c['pend'] += pend
            c[e] += 1
    return areas, total


CABECALHO_AREAS = ('| Área | % | Textos traduzidos | Pendentes | Arquivos ✅ / 🔄 / ⬜ | Arquivos faltando |\n'
                   '|---|---:|---:|---:|---:|---:|')


def _resumo(areas, total):
    tot = total['trad'] + total['pend']
    arqs = total[COMPLETO] + total[PARCIAL] + total[NADA]
    falta = total[PARCIAL] + total[NADA]
    linhas = [f"**{_pct(total['trad'], tot)} traduzido**: {_n(total['trad'])} de {_n(tot)} textos "
              f"({_n(total['pend'])} pendentes). Arquivos: {arqs - falta} de {arqs} completos; faltam {falta} "
              f"({total[PARCIAL]} {PARCIAL} parciais e {total[NADA]} {NADA} não iniciados).", '', CABECALHO_AREAS]
    linhas += [_linha_area(a, areas[a]) for a in sorted(areas)]
    return linhas


def cobertos(contagem, prefixos):
    """Arquivos de `contagem` cobertos pelos prefixos de um marcador de etapa ("historia/ !historia/story_main")."""
    inclui = [p for p in prefixos.split() if not p.startswith('!')]
    exclui = [p[1:] for p in prefixos.split() if p.startswith('!')]
    return [a for a in contagem if any(a.startswith(p) for p in inclui) and not any(a.startswith(p) for p in exclui)]


def progresso_etapa(contagem, prefixos):
    """Texto gerado entre os marcadores de uma etapa."""
    arqs = cobertos(contagem, prefixos)
    if not arqs:
        return f'**Progresso:** nenhum arquivo em `textos/` casa com "{prefixos.strip()}".'
    trad = sum(contagem[a][0] for a in arqs)
    pend = sum(contagem[a][1] for a in arqs)
    if not pend:
        return f'**Progresso:** {COMPLETO} 100% ({_n(trad)} textos em {len(arqs)} arquivo(s)).'
    falta = sum(1 for a in arqs if contagem[a][1])
    return (f'**Progresso:** {_pct(trad, trad + pend)} ({_n(trad)} de {_n(trad + pend)} textos); '
            f'{_n(pend)} pendentes em {falta} de {len(arqs)} arquivo(s).')


def _mapa(contagem, area, areas, hoje, nota, partes, nome_parte):
    md = [MAPA_INICIO, '# Mapa por arquivo', '',
          f'Gerado por `python extrator/lotes.py estado` em {hoje}; não edite à mão. Cada área com pendências '
          f'lista os arquivos que faltam, os maiores primeiro: {COMPLETO} completo · {PARCIAL} parcial (com a % '
          f'traduzida) · {NADA} não iniciado. "Pendentes" conta textos sem PT. As áreas completas só aparecem na '
          'tabela de [Progresso](#progresso).']
    if nota:
        md += ['', nota]
    for a in sorted(areas):
        arqs = sorted(arq for arq in contagem if area(arq) == a)
        faltam = [x for x in arqs if contagem[x][1]]
        if not faltam:
            continue
        c = areas[a]
        md += ['', f"## {a}", '',
               f"{_pct(c['trad'], c['trad'] + c['pend'])} traduzido · {_n(c['pend'])} pendentes · "
               f"{len(faltam)} arquivo(s) faltando ({c[PARCIAL]} {PARCIAL}, {c[NADA]} {NADA}) e {c[COMPLETO]} "
               f"{COMPLETO} completo(s).", '']
        faltam.sort(key=lambda x: (etiqueta(*contagem[x]) == PARCIAL, -contagem[x][1], x))
        md += ['| | Arquivo | % | Pendentes | Total |', '|---|---|---:|---:|---:|']
        for x in faltam:
            trad, pend = contagem[x]
            md.append(f'| {etiqueta(trad, pend)} | `{x}` | {_pct(trad, trad + pend)} | {_n(pend)} | {_n(trad + pend)} |')
        for x in (x for x in faltam if partes and len(partes.get(x, ())) > 1):
            ps = sorted(((p, tp) for p, tp in partes[x].items() if tp[1]), key=lambda i: (-i[1][1], i[0]))
            md += ['', f'<details><summary><code>{x}</code>: {len(ps)} {nome_parte}(s) com pendências</summary>', '',
                   f'| | {nome_parte.capitalize()} | % | Pendentes | Total |', '|---|---|---:|---:|---:|']
            md += [f'| {etiqueta(*tp)} | `{p}` | {_pct(tp[0], sum(tp))} | {_n(tp[1])} | {_n(sum(tp))} |' for p, tp in ps]
            md += ['', '</details>']
    if not any(contagem[x][1] for x in contagem):
        md += ['', f'{COMPLETO} Todos os {len(contagem)} arquivos completos.']
    return md + [MAPA_FIM]


def gerar(raiz, contagem, area, titulo, nota='', partes=None, nome_parte='parte'):
    """contagem: {arquivo de textos/: (traduzidos, pendentes)}; area(arquivo) -> nome da área.
    partes (opcional): {arquivo: {parte: (traduzidos, pendentes)}}, listadas abaixo dos arquivos que faltam
    (no PGR, as tabelas do jogo dentro de cada arquivo). Regrava os blocos gerados do ROADMAP.md, a % dos
    README.md e devolve as linhas do resumo. `titulo` fica no cabeçalho de um ROADMAP.md criado do zero."""
    hoje = datetime.date.today().isoformat()
    areas, total = _somar(contagem, area)
    resumo = _resumo(areas, total)
    caminho = os.path.join(raiz, 'ROADMAP.md')
    texto = _ler(caminho, 'utf-8') if os.path.exists(caminho) else f'# Roadmap — tradução PT-BR de {titulo}\n\n'

    bloco = '\n'.join([INICIO, '## Progresso', '',
                       f'Atualizado em {hoje} por `python extrator/lotes.py estado`. O que falta, arquivo por '
                       'arquivo, no [mapa](#mapa-por-arquivo) no fim deste documento.', ''] + resumo + [FIM])
    texto = _trocar_bloco(texto, INICIO, FIM, bloco, 'topo')
    texto = ETAPA.sub(lambda m: m.group(1) + progresso_etapa(contagem, m.group(2)) + m.group(4), texto)
    mapa = '\n'.join(_mapa(contagem, area, areas, hoje, nota, partes, nome_parte))
    texto = _trocar_bloco(texto, MAPA_INICIO, MAPA_FIM, mapa, 'fim')
    with open(caminho, 'w', encoding='utf-8', newline='\n') as f:
        f.write(texto)

    _atualizar_readmes(raiz, total)
    return resumo


def _trocar_bloco(texto, inicio, fim, bloco, onde):
    if inicio in texto and fim in texto:
        return re.sub(re.escape(inicio) + r'.*?' + re.escape(fim), lambda m: bloco, texto, flags=re.S)
    if onde == 'fim':
        return texto.rstrip('\n') + '\n\n---\n\n' + bloco + '\n'
    m = re.search(r'^## ', texto, flags=re.M)   # primeira vez: antes do primeiro título de seção (##)
    pos = m.start() if m else len(texto)
    return texto[:pos] + bloco + '\n\n' + texto[pos:]


def _atualizar_readmes(raiz, total):
    """Põe a % traduzida no README.md do jogo (bloco entre PROGRESSO_INICIO e PROGRESSO_FIM, criado abaixo do
    título se faltar) e na linha do jogo no README.md da raiz (célula com o marcador `<!-- progresso:<Pasta> -->`).
    Os links são relativos; o release.py troca por endereços do GitHub ao montar os ZIPs."""
    tot = total['trad'] + total['pend']
    pct = _pct(total['trad'], tot)
    caminho = os.path.join(raiz, 'README.md')
    if os.path.exists(caminho):
        texto = _ler(caminho, encoding='utf-8-sig')
        bloco = (f"{PROGRESSO_INICIO}\n**Progresso: {pct} dos textos do jogo traduzidos** ({_n(total['trad'])} de "
                 f"{_n(tot)}). Etapas no [roadmap](ROADMAP.md); o que falta, arquivo por arquivo, no "
                 f"[mapa do progresso]({ANCORA_MAPA}).\n{PROGRESSO_FIM}")
        if PROGRESSO_INICIO in texto and PROGRESSO_FIM in texto:
            texto = re.sub(re.escape(PROGRESSO_INICIO) + r'.*?' + re.escape(PROGRESSO_FIM), lambda m: bloco, texto,
                           flags=re.S)
        else:   # primeira vez: logo depois do título
            m = re.search(r'^# .*\n', texto, flags=re.M)
            pos = m.end() if m else 0
            texto = texto[:pos] + '\n' + bloco + '\n' + texto[pos:]
        with open(caminho, 'w', encoding='utf-8', newline='\n') as f:
            f.write(texto)

    caminho = os.path.join(os.path.dirname(raiz), 'README.md')
    marca = f'<!-- progresso:{os.path.basename(raiz)} -->'
    if os.path.exists(caminho):
        texto = _ler(caminho, encoding='utf-8')
        novo = re.sub(r'\|[^|\n]*' + re.escape(marca), lambda m: f'| {pct} {marca}', texto)
        if novo != texto:
            with open(caminho, 'w', encoding='utf-8', newline='\n') as f:
                f.write(novo)


def _ler(caminho, encoding):
    with open(caminho, encoding=encoding) as f:
        return f.read()
