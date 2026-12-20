"""Extrator de textos (TextAssets) do Punishing: Gray Raven (Steam/Global).

Só lê a pasta do jogo; nada é alterado nela.
Uso: python extrair_textos.py <StreamingAssets> <pasta_saida> [--todos] [--dry]
     python extrair_textos.py <pasta_do_pacote> <pasta_saida> --manifesto --todos
  --todos  também varre bundles sem criptografia UnityCN (mais lento)
  --dry    só conta, não grava
Roda em paralelo (todos os núcleos menos 2). Se um arquivo existe em resource e document, vale o de document.

Camadas tratadas (lógica estudada no pacote público pgr-assets 3.1.5):
  1. bundle: 32 bytes de cabeçalho 'HARUINKUROGAME' + UnityFS com UnityCN
  2. texto: assinatura RSA de 128 bytes no início dos arquivos não UTF-8
  3. .lua: cifra XOR com rotação de bits
  4. tabelas binárias (temp/bytes) -> CSV UTF-8 com BOM (abre direto no Excel)
"""
import os, sys, io, struct, json, collections
import UnityPy

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from tabela_binaria import Tabela
import bundle_pgr  # noqa: F401  (define a chave UnityCN)

XKEY = bytes([
    103, 40, 227, 236, 173, 175, 148, 243, 66, 252, 58, 22, 68, 192, 159, 15, 187, 15, 15, 29, 209, 209, 212, 66,
    104, 16, 252, 194, 227, 14, 116, 112, 196, 221, 5, 1, 4, 173, 165, 69, 45, 193, 95, 10, 67, 38, 167, 239, 96,
    184, 133, 75, 152, 196, 36, 121, 251, 7, 73, 82, 219, 25, 118, 70, 153, 232, 120, 120, 147, 10, 88, 106, 214,
    187, 216, 49, 224, 57, 1, 233, 110, 40, 65, 85, 246, 197, 4, 20, 56, 74, 245, 41, 63, 169, 188, 104, 89, 49,
    115, 254, 100, 77, 79, 11, 148, 242, 95, 88, 241, 111, 48, 130, 169, 200, 224, 135, 121, 161, 72, 84, 5, 100,
    135, 70, 141, 94, 244, 114, 58, 28, 87, 181, 205, 221, 154, 184, 197, 98, 210, 202, 252, 124, 144, 9, 112, 163,
    24, 254, 119, 188, 5, 230, 40, 79, 171, 17, 156, 212, 134, 41, 79, 134, 26, 251, 123, 219, 191, 136, 21, 84,
    192, 91, 24, 33, 68, 101, 85, 61, 186, 215, 191, 37, 45, 51, 117, 227, 14, 145, 56, 43, 32, 67, 48, 98, 192,
    41, 136, 223, 50, 163, 97, 251, 174, 59, 59, 147, 237, 177, 31, 159, 52, 243, 245, 247, 148, 139, 21, 92, 139,
    80, 47, 4, 105, 59, 227, 220, 180, 231, 176, 187, 205, 203, 148, 121, 98, 90, 87, 131, 245, 3, 63, 239, 57,
    117, 102, 134, 40, 172, 60, 128, 108, 102, 216, 247, 133, 102,
])


def lua_decrypt(data: bytes) -> bytes:
    c = bytearray(data); n = len(c); L = len(XKEY)
    k2 = XKEY[n % L]
    for i in range(n - 1, -1, -1):
        b = c[i]
        r = ((c[i + 1] if i + 1 < n else 0) + n) % 8
        b = (b >> (8 - r) | b << r) & 0xFF
        b ^= XKEY[i % L]
        if i > 0:
            b ^= c[i - 1]
        b ^= k2
        c[i] = b
    return bytes(c)


def is_utf8(b: bytes) -> bool:
    try:
        b.decode('utf-8'); return True
    except UnicodeDecodeError:
        return False


def decode_text(path: str, data: bytes):
    """Devolve (caminho_final, bytes, tipo)."""
    tipo = 'texto'
    if '/temp/bytes/' in path:
        try:
            t = Tabela(data)
            if t.valida():
                s = io.StringIO()
                t.para_csv(s)
                for suf in ('.tab.bytes', '.bytes'):
                    if path.endswith(suf):
                        path = path[:-len(suf)] + '.csv'; break
                else:
                    path += '.csv'
                return path, s.getvalue().encode('utf-8-sig'), 'tabela_csv'
        except Exception:
            pass
        tipo = 'tabela_binaria'
    elif len(data) > 128 and not is_utf8(data):
        data = data[128:]  # assinatura RSA
    base, ext = os.path.splitext(path)
    if ext == '.bytes':
        path = base
        if path.endswith('.lua') and not is_utf8(data):
            data = lua_decrypt(data); tipo = 'lua'
    if tipo == 'texto' and not is_utf8(data):
        tipo = 'binario'
    return path, data, tipo


def bundle_flags(head: bytes):
    o = head.find(b'UnityFS\0')
    if o < 0:
        return None, None
    i = o + 12; a = head.index(b'\0', i); b = head.index(b'\0', a + 1); i = b + 1
    return o, struct.unpack('>qIII', head[i:i + 20])[3]


_NOSSOS = set()   # hashes dos arquivos traduzidos pelo pacote (atuais e anteriores)


def _iniciar(nossos):
    global _NOSSOS
    _NOSSOS = nossos


