"""Pré-filtro rápido de bundles: decifra e descompacta os blocos (LZ4 é barato) e procura assinaturas
(ex.: o caminho do container) sem o parsing de objetos do UnityPy, que custa ~1,6 s por bundle.

    tem_assinatura(caminho, (b'm_Text',))  -> True/False
"""
import struct
import lz4.block
from unitycn import Cifra, _alinhar


def primeiros_dados(caminho, max_blocos=1 << 30):
    with open(caminho, 'rb') as fh:
        raw = fh.read(1 << 20)
    o = raw.find(b'UnityFS\0')
    if o < 0:
        return b''
    d = raw[o:]
    p = 8 + 4
    a = d.index(b'\0', p); p = a + 1
    a = d.index(b'\0', p); p = a + 1
    _, csz, usz, flags = struct.unpack_from('>qIII', d, p); p += 20
    cifra = None
    if flags & 0x1000:
        cifra = Cifra(d[p:p + 70]); p += 70
    p = _alinhar(p)
    bi = d[p:p + csz]; p += csz
    if flags & 0x3F in (2, 3):
        bi = lz4.block.decompress(bi, uncompressed_size=usz)
    if flags & 0x200:
        p = _alinhar(p)
    nb = struct.unpack_from('>i', bi, 16)[0]; q = 20; out = []
    for i in range(min(nb, max_blocos)):
        u, c, f = struct.unpack_from('>IIH', bi, q); q += 10
        if p + c > len(d):
            with open(caminho, 'rb') as fh:
                fh.seek(o + p); blk = fh.read(c)
        else:
            blk = d[p:p + c]
        p += c
        if f & 0x100 and cifra and (f & 0x3F):
            blk = cifra.decifrar_bloco(blk, i)
        out.append(lz4.block.decompress(blk, uncompressed_size=u) if f & 0x3F in (2, 3) else blk)
    return b''.join(out)


def tem_assinatura(caminho, assinaturas, max_blocos=1 << 30):
    try:
        dados = primeiros_dados(caminho, max_blocos)
    except Exception:
        return True          # na dúvida, deixa o leitor completo decidir
    return any(s in dados for s in assinaturas)
