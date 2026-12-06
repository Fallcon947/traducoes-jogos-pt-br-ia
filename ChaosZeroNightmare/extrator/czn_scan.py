"""Lê um chunk .ssrc (frames zstd com padding), conta tipos de arquivo pelos 4 primeiros bytes
e procura palavras-chave. Uso: czn_scan.py <chunk> [palavras...]"""
import sys, re, collections
from compression import zstd

MAG = b'\x28\xb5\x2f\xfd'
path, chaves = sys.argv[1], [k.encode() for k in sys.argv[2:]]
raw = open(path, 'rb').read()
tipos = collections.Counter()
achados = collections.Counter()
exemplos = {}
i = n = cru = 0
while i < len(raw):
    if raw[i:i+4] != MAG:
        j = raw.find(MAG, i)
        if j < 0:
            break
        cru += j - i
        if j - i > 64:
            tipos['(cru) ' + raw[i:i+4].hex()] += 1
        i = j
        continue
    d = zstd.ZstdDecompressor()
    data = d.decompress(raw[i:])
    i = len(raw) - len(d.unused_data)
    n += 1
    tipos[data[:4]] += 1
    for k in chaves:
        c = data.count(k)
        if c:
            achados[k] += c
            if k not in exemplos:
                p = data.find(k)
                exemplos[k] = data[max(0, p-80):p+160]
print(path, 'frames', n, 'bytes fora de frames', cru)
for t, c in tipos.most_common(15):
    print(' ', c, t)
for k, c in achados.items():
    print('ACHOU', k, c, exemplos[k])