def _um_bundle(args):
    """Worker: extrai os TextAssets de um bundle e grava na saída. Devolve (mapa, stats, erro).
    alt = cópia do original no backup do launcher: usada se o arquivo instalado for um dos traduzidos."""
    p, rotulo, out, todos, dry, alt = args
    stats = collections.Counter(); mapa = []
    try:
        if alt:
            import hashlib
            with open(p, 'rb') as f:
                if hashlib.sha256(f.read()).hexdigest() in _NOSSOS:
                    p = alt; stats['originais do backup'] += 1
        with open(p, 'rb') as f:
            head = f.read(256)
        o, fl = bundle_flags(head)
        if o is None or (not todos and not (fl & 0x1000)):
            return mapa, stats, None
        stats['bundles_lidos'] += 1
        with open(p, 'rb') as f:
            data = f.read()
        env = UnityPy.load(data[o:])
        env.path = ''   # não procura dependências no disco (ver bundle_pgr.abrir)
        for cpath, obj in env.container.items():
            if obj.type.name != 'TextAsset':
                continue
            raw = obj.read().m_Script.encode('utf-8', 'surrogateescape')
            dest, payload, tipo = decode_text(cpath, raw)
            stats['textassets'] += 1; stats[tipo] += 1
            mapa.append({'container': cpath, 'saida': dest, 'tipo': tipo, 'bundle': rotulo, 'bytes': len(payload)})
            if not dry:
                fp = os.path.join(out, *dest.split('/'))
                os.makedirs(os.path.dirname(fp), exist_ok=True)
                with open(fp, 'wb') as f:
                    f.write(payload)
        return mapa, stats, None
    except Exception as e:
        return mapa, stats, (p, repr(e)[:200])


def main():
    import multiprocessing as mp
    G, out = sys.argv[1], sys.argv[2]
    todos = '--todos' in sys.argv; dry = '--dry' in sys.argv
    stats = collections.Counter(); prefixes = collections.Counter(); erros = []
    mapa = []; nossos = set()
    fases = {'resource': [], 'document': []}  # (arquivo a ler, rótulo do bundle no jogo)
    if '--manifesto' in sys.argv:
        # G = pasta do pacote (com manifest.json e payload/)
        m = json.load(open(os.path.join(G, 'manifest.json'), encoding='utf-8'))
        for e in m['files']:
            if e['path'].endswith('.uab'):
                rot = e['path'].split('StreamingAssets/')[-1]
                fases['document' if rot.startswith('document/') else 'resource'].append(
                    (os.path.join(G, 'payload', e['blob']), rot))
    else:
        # jogo com a tradução instalada: os arquivos do pacote são lidos do backup do launcher
        bk = os.path.join(G, '..', '..', '.PGR_PTBR_Backup_v4.9', 'original', 'PGR_Data', 'StreamingAssets')
        man_p = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'manifest.json')
        alvo = set()
        if os.path.isdir(bk) and os.path.exists(man_p):
            m = json.load(open(man_p, encoding='utf-8'))
            nossos.update(f['patched_sha256'] for f in m['files'])
            nossos.update(x['patched_sha256'] for x in m.get('previous_files', []))
            alvo = {f['path'].split('StreamingAssets/')[-1] for f in m['files']}
        # Cópia de document/matrix com SHA-1 diferente do índice do jogo, com a versão de resource/ ao lado, é
        # sobra antiga (ex.: reposta do backup ao restaurar depois que o jogo a tirou de document/): o jogo não a usa
        # e ela não pode encobrir a de resource/.
        import hashlib
        from aplicar import sha1_do_indice
        esperado = sha1_do_indice(os.path.dirname(os.path.dirname(os.path.abspath(G))))
        sobras = []
        for sub in ('document/matrix', 'resource/matrix'):
            d = os.path.join(G, sub)
            for n in sorted(os.listdir(d)):
                if n.endswith('.uab'):
                    rot = sub + '/' + n
                    alt = os.path.join(bk, sub, n) if rot in alvo and os.path.exists(os.path.join(bk, sub, n)) else None
                    if (sub == 'document/matrix' and alt is None and rot in esperado
                            and os.path.exists(os.path.join(G, 'resource/matrix', n))
                            and hashlib.sha1(open(os.path.join(d, n), 'rb').read()).hexdigest() != esperado[rot]):
                        sobras.append(rot); continue
                    fases[sub.split('/')[0]].append((os.path.join(d, n), rot, alt))
        if sobras:
            print(f'cópias antigas em document/matrix ignoradas (o jogo usa a de resource/): {len(sobras)}', sobras[:3])
    # resource primeiro, document depois: a versão de document (que o jogo usa) prevalece na saída
    total = sum(map(len, fases.values())); k = 0
    with mp.Pool(max(2, (os.cpu_count() or 4) - 2), initializer=_iniciar, initargs=(nossos,)) as pool:
        for fase in ('resource', 'document'):
            tarefas = [(x[0], x[1], out, todos, dry, x[2] if len(x) > 2 else None) for x in fases[fase]]
            for m_, st, err in pool.imap_unordered(_um_bundle, tarefas, chunksize=16):
                k += 1
                if k % 5000 == 0:
                    print(f'{k}/{total} bundles, {stats["textassets"]} TextAssets', flush=True)
                mapa += m_; stats.update(st)
                for x in m_:
                    prefixes['/'.join(x['container'].split('/')[:4])] += 1
                if err:
                    erros.append(err)
    print(dict(stats))
    print('prefixos:', prefixes.most_common(30))
    print('erros:', len(erros), erros[:5])
    if not dry:
        os.makedirs(out, exist_ok=True)
        with open(os.path.join(out, '_mapa.json'), 'w', encoding='utf-8') as f:
            json.dump({'stats': dict(stats), 'erros': erros, 'arquivos': mapa}, f, ensure_ascii=False, indent=1)


if __name__ == '__main__':
    main()
