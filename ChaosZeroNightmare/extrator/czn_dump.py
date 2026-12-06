"""Grava os frames de texto de um chunk em uma pasta. Uso: czn_dump.py <chunk> <pasta> [prefixo_hex...]"""
import sys, os
from compression import zstd

MAG = b'\x28\xb5\x2f\xfd'
path, pasta = sys.argv[1], sys.argv[2]
os.makedirs(pasta, exist_ok=True)
raw = open(path, 'rb').read()
i = n = 0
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
    if data[:4] in (b'SCT2',) or data[:4] == b'<?xm':
        continue
    amostra = data[:4000]
    try:
        amostra.decode('utf-8')
    except UnicodeDecodeError as e:
        if e.start < len(amostra) - 4:
            continue
    open(os.path.join(pasta, f'{ini:010d}.txt'), 'wb').write(data)
    n += 1
print('frames de texto gravados:', n)
