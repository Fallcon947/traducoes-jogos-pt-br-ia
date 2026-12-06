"""Leitura e gravação de bundles do PGR com criptografia UnityCN.

Layout (a partir de 'UnityFS'; antes dele há 32 bytes 'HARUINKUROGAME'+zeros):
  'UnityFS\\0' u32 versão, '5.x.x\\0', revisão '\\0'
  i64 tamanho, u32 blocksinfo_comprimido, u32 blocksinfo_tamanho, u32 flags
  70 bytes de vetores UnityCN (u32 + 2x(16+16+1))
  alinhamento 16
  blocksinfo (LZ4/LZ4HC, sem cifra)
  alinhamento 16 (flag 0x200)
  blocos de dados LZ4; blocos com flag 0x100 têm os bytes de controle
  de cada sequência LZ4 cifrados por substituição de nibbles.

A cifra é o inverso exato de ArchiveStorageDecryptor.decrypt do UnityPy.
"""
import struct
import lz4.block
from UnityPy.streams import EndianBinaryReader
from UnityPy.helpers import ArchiveStorageManager as ASM
import bundle_pgr  # noqa: F401  (define a chave)


def _alinhar(n, a=16):
    return (n + a - 1) // a * a


class Cifra:
    def __init__(self, vetores: bytes):
        d = ASM.ArchiveStorageDecryptor(EndianBinaryReader(vetores, endian='>'))
        self.idx = d.index
        self.sub = d.substitute
        self.inv = [0] * 16
        for i, v in enumerate(self.idx):
            self.inv[v] = i
        assert sorted(self.idx) == list(range(16)), 'tabela de nibbles não é permutação'
        self.dec = d

    def _b(self, index):
        s = self.sub
        return (s[((index >> 2) & 3) + 4] + s[index & 3] + s[((index >> 4) & 3) + 8]
                + s[(index % 256 >> 6) + 12])

    def _cifra_byte(self, buf, pos, index):
        p = buf[pos]; b = self._b(index)
        lo = self.inv[((p & 0xF) + b) & 0xF]
        hi = self.inv[((p >> 4) + b) & 0xF]
        buf[pos] = (hi << 4) | lo
        return p   # devolve o valor em claro

    def cifrar_bloco(self, dados: bytes, index: int) -> bytes:
        """dados = bloco LZ4 em claro; devolve o bloco cifrado."""
        buf = bytearray(dados); n = len(buf); pos = 0
        while pos < n:
            ini = pos; idx = index
            tok = self._cifra_byte(buf, pos, idx); pos += 1; idx += 1
            lit = tok >> 4; mlen = tok & 0xF
            if lit == 0xF:
                b = 0xFF
                while b == 0xFF:
                    b = self._cifra_byte(buf, pos, idx); pos += 1; idx += 1
                    lit += b
            pos += lit
            if pos < n:
                self._cifra_byte(buf, pos, idx); pos += 1; idx += 1
                self._cifra_byte(buf, pos, idx); pos += 1; idx += 1
                if mlen == 0xF:
                    b = 0xFF
                    while b == 0xFF:
                        b = self._cifra_byte(buf, pos, idx); pos += 1; idx += 1
            index += 1
            assert pos > ini
        return bytes(buf)

    def decifrar_bloco(self, dados: bytes, index: int) -> bytes:
        return bytes(self.dec.decrypt_block(dados, index))


