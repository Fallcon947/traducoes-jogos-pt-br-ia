import sys, re
from compression import zstd

MAG = b'\x28\xb5\x2f\xfd'
for path in sys.argv[1:]:
    raw = open(path, 'rb').read()
    pos = [m.start() for m in re.finditer(re.escape(MAG), raw)]
    print('==', path, len(raw), 'bytes; frames candidatos:', len(pos))
    out = []
    i = 0
    while i < len(raw):
        if raw[i:i+4] != MAG:
            j = raw.find(MAG, i)
            if j < 0: break
            i = j; continue
        d = zstd.ZstdDecompressor()
        try:
            data = d.decompress(raw[i:])
        except Exception as e:
            print('  erro', i, e); break
        used = len(raw) - i - len(d.unused_data)
        out.append(data)
        i += used
    print('  frames lidos:', len(out), 'total descompactado:', sum(map(len, out)))
    for k, data in enumerate(out[:3]):
        print('  frame', k, len(data), data[:200])
    open(path.split('/')[-1] + '.bin', 'wb').write(b''.join(out))
