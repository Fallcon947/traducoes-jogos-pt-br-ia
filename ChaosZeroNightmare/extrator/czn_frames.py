"""Grava todos os frames (menos SCT2) de um chunk e mostra entropia e strings."""
import sys, os, math, re, collections
from compression import zstd

MAG = b'\x28\xb5\x2f\xfd'
path, pasta = sys.argv[1], sys.argv[2]
os.makedirs(pasta, exist_ok=True)
raw = open(path, 'rb').read()
i = 0
while i < len(raw):
    if raw[i:i+4] != MAG:
        j = raw.find(MAG, i)
        if j < 0:
            break
        i = j
        continue
    ini = i
    d = zstd.ZstdDecompressor()
    data = d.decompress(raw[i:])
    i = len(raw) - len(d.unused_data)
    if data[:4] == b'SCT2':
        continue
    c = collections.Counter(data)
    ent = -sum(v / len(data) * math.log2(v / len(data)) for v in c.values())
    s = re.findall(rb'[\x20-\x7e]{8,}', data)
    print(ini, len(data), data[:16].hex(), f'entropia={ent:.2f}', 'strings:', len(s), s[:5])
    open(os.path.join(pasta, f'{ini:010d}.bin'), 'wb').write(data)
