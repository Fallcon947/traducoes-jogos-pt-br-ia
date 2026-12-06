"""Extrai arquivos do pacote ssra pelo nome. Uso: czn_extrair.py <saida> <nome>..."""
import struct, sys, os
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
    pe = struct.unpack_from('<Q', man, o + 8)[0]
    e = man.index(b'\x00', q)
    parts.append((grp, idx, pe, man[q:e].decode()))
    q = e + 1
grupos = {}
for grp, idx, pe, nome in sorted(parts):
    ini = sum(p[2] for p in grupos.get(grp, []))
    grupos.setdefault(grp, []).append((ini, ini + pe, pe, nome))
reg = {}
for k in range(file_count):
    o = files_off + k * 40
    off = struct.unpack_from('<Q', man, o + 8)[0]
    comp, dec = struct.unpack_from('<II', man, o + 16)
    noff = struct.unpack_from('<I', man, o + 28)[0]
    meth, grp = struct.unpack_from('<HH', man, o + 32)
    e = man.index(b'\x00', names_off + noff)
    reg[man[names_off + noff:e].decode()] = (grp, off, comp, dec, meth)

saida = sys.argv[1]
os.makedirs(saida, exist_ok=True)
for nome in sys.argv[2:]:
    grp, off, comp, dec, meth = reg[nome]
    blob = b''
    for s, e, pe, vol in grupos[grp]:
        if off < e and off + comp > s:
            with open(G + 'chunks/' + vol, 'rb') as f:
                f.seek(max(off, s) - s)
                blob += f.read(min(off + comp, e) - max(off, s))
    if meth == 1:
        blob = zstd.decompress(blob)
    print(nome, 'grupo', grp, 'meth', meth, len(blob), 'esperado', dec)
    open(os.path.join(saida, nome.replace('/', '_')), 'wb').write(blob)
