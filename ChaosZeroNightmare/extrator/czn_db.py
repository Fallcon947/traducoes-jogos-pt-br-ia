"""Testa a decifração do text.db (frame zstd já descompactado) com a chave XOR interna de 256 bytes."""
import sys, re, collections, math

from ssra import KEY   # chave em CZN_CHAVE_XOR (.env)
assert len(KEY) == 256, len(KEY)


def offset(head, alvo=b'PLPcK'):
    for b in range(256):
        if all(head[i] ^ KEY[(i + b) % 256] == alvo[i] for i in range(len(alvo))):
            return b
    return None


def xor(data, b):
    k = (KEY * (len(data) // 256 + 2))[b:b + len(data)]
    return bytes(x ^ y for x, y in zip(data, k)) if len(data) < 2_000_000 else \
        (int.from_bytes(data, 'little') ^ int.from_bytes(k, 'little')).to_bytes(len(data), 'little')


data = open(sys.argv[1], 'rb').read()
b = offset(data[:5])
print('offset da chave:', b)
if b is None:
    sys.exit()
dec = xor(data, b)
open(sys.argv[2], 'wb').write(dec)
print('cabeçalho:', dec[:38])
c = collections.Counter(dec[:2_000_000])
n = sum(c.values())
print('entropia (2 MB iniciais):', round(-sum(v / n * math.log2(v / n) for v in c.values()), 2))
txt = re.findall(rb'[\x20-\x7e]{30,}', dec)
print('strings ASCII >=30:', len(txt))
for s in txt[1000:1012]:
    print('  ', s[:160])
