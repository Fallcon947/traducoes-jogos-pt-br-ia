"""Mostra o registro de 40 bytes do text/en/text.db no manifest e testa hashes conhecidos."""
import struct, zlib, hashlib
from compression import zstd

from config_jogo import gameres
G = gameres()
man = open(G + 'manifest.ssra', 'rb').read()
file_count = struct.unpack_from('<I', man, 16)[0]
names_off = struct.unpack_from('<I', man, 24)[0]
files_off = struct.unpack_from('<Q', man, 0x30)[0]
for k in range(file_count):
    o = files_off + k * 40
    noff = struct.unpack_from('<I', man, o + 28)[0]
    e = man.index(b'\x00', names_off + noff)
    if man[names_off + noff:e] == b'text/en/text.db':
        rec = man[o:o + 40]
        break
print('registro:', rec.hex(' '))
print('campos <QQIIIIHHQ:', struct.unpack('<QQIIIIHHQ', rec))

raw = open(G + 'chunks/lang_en_b03_0.ssrc', 'rb').read()
comp = raw[440128:440128 + 16227112]
enc = zstd.decompress(comp)
plain = open('text_en.db', 'rb').read()
cands = {}
for nome, dado in [('comp', comp), ('dec_cifrado', enc), ('dec_claro', plain)]:
    cands[nome + ' crc32'] = zlib.crc32(dado)
    h = hashlib.md5(dado).digest()
    cands[nome + ' md5[:8]'] = int.from_bytes(h[:8], 'little')
    cands[nome + ' md5[:4]'] = int.from_bytes(h[:4], 'little')
campos = set(struct.unpack('<IIIIIIIIII', rec)) | set(struct.unpack('<QQQQQ', rec))
for k, v in cands.items():
    if v in campos:
        print('BATE:', k, v)
print('footer do volume:', raw[-16:].hex(' '))
