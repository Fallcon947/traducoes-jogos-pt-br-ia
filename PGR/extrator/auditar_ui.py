"""Auditoria dos textos embutidos nos prefabs de interface (componentes Text, campo m_Text).

Uso:  python auditar_ui.py "<pasta do jogo>" <saída>

Só lê a pasta do jogo. Compara o bundle instalado com o original guardado pelo launcher
(.PGR_PTBR_Backup_v4.9/original) e grava <saída>/auditoria_ui.json:
  {bundle: {"prefabs": [...], "textos": [[original, instalado], ...]}}
Muitos textos de prefab são marcadores trocados em tempo de execução por textos das tabelas;
os que aparecem na tela sem passar por tabela (rótulos fixos, botões) só se traduzem no prefab.

No fim, compara com textos/ e avisa das telas que o jogo usa e estão fora do mapa: rode depois de cada
atualização do jogo. Com --gravar-alvos, elas entram em traducao/alvos.json; rode então atualizar.py --gravar.
Só conta a cópia em uso de cada bundle (document/ com o SHA-1 do índice, ou nossa; senão, a de resource/).
"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import UnityPy
from bundle_pgr import CHAVE_UNITYCN  # noqa: F401
from prefiltro import tem_assinatura
import textos as T

BACKUP = '.PGR_PTBR_Backup_v4.9'


def ler_textos(caminho):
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
    prefabs, inst = ler_textos(p)
    if not inst:
        return rel, None
    bk = os.path.join(jogo, BACKUP, 'original', rel)
    orig = ler_textos(bk)[1] if os.path.exists(bk) else inst
    return rel, {'prefabs': prefabs, 'trocado': os.path.exists(bk),
                 'textos': [[orig.get(k, v), v] for k, v in inst.items()]}


def em_uso(jogo, rels):
    """Dos caminhos dados, só a cópia que o jogo usa de cada bundle."""
    import hashlib
    from aplicar import PREF, sha1_do_indice, hashes_nossos, original
    man = json.load(open(os.path.join(T.RAIZ, 'manifest.json'), encoding='utf-8'))
    idx = sha1_do_indice(jogo); nossos = hashes_nossos(jogo, man); todos = set(rels); fora = set()
    for r in rels:
        doc = r[len(PREF):]; res = r.replace('/document/', '/resource/')
        if not doc.startswith('document/') or res not in todos:
            continue
        try:
            vale = hashlib.sha1(original(jogo, r, nossos)).hexdigest() == idx.get(doc)
        except (FileNotFoundError, RuntimeError):
            vale = False
        fora.add(res if vale else r)
    return [r for r in rels if r not in fora]


def fora_do_mapa(res):
    """{bundle: [textos]} das telas lidas com texto exibido que não têm container em textos/."""
    from aplicar import PREF
    mapa = {k[len(T.PREFAB):] for _, k, _ in T.todos() if k.startswith(T.PREFAB)}
    r = {}
    for rel, d in res.items():
        ens = sorted({en for en, _ in d['textos'] if T.eh_texto(en) and not re.search(r'[\u3040-\u9fff]', en)})
        if ens and rel[len(PREF):] not in mapa:
            r[rel[len(PREF):]] = ens
    return r


def main():
    import multiprocessing as mp
    jogo, saida = sys.argv[1], sys.argv[2]
    sa = os.path.join(jogo, 'PGR_Data', 'StreamingAssets')
    res = {}; rels = []
    for raiz in ('resource', 'document'):
        d = os.path.join(sa, raiz, 'matrix')
        rels += [os.path.relpath(os.path.join(d, n), jogo).replace(os.sep, '/') for n in os.listdir(d) if n.endswith('.uab')]
    rels = em_uso(jogo, rels)
    with mp.Pool(max(2, os.cpu_count() - 2)) as pool:
        for n, (rel, r) in enumerate(pool.imap_unordered(_ler, [(jogo, x) for x in rels], chunksize=16)):
            if r:
                res[rel] = r
            if n % 2000 == 0:
                print(n, '/', len(rels), 'bundles de UI', len(res), flush=True)
    os.makedirs(saida, exist_ok=True)
    json.dump(res, open(os.path.join(saida, 'auditoria_ui.json'), 'w', encoding='utf-8'), ensure_ascii=False)
    print('bundles de UI:', len(res))
    fora = fora_do_mapa(res)
    print('telas em uso fora do mapa de textos/:', len(fora), '| textos:', sum(map(len, fora.values())))
    for b, ens in sorted(fora.items(), key=lambda x: -len(x[1]))[:20]:
        print('  ', b, len(ens), ens[:4])
    if fora and '--gravar-alvos' in sys.argv:
        a = T.alvos(); a['prefabs'] = sorted(set(a['prefabs']) | set(fora))
        json.dump(a, open(os.path.join(T.TRADUCAO, 'alvos.json'), 'w', encoding='utf-8', newline='\n'), ensure_ascii=False, indent=1)
        print('gravadas em traducao/alvos.json; rode atualizar.py --gravar')


if __name__ == '__main__':
    main()
