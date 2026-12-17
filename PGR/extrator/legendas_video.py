"""Extrai para textos/videos/ as legendas em inglês gravadas dentro dos vídeos (.usm) do jogo.

Uso:
  python extrator/legendas_video.py "<pasta do jogo>"            # mostra o que mudou, não grava
  python extrator/legendas_video.py "<pasta do jogo>" --gravar   # grava textos/videos/legendas.json

Os vídeos CRI (.usm) trazem as legendas em blocos @SBT, uma trilha por idioma (0 japonês, 1 chinês simplificado,
2 inglês, 3 chinês tradicional, 4 coreano). Cada fala tem início e duração em quadros (taxa no próprio bloco).
O nome do arquivo no disco é um hash; o matrixmanifest diz qual vídeo ele é (External/Video/<nome>.usm), e
client/video/*videoconfig (extracao/) dá o Id e o título.

Formato em textos/videos/legendas.json: container "video:External/Video/<nome>.usm", com "_nome" (Id e título)
e uma linha por fala ("0", "1"...), com "_tempo" ("início-fim" em segundos) e "Text": [EN, PT].
Ao regravar, o PT de uma fala segue a fala com o mesmo EN no mesmo vídeo; fala com EN novo fica pendente.
Só a extração existe por enquanto: o aplicar.py não grava estas legendas no jogo.
Só lê a pasta do jogo; nunca grava nela. Lê todos os vídeos (cerca de 25 GB): leva alguns minutos.
"""
import csv, collections, json, mmap, os, struct, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import textos as T
from aplicar import PREF, NUCLEOS

INGLES = 2
SAIDA = 'videos/legendas.json'
PREFIXO = T.VIDEO


def legendas(caminho, idioma=INGLES):
    """[(início_s, fim_s, texto)] da trilha de legenda do idioma num .usm (vazio se não houver)."""
    r = []
    with open(caminho, 'rb') as fh:
        if os.fstat(fh.fileno()).st_size == 0:
            return r
        d = mmap.mmap(fh.fileno(), 0, access=mmap.ACCESS_READ)
        try:
            p = d.find(b'@SBT')
            while p >= 0:
                tam = struct.unpack_from('>I', d, p + 4)[0]; desloc = d[p + 9]
                enchimento = struct.unpack_from('>H', d, p + 10)[0]; tipo = d[p + 15] & 3
                dados = d[p + 8 + desloc:p + 8 + tam - enchimento]
                if tipo == 0 and len(dados) >= 20:
                    lg, taxa, ini, dur, n = struct.unpack_from('<5I', dados, 0)
                    if lg == idioma and taxa:
                        texto = dados[20:20 + n].rstrip(b'\0').decode('utf-8', 'replace')
                        r.append((round(ini / taxa, 3), round((ini + dur) / taxa, 3), texto))
                p = d.find(b'@SBT', p + 8 + tam)
        finally:
            d.close()
    return r


def _ler(args):
    caminho, rel = args
    try:
        return rel, legendas(caminho), None
    except Exception as e:                   # arquivo truncado ou em uso: avisa e segue
        return rel, [], repr(e)[:200]


def videos_do_manifesto(jogo):
    """{arquivo .usm (hash): [External/Video/<nome>.usm]} pelo matrixmanifest (document tem prioridade)."""
    import msgpack
    from bundle_pgr import abrir
    r = {}
    for pasta in ('resource/matrix', 'document/matrix'):
        d = os.path.join(jogo, PREF + pasta)
        for n in (os.listdir(d) if os.path.isdir(d) else []):
            if '.' in n or n in ('index', 'InPkgIndex'):
                continue
            try:
                obj = dict(abrir(open(os.path.join(d, n), 'rb').read()).container.items()).get(
                    'assets/temp/matrix/matrixmanifest.bytes')
            except Exception:
                continue
            if obj is None:
                continue
            m = msgpack.unpackb(obj.read().m_Script.encode('utf-8', 'surrogateescape'), raw=True, strict_map_key=False)
            nomes = m[0]
            for asset, bs in zip(m[1], m[4]):
                a = asset.decode()
                if a.lower().endswith('.usm'):
                    for b in bs or []:
                        if b < len(nomes):
                            r.setdefault(nomes[b].decode(), set()).add(a)
    return {k: sorted(v) for k, v in r.items()}


def titulos():
    """{External/Video/<nome>.usm: "Id Título"} das tabelas de vídeo extraídas."""
    r = {}
    for nome in ('videoconfig', 'bigworldvideoconfig', 'concertvideoconfig'):
        p = os.path.join(T.EXTRACAO, 'client', 'video', nome + '.csv')
        if not os.path.exists(p):
            continue
        for l in csv.DictReader(open(p, encoding='utf-8-sig')):
            for col in ('VideoUrlPc', 'VideoUrl'):
                if l.get(col):
                    r.setdefault(l[col], f"{l.get('Id', '')} {l.get('Title', '')}".strip())
    return r


def main():
    jogo = sys.argv[1]; gravar = '--gravar' in sys.argv
    sa = os.path.join(jogo, PREF.rstrip('/'))
    arqs = {}                                # nome do arquivo -> caminho (document tem prioridade)
    for pasta in ('resource/matrix', 'document/matrix'):
        d = os.path.join(sa, pasta)
        for n in (os.listdir(d) if os.path.isdir(d) else []):
            if n.lower().endswith('.usm'):
                arqs[n] = os.path.join(d, n)
    print('vídeos:', len(arqs), flush=True)
    quais = videos_do_manifesto(jogo); tit = titulos()
    import multiprocessing as mp
    achados = {}; erros = []
    with mp.Pool(NUCLEOS) as pool:
        for k, (rel, subs, erro) in enumerate(pool.imap_unordered(_ler, [(c, n) for n, c in arqs.items()]), 1):
            if erro:
                erros.append((rel, erro))
            elif subs:
                achados[rel] = subs
            if k % 100 == 0:
                print(f'  {k}/{len(arqs)}', flush=True)
    if erros:
        print('vídeos ilegíveis:', len(erros), erros[:3])
    novo = {}
    for rel, subs in achados.items():
        for video in quais.get(rel, ['sem-nome/' + rel]):
            chave = PREFIXO + video
            cont = {'_nome': tit.get(video, os.path.basename(video))}
            for i, (ini, fim, txt) in enumerate(subs):
                cont[str(i)] = {'_tempo': f'{ini:.2f}-{fim:.2f}', 'Text': [txt, None]}
            novo[chave] = cont
    caminho = os.path.join(T.TEXTOS, SAIDA)
    antigo = T.ler(caminho) if os.path.exists(caminho) else {}
    cont = collections.Counter()
    for chave, c in novo.items():
        pt = {v['Text'][0]: v['Text'][1] for k, v in antigo.get(chave, {}).items()
              if not k.startswith('_') and v['Text'][1] is not None}
        for k, v in c.items():
            if k.startswith('_'):
                continue
            v['Text'][1] = pt.get(v['Text'][0])
            cont['falas'] += 1; cont['já traduzidas' if v['Text'][1] is not None else 'pendentes'] += 1
    cont['vídeos com legenda'] = len(novo); cont['vídeos que saíram'] = len(set(antigo) - set(novo))
    print(dict(cont))
    if not gravar:
        print('Diagnóstico concluído (use --gravar).'); return
    ordem = lambda kv: (kv[1].get('_nome', ''), kv[0])
    T.gravar(caminho, dict(sorted(novo.items(), key=ordem)))
    print('gravado:', os.path.relpath(caminho, T.RAIZ))


if __name__ == '__main__':
    main()
