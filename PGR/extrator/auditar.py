"""Auditoria do que está e do que não está traduzido no jogo instalado.

Uso:  python auditar.py "<pasta do jogo>" <saída>

Só lê a pasta do jogo. Para cada bundle de StreamingAssets (document tem prioridade sobre resource):
  - "instalado": as tabelas como o jogo as carrega hoje (com a tradução aplicada);
  - "original": as mesmas tabelas antes da tradução (cópia do launcher em .PGR_PTBR_Backup_v4.9/original,
    ou o próprio arquivo, se o launcher não o trocou).
Grava <saída>/auditoria.json com, por tabela e coluna de texto: total de células de texto,
quantas mudaram (traduzidas) e exemplos das que continuam em inglês.
"""
import collections, csv, glob, io, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import UnityPy
from bundle_pgr import CHAVE_UNITYCN  # noqa: F401
from extrair_textos import decode_text
from prefiltro import tem_assinatura

csv.field_size_limit(1 << 30)
BACKUP = '.PGR_PTBR_Backup_v4.9'
RE_PALAVRA = re.compile(r'[A-Za-z]{2,}')
RE_CODIGO = re.compile(r'[_/\\]|^[A-Z0-9]+$|^[a-z]+[A-Z]|\.(png|prefab|asset|mat|anim|wav|mp4)$|^Assets', re.I)


def tabelas(caminho):
    raw = open(caminho, 'rb').read()
    o = raw.find(b'UnityFS\0')
    if o < 0:
        return {}
    try:
        env = UnityPy.load(raw[o:])
    except Exception:
        return {}
    r = {}
    for c, obj in env.container.items():
        if obj.type.name != 'TextAsset' or not c.endswith('.tab.bytes'):
            continue
        try:
            buf = obj.read().m_Script.encode('utf-8', 'surrogateescape')
            _, b, t = decode_text(c, buf)
        except Exception:
            continue
        if t == 'tabela_csv':
            r[c] = list(csv.reader(io.StringIO(b.decode('utf-8-sig'))))
    return r


def eh_texto(v):
    """Célula com texto para o jogador (não id, caminho, número ou chave)."""
    if not v or not RE_PALAVRA.search(v):
        return False
    if ' ' not in v.strip():
        # palavra única: aceita se parece palavra (Shard, Collapse), não código
        return bool(re.fullmatch(r"[A-Z][a-z]+[!?.]?|[A-Z][a-z]+-[a-z]+", v)) and not RE_CODIGO.search(v)
    return not v.startswith('Assets/')


def comparar(inst, orig):
    """Por coluna: células de texto, quantas mudaram em relação ao original e exemplos sem tradução."""
    if not orig or not inst or orig[0] != inst[0]:
        return {}
    cab = orig[0]; cols = collections.defaultdict(lambda: {'texto': 0, 'traduzidas': 0, 'exemplos': []})
    ii = {r[0]: r for r in inst[1:] if r}
    for ro in orig[1:]:
        ri = ii.get(ro[0] if ro else None)
        if not ri:
            continue
        for j, v in enumerate(ro):
            if j >= len(ri) or j >= len(cab) or not eh_texto(v):
                continue
            d = cols[cab[j]]; d['texto'] += 1
            if ri[j] != v:
                d['traduzidas'] += 1
            elif len(d['exemplos']) < 3:
                d['exemplos'].append(v[:120])
    return dict(cols)


def _ler(args):
    jogo, rel = args
    p = os.path.join(jogo, rel)
    if not tem_assinatura(p, (b'assets/temp/bytes/',)):
        return rel, None
    inst = tabelas(p)
    if not inst:
        return rel, None
    bk = os.path.join(jogo, BACKUP, 'original', rel)
    orig = tabelas(bk) if os.path.exists(bk) else None
    return rel, {c: comparar(rows, (orig or {}).get(c, rows)) for c, rows in inst.items()}


def main():
    import multiprocessing as mp
    jogo, saida = sys.argv[1], sys.argv[2]
    sa = os.path.join(jogo, 'PGR_Data', 'StreamingAssets')
    efetivo = {}   # cpath -> (estatísticas por coluna, bundle)
    for raiz in ('resource', 'document'):          # document por último = prioridade
        d = os.path.join(sa, raiz, 'matrix')
        rels = [os.path.relpath(os.path.join(d, n), jogo).replace(os.sep, '/') for n in os.listdir(d) if n.endswith('.uab')]
        with mp.Pool(max(2, os.cpu_count() - 2)) as pool:
            for n, (rel, r) in enumerate(pool.imap_unordered(_ler, [(jogo, x) for x in rels], chunksize=16)):
                if r:
                    for c, cols in r.items():
                        if raiz == 'document' or c not in efetivo:
                            efetivo[c] = (cols, rel)
                if n % 2000 == 0:
                    print(raiz, n, '/', len(rels), 'tabelas', len(efetivo), flush=True)
    res = {c: {'bundle': b, 'colunas': cols} for c, (cols, b) in efetivo.items() if cols}
    os.makedirs(saida, exist_ok=True)
    json.dump(res, open(os.path.join(saida, 'auditoria.json'), 'w', encoding='utf-8'), ensure_ascii=False)
    print('tabelas com texto:', len(res))


if __name__ == '__main__':
    main()
