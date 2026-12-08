"""Mapa do progresso da tradução, igual para todos os jogos.

`gerar` recebe a contagem de textos por arquivo de `textos/` e:
  - grava `<Jogo>/STATUS.md`: totais, tabela por área e a lista de arquivos com a etiqueta de cada um
    (✅ completo, 🔄 parcial com %, ⬜ não iniciado), os que faltam primeiro;
  - atualiza o bloco "Progresso" do `<Jogo>/ROADMAP.md`, entre os marcadores abaixo (cria o bloco se faltar).

As etiquetas ficam no STATUS.md, não no nome dos arquivos: os caminhos de `textos/` são chaves usadas pelo
extrator, pelos lotes e pelo montador. Quem chama é `python extrator/lotes.py estado`; não edite o STATUS.md
nem o bloco à mão.
"""
import collections
import datetime
import os
import re

INICIO = '<!-- estado:inicio (gerado por lotes.py estado; não edite à mão) -->'
FIM = '<!-- estado:fim -->'
PROGRESSO_INICIO = '<!-- progresso:inicio (gerado por lotes.py estado) -->'
PROGRESSO_FIM = '<!-- progresso:fim -->'
COMPLETO, PARCIAL, NADA = '✅', '🔄', '⬜'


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


def gerar(raiz, contagem, area, titulo, nota='', partes=None, nome_parte='parte'):
    """contagem: {arquivo de textos/: (traduzidos, pendentes)}; area(arquivo) -> nome da área.
    partes (opcional): {arquivo: {parte: (traduzidos, pendentes)}}, listadas abaixo dos arquivos que faltam
    (no PGR, as tabelas do jogo dentro de cada arquivo). Grava STATUS.md, atualiza o ROADMAP.md e devolve as
    linhas do resumo."""
    hoje = datetime.date.today().isoformat()
    areas, total = _somar(contagem, area)
    resumo = _resumo(areas, total)

    md = [f'# Estado da tradução — {titulo}', '',
          f'Gerado por `python extrator/lotes.py estado` em {hoje}. Não edite à mão: rode o comando de novo depois '
          'de importar lotes.', '',
          f'Etiquetas: {COMPLETO} completo · {PARCIAL} parcial (com a % traduzida) · {NADA} não iniciado. '
          'A coluna "Pendentes" conta textos sem PT.']
    if nota:
        md += ['', nota]
    md += ['', '## Resumo', ''] + resumo
    for a in sorted(areas):
        arqs = sorted((arq for arq in contagem if area(arq) == a))
        faltam = [x for x in arqs if contagem[x][1]]
        prontos = [x for x in arqs if not contagem[x][1]]
        md += ['', f'## {a}', '']
        if faltam:
            faltam.sort(key=lambda x: (etiqueta(*contagem[x]) == PARCIAL, -contagem[x][1], x))
            md += ['| | Arquivo | % | Pendentes | Total |', '|---|---|---:|---:|---:|']
            for x in faltam:
                trad, pend = contagem[x]
                md.append(f'| {etiqueta(trad, pend)} | `{x}` | {_pct(trad, trad + pend)} | {_n(pend)} | {_n(trad + pend)} |')
            detalhe = [x for x in faltam if partes and len(partes.get(x, ())) > 1]
            for x in detalhe:
                ps = sorted(((p, tp) for p, tp in partes[x].items() if tp[1]), key=lambda i: (-i[1][1], i[0]))
                md += ['', f'<details><summary><code>{x}</code>: {len(ps)} {nome_parte}(s) com pendências</summary>', '',
                       f'| | {nome_parte.capitalize()} | % | Pendentes | Total |', '|---|---|---:|---:|---:|']
                md += [f'| {etiqueta(*tp)} | `{p}` | {_pct(tp[0], sum(tp))} | {_n(tp[1])} | {_n(sum(tp))} |' for p, tp in ps]
                md += ['', '</details>']
        else:
            md.append(f'Todos os {len(arqs)} arquivos completos.')
        if prontos and faltam:
            md += ['', f'<details><summary>{COMPLETO} {len(prontos)} arquivo(s) completo(s)</summary>', '']
            md += [f'- `{x}` ({_n(contagem[x][0])})' for x in prontos]
            md += ['', '</details>']
    with open(os.path.join(raiz, 'STATUS.md'), 'w', encoding='utf-8', newline='\n') as f:
        f.write('\n'.join(md) + '\n')

    _atualizar_roadmap(os.path.join(raiz, 'ROADMAP.md'), resumo, hoje)
    _atualizar_readmes(raiz, total)
    return resumo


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
                 f"[mapa do progresso](STATUS.md).\n{PROGRESSO_FIM}")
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


def _atualizar_roadmap(caminho, resumo, hoje):
    if not os.path.exists(caminho):
        return
    texto = _ler(caminho, encoding='utf-8')
    bloco = '\n'.join([INICIO, '## Progresso', '',
                       f'Atualizado em {hoje} por `python extrator/lotes.py estado`. Mapa por arquivo, com as '
                       f'etiquetas {COMPLETO} {PARCIAL} {NADA}, em [`STATUS.md`](STATUS.md).', ''] + resumo + [FIM])
    if INICIO in texto and FIM in texto:
        texto = re.sub(re.escape(INICIO) + r'.*?' + re.escape(FIM), lambda m: bloco, texto, flags=re.S)
    else:   # primeira vez: antes do primeiro título de seção (##)
        m = re.search(r'^## ', texto, flags=re.M)
        pos = m.start() if m else len(texto)
        texto = texto[:pos] + bloco + '\n\n' + texto[pos:]
    with open(caminho, 'w', encoding='utf-8', newline='\n') as f:
        f.write(texto)


def _ler(caminho, encoding):
    with open(caminho, encoding=encoding) as f:
        return f.read()
