"""Avalia a remontagem do text/en/text.db: estrutura, folga de compressão e vizinhança no volume.
Só lê os arquivos do jogo; grava apenas na pasta atual (text_en.db de apoio)."""
import struct, re, collections, time
from compression import zstd

from config_jogo import gameres
G = gameres()
man = open(G + 'manifest.ssra', 'rb').read()
part_count, file_count = struct.unpack_from('<II', man, 12)
names_off = struct.unpack_from('<I', man, 24)[0]
files_off = struct.unpack_from('<Q', man, 0x30)[0]
parts, q = [], names_off
for k in range(part_count):
    o = 0x40 + k * 32
    idx, grp, _ = struct.unpack_from('<IHH', man, o)
    pe, tot, h = struct.unpack_from('<QQQ', man, o + 8)
    e = man.index(b'\x00', q)
    parts.append(dict(k=k, idx=idx, grp=grp, pe=pe, tot=tot, nome=man[q:e].decode()))
    q = e + 1
files = []
for k in range(file_count):
    o = files_off + k * 40
    off = struct.unpack_from('<Q', man, o + 8)[0]
    comp, dec = struct.unpack_from('<II', man, o + 16)
    noff = struct.unpack_from('<I', man, o + 28)[0]
    meth, grp = struct.unpack_from('<HH', man, o + 32)
    e = man.index(b'\x00', names_off + noff)
    files.append(dict(nome=man[names_off + noff:e].decode(), grp=grp, meth=meth, off=off, comp=comp, dec=dec))

for lang in ['en', 'ko', 'pt', 'zht', 'ja']:
    f = next(x for x in files if x['nome'] == f'text/{lang}/text.db')
    vols = [p['nome'] for p in parts if p['grp'] == f['grp']]
    print(lang, 'grupo', f['grp'], 'meth', f['meth'], 'off', f['off'], 'comp', f['comp'], 'dec', f['dec'], 'vols', vols)

f = next(x for x in files if x['nome'] == 'text/en/text.db')
# vizinhos no mesmo grupo
viz = sorted((x for x in files if x['grp'] == f['grp']), key=lambda x: x['off'])
i = [x['nome'] for x in viz].index('text/en/text.db')
print('arquivos no grupo:', len(viz), '| depois do text.db:', [(x['nome'], x['off']) for x in viz[i + 1:i + 4]])

# volume que contém o text.db (offset acumulado por grupo)
acum = 0
for p in sorted((p for p in parts if p['grp'] == f['grp']), key=lambda p: p['idx']):
    if acum <= f['off'] < acum + p['pe']:
        vol, local = p, f['off'] - acum
    acum += p['pe']
raw = open(G + 'chunks/' + vol['nome'], 'rb').read()
gap = raw[local + f['comp']:len(raw) - 16]
print('volume', vol['nome'], 'local', local, 'tam', len(raw), 'footer', raw[-16:-12],
      '| bytes depois do frame até o footer:', len(gap), 'não nulos:', len(gap.strip(b'\x00')))

enc = zstd.decompress(raw[local:local + f['comp']])
print('dec real', len(enc), '== manifest?', len(enc) == f['dec'])

# folga de compressão com níveis mais altos (sobre o texto cifrado, como o jogo guarda)
for lvl in (3, 9, 19, 22):
    t = time.time()
    c = zstd.compress(enc, level=lvl)
    print(f'nível {lvl}: {len(c)} bytes ({len(c) / f["comp"]:.3f} do original) {time.time() - t:.0f}s')

# estrutura: decifra e conta textos
plain = open('text_en.db', 'rb').read()
hc = struct.unpack_from('<I', plain, 21)[0]
n = vals = txtb = 0
o = 43 + hc * 5
while o + 15 <= len(plain):
    tot, fl, kl, vs = struct.unpack_from('<IBBI', plain, o)
    if tot != 15 + kl + vs or tot == 0:
        break
    v = plain[o + 15 + kl:o + tot]
    n += 1
    j = v.find(b'\x00')
    if j >= 0:
        vals += 1
        txtb += len(v) - j - 2
    o += tot
print('entradas', n, 'com texto', vals, 'bytes de texto', txtb, 'fim parse', o, 'de', len(plain))
