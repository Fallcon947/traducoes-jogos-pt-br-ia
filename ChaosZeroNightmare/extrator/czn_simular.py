"""Simula a remontagem do text.db com textos mais longos (sem tocar no jogo).
1) reconstrói o db sem mudanças e confere se fica idêntico;
2) alonga cada texto em X% (com letras acentuadas) e mede se o frame compactado cabe no espaço original."""
import struct, sys, random
from compression import zstd

exec(open('czn_db.py', encoding='utf-8').read().split('data = open')[0])  # KEY, xor()

plain = open('text_en.db', 'rb').read()
HC = struct.unpack_from('<I', plain, 21)[0]
BASE = 43 + HC * 5


def parse(d):
    ents, o = [], BASE
    while o + 15 <= len(d):
        tot, fl, kl, vs, hi, lo = struct.unpack_from('<IBBIBI', d, o)
        if tot != 15 + kl + vs:
            break
        ents.append([o, fl, d[o + 15:o + 15 + kl], d[o + 15 + kl:o + tot], (hi << 32) | lo])
        o += tot
    return ents, d[o:]


def rebuild(ents, tail, novos):
    novo_off, cur = {}, BASE
    for e in ents:
        novo_off[e[0]] = cur
        cur += 15 + len(e[2]) + len(novos.get(e[0], e[3]))
    m = lambda p: novo_off[p] if p else 0
    ht = bytearray(plain[43:BASE])
    for b in range(HC):
        p = (ht[b * 5] << 32) | struct.unpack_from('<I', ht, b * 5 + 1)[0]
        if p:
            p = m(p)
            ht[b * 5] = p >> 32
            struct.pack_into('<I', ht, b * 5 + 1, p & 0xFFFFFFFF)
    body = bytearray()
    for e in ents:
        v = novos.get(e[0], e[3])
        nx = m(e[4])
        body += struct.pack('<IBBIBI', 15 + len(e[2]) + len(v), e[1], len(e[2]), len(v), nx >> 32, nx & 0xFFFFFFFF)
        body += e[2] + v
    return plain[:43] + bytes(ht) + bytes(body) + tail


ents, tail = parse(plain)
print('entradas', len(ents), 'rodapé', len(tail))
assert rebuild(ents, tail, {}) == plain, 'reconstrução não é idêntica'
print('reconstrução sem mudanças: idêntica ao original')

ORIG_COMP = 16227112
random.seed(1)
acentos = 'ãçéêíóôõúá'
for pct in (25, 40):
    novos = {}
    for e in ents:
        v = e[3]
        j = v.find(b'\x00')
        if j < 0 or not v.endswith(b'\x00'):
            continue
        t = v[j + 1:-1].decode('utf-8', 'replace')
        extra = ''.join(random.choice(acentos) if random.random() < .1 else t[i % max(len(t), 1)] if t else 'a'
                        for i in range(len(t) * pct // 100))
        novos[e[0]] = v[:j + 1] + (t + extra).encode() + b'\x00'
    db = rebuild(ents, tail, novos)
    off = next(b for b in range(256) if all(open('en03/0000440128.bin', 'rb').read(5)[i] ^ KEY[(i + b) % 256] == b'PLPcK'[i] for i in range(5)))
    enc = xor(db, off)
    for lvl in (19, 22):
        c = zstd.compress(enc, level=lvl)
        print(f'+{pct}% texto: db {len(db)} (+{len(db) - len(plain)}), nível {lvl}: {len(c)} bytes, '
              f'{"CABE" if len(c) + 8 <= ORIG_COMP else "NÃO CABE"} (folga {ORIG_COMP - len(c)})')
