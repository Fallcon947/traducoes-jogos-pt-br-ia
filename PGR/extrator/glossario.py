"""Glossário estruturado, gerado da tabela da seção 2 do TRANSLATION_GUIDE.md.

Uso:  python glossario.py            # regenera glossario.json na raiz e imprime a contagem
Como módulo:
    g = carregar()                    # lista de {termo, traducao, genero, variantes, padrao}
    termos_em(texto_en, g)            # só os termos presentes no texto (para injetar num lote)
    formatar(termos)                  # linhas compactas "EN = PT (gênero)"
"""
import json, os, re, sys

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def _carregar_comum():
    """common/glossario.py (mesmo nome deste módulo: carregado pelo caminho)."""
    import importlib.util
    spec = importlib.util.spec_from_file_location('common_glossario', os.path.join(os.path.dirname(RAIZ), 'common', 'glossario.py'))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


_comum = _carregar_comum()   # compilar, termos_em, formatar
ARQ = os.path.join(RAIZ, 'glossario.json')

# termos que não estão na tabela, mas aparecem nas regras do AGENTS.md / guia
EXTRAS = [
    ('Omniframe', 'Omniframe', None, ''),
    ('Gray Raven', 'Gray Raven', 'f', 'esquadrão: "a Gray Raven", "o esquadrão Gray Raven"'),
    ('Strike Hawk', 'Strike Hawk', 'f', 'esquadrão'),
    ('Cerberus', 'Cerberus', 'm', 'esquadrão'),
    ('Babylonia', 'Babylonia', 'f', 'estação orbital: "a Babylonia"'),
]


def _limpar(s):
    return re.sub(r'\s+', ' ', s.replace('*', '').strip())


def gerar():
    linhas = open(os.path.join(RAIZ, 'TRANSLATION_GUIDE.md'), encoding='utf-8').read().split('\n')
    try:
        ini = next(i for i, l in enumerate(linhas) if l.startswith('## 2.'))
    except StopIteration:
        sys.exit('seção 2 do guia não encontrada')
    g = []
    for l in linhas[ini + 1:]:
        if l.startswith('## '):
            break
        if not l.startswith('|') or l.startswith('|---') or 'Inglês' in l:
            continue
        c = [_limpar(x) for x in l.strip().strip('|').split('|')]
        if len(c) < 3:
            continue
        en, pt, var = c[0], c[1], c[2]
        nota = ''
        m = re.search(r'\(([^)]*)\)', en)
        if m:
            nota = m.group(1); en = en[:m.start()].strip()
        gen = None
        m = re.search(r'\((o|a)\)', pt)
        if m:
            gen = 'm' if m.group(1) == 'o' else 'f'
        m = re.search(r'\(([^)]*)\)', pt)
        if m and m.group(1) not in ('o', 'a'):
            nota = (nota + '; ' if nota else '') + m.group(1)
        pt = re.sub(r'\s*\([^)]*\)', '', pt).strip()
        variantes = [] if var in ('—', '-', '') else [v.strip(' "') for v in var.split(',')]
        # "A / B" -> um termo por forma
        ens = [e.strip() for e in en.split('/')]
        pts = [p.strip() for p in pt.split('/')]
        if len(ens) == len(pts) and len(ens) > 1:
            for e, p in zip(ens, pts):
                g.append(dict(termo=e, traducao=p, genero=gen, notas=nota, variantes=variantes))
        else:
            for e in ens:
                g.append(dict(termo=e, traducao=pt, genero=gen, notas=nota, variantes=variantes))
    for e, p, gen, nota in EXTRAS:
        if not any(x['termo'] == e for x in g):
            g.append(dict(termo=e, traducao=p, genero=gen, notas=nota, variantes=[]))
    json.dump(g, open(ARQ, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    return g


def carregar():
    if not os.path.exists(ARQ) or os.path.getmtime(ARQ) < os.path.getmtime(os.path.join(RAIZ, 'TRANSLATION_GUIDE.md')):
        g = gerar()
    else:
        g = json.load(open(ARQ, encoding='utf-8'))
    return _comum.compilar(g)


termos_em = _comum.termos_em
formatar = _comum.formatar


if __name__ == '__main__':
    g = gerar()
    print('termos no glossario.json:', len(g))