class BundleCN:
    """Bundle aberto em baixo nível: cabeçalho, vetores, diretório e dados em claro."""

    def __init__(self, raw: bytes):
        o = raw.index(b'UnityFS\0')
        self.prefixo = raw[:o]
        d = raw[o:]
        p = 8
        self.versao = struct.unpack_from('>I', d, p)[0]; p += 4
        a = d.index(b'\0', p); self.unity_ver = d[p:a]; p = a + 1
        a = d.index(b'\0', p); self.unity_rev = d[p:a]; p = a + 1
        self.tam, csz, usz, self.flags = struct.unpack_from('>qIII', d, p); p += 20
        self.vetores = None
        if self.flags & 0x1000:
            self.vetores = d[p:p + 70]; p += 70
            self.cifra = Cifra(self.vetores)
        else:
            self.cifra = None
        p = _alinhar(p)
        assert not self.flags & 0x80, 'blocksinfo no fim não suportado'
        comp = self.flags & 0x3F
        bi = d[p:p + csz]; p += csz
        bi = lz4.block.decompress(bi, uncompressed_size=usz) if comp in (2, 3) else bi
        if self.flags & 0x200:
            p = _alinhar(p)
        self.hash = bi[:16]
        q = 16
        nb = struct.unpack_from('>i', bi, q)[0]; q += 4
        self.blocos = []
        for _ in range(nb):
            u, c, f = struct.unpack_from('>IIH', bi, q); q += 10
            self.blocos.append((u, c, f))
        nn = struct.unpack_from('>i', bi, q)[0]; q += 4
        self.nos = []
        for _ in range(nn):
            off, sz, fl = struct.unpack_from('>qqI', bi, q); q += 20
            a = bi.index(b'\0', q); nome = bi[q:a].decode(); q = a + 1
            self.nos.append([off, sz, fl, nome])
        # dados em claro
        partes = []
        self.blocos_crus = []
        for i, (u, c, f) in enumerate(self.blocos):
            blk = d[p:p + c]; p += c
            self.blocos_crus.append(blk)
            if f & 0x100 and self.cifra and (f & 0x3F):
                blk = self.cifra.decifrar_bloco(blk, i)
            ct = f & 0x3F
            partes.append(lz4.block.decompress(blk, uncompressed_size=u) if ct in (2, 3) else blk)
        self.dados = b''.join(partes)

    def arquivo(self, nome):
        for off, sz, fl, n in self.nos:
            if n == nome:
                return self.dados[off:off + sz]
        raise KeyError(nome)

    def montar(self, novos: dict) -> bytes:
        """novos = {nome_no: bytes}. Recompacta, recifra e devolve o bundle completo."""
        corpo = bytearray(); nos = []
        for off, sz, fl, n in self.nos:
            b = novos.get(n, self.dados[off:off + sz])
            nos.append((len(corpo), len(b), fl, n)); corpo += b
        tam_bloco = self.blocos[0][0] if self.blocos else 0x20000
        flag_bloco = self.blocos[0][2] if self.blocos else 3
        blocos = []; crus = []
        for i in range(0, len(corpo), tam_bloco):
            pedaco = bytes(corpo[i:i + tam_bloco])
            c = lz4.block.compress(pedaco, mode='high_compression', compression=12, store_size=False)
            if flag_bloco & 0x100 and self.cifra:
                c = self.cifra.cifrar_bloco(c, len(blocos))
            blocos.append((len(pedaco), len(c), flag_bloco)); crus.append(c)
        bi = bytearray(self.hash) + struct.pack('>i', len(blocos))
        for u, c, f in blocos:
            bi += struct.pack('>IIH', u, c, f)
        bi += struct.pack('>i', len(nos))
        for off, sz, fl, n in nos:
            bi += struct.pack('>qqI', off, sz, fl) + n.encode() + b'\0'
        comp = self.flags & 0x3F
        bic = lz4.block.compress(bytes(bi), mode='high_compression', compression=12, store_size=False) if comp in (2, 3) else bytes(bi)
        cab = bytearray(b'UnityFS\0' + struct.pack('>I', self.versao) + self.unity_ver + b'\0' + self.unity_rev + b'\0')
        pos_tam = len(cab)
        cab += struct.pack('>qIII', 0, len(bic), len(bi), self.flags)
        if self.vetores:
            cab += self.vetores
        cab += b'\0' * (_alinhar(len(cab)) - len(cab))
        cab += bic
        if self.flags & 0x200:
            cab += b'\0' * (_alinhar(len(cab)) - len(cab))
        for c in crus:
            cab += c
        struct.pack_into('>q', cab, pos_tam, len(cab))
        return self.prefixo + bytes(cab)
