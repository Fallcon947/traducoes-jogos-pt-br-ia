"""Auditoria dos textos embutidos nos prefabs de interface (componentes Text, campo m_Text).

Uso:  python auditar_ui.py "<pasta do jogo>" <saída>

Só lê a pasta do jogo. Compara o bundle instalado com o original guardado pelo launcher
(.PGR_PTBR_Backup_v4.9/original) e grava <saída>/auditoria_ui.json:
  {bundle: {"prefabs": [...], "textos": [[original, instalado], ...]}}
Muitos textos de prefab são marcadores trocados em tempo de execução por textos das tabelas;
os que aparecem na tela sem passar por tabela (rótulos fixos, botões) só se traduzem no prefab.
"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import UnityPy
from bundle_pgr import CHAVE_UNITYCN  # noqa: F401
from prefiltro import tem_assinatura

BACKUP = '.PGR_PTBR_Backup_v4.9'


def textos(caminho):
    raw = open(caminho, 'rb').read()
    o = raw.find(b'UnityFS\0')
    if o < 0:
        return None, None
    try:
        env = UnityPy.load(raw[o:])
    except Exception:
        return None, None
    prefabs = [c for c in env.container if c.startswith('assets/product/ui/') and c.endswith('.prefab')]
    if not prefabs:
        return None, None
    r = {}
    for obj in env.objects:
        if obj.type.name != 'MonoBehaviour':
            continue
        try:
            t = obj.read_typetree()
        except Exception:
            continue
        v = t.get('m_Text')
        if isinstance(v, str) and v.strip():
            r[obj.path_id] = v
    return prefabs, r


def _ler(args):
    jogo, rel = args
    p = os.path.join(jogo, rel)
    if not tem_assinatura(p, (b'assets/product/ui/',)):
        return rel, None
    prefabs, inst = textos(p)
    if not inst:
        return rel, None
    bk = os.path.join(jogo, BACKUP, 'original', rel)
    orig = textos(bk)[1] if os.path.exists(bk) else inst
    return rel, {'prefabs': prefabs, 'trocado': os.path.exists(bk),
                 'textos': [[orig.get(k, v), v] for k, v in inst.items()]}


def main():
    import multiprocessing as mp
    jogo, saida = sys.argv[1], sys.argv[2]
    sa = os.path.join(jogo, 'PGR_Data', 'StreamingAssets')
    res = {}; rels = []
    for raiz in ('resource', 'document'):
        d = os.path.join(sa, raiz, 'matrix')
        rels += [os.path.relpath(os.path.join(d, n), jogo).replace(os.sep, '/') for n in os.listdir(d) if n.endswith('.uab')]
    with mp.Pool(max(2, os.cpu_count() - 2)) as pool:
        for n, (rel, r) in enumerate(pool.imap_unordered(_ler, [(jogo, x) for x in rels], chunksize=16)):
            if r:
                res[rel] = r
            if n % 2000 == 0:
                print(n, '/', len(rels), 'bundles de UI', len(res), flush=True)
    os.makedirs(saida, exist_ok=True)
    json.dump(res, open(os.path.join(saida, 'auditoria_ui.json'), 'w', encoding='utf-8'), ensure_ascii=False)
    print('bundles de UI:', len(res))


if __name__ == '__main__':
    main()
