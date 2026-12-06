"""Leitura e remontagem do formato de recursos do Chaos Zero Nightmare (manifest.ssra + chunks/*.ssrc).

Só usa a biblioteca padrão do Python 3.14 (compression.zstd). O XXH64 é implementado aqui e conferido
contra os hashes que o próprio jogo guarda (rodapé dos volumes, tabela de partes e etag).
Nada aqui escreve na pasta do jogo.
"""
import os
import struct
from compression import zstd

GAMERES = os.path.join('bin', 'appdata', 'cznlive', 'gameres')
ZSTD_MAGIC = b'\x28\xb5\x2f\xfd'
SKIPPABLE = b'\x50\x2a\x4d\x18'

# Chave XOR interna de 256 bytes aplicada aos .db (a fase varia por arquivo e é achada pelo cabeçalho PLPcK).
# Não fica no repositório: vem de CZN_CHAVE_XOR (512 dígitos hexadecimais, no ambiente ou no .env da raiz).
import config_jogo
KEY = bytes.fromhex(config_jogo.valor('CZN_CHAVE_XOR'))
assert len(KEY) == 256, 'CZN_CHAVE_XOR deve ter 512 dígitos hexadecimais'


# ---------------------------------------------------------------- originais do jogo
BACKUP = '.CZN_PTBR_Backup'


def ler_original(jogo, rel):
    """Lê um arquivo do jogo em estado original (rel relativo a GAMERES, com '/').

    Se o launcher instalou uma tradução e o arquivo atual é o que ele gravou, devolve a cópia
    original do backup (<jogo>/.CZN_PTBR_Backup/original/...). Assim a extração nunca lê o PT como EN.
    """
    import hashlib
    import json
    caminho = GAMERES.replace(os.sep, '/') + '/' + rel
    atual = os.path.join(jogo, caminho)
    dados = open(atual, 'rb').read()
    diario = os.path.join(jogo, BACKUP, 'journal.json')
    if os.path.exists(diario):
        j = json.load(open(diario, encoding='utf-8-sig'))
        for f in j.get('files', []):
            if f['path'].replace('\\', '/') == caminho and f.get('existed'):
                if hashlib.sha256(dados).hexdigest() == f['patched_sha256']:
                    if f.get('ranges'):     # backup por trechos: original = atual com os trechos salvos de volta
                        orig = bytearray(dados)
                        for r in f['ranges']:
                            t = open(os.path.join(jogo, BACKUP, 'original', caminho + '.range-%d' % r['offset']), 'rb').read()
                            assert len(t) == r['size']
                            orig[r['offset']:r['offset'] + r['size']] = t
                        orig = bytes(orig)
                    else:
                        orig = open(os.path.join(jogo, BACKUP, 'original', caminho), 'rb').read()
                    assert hashlib.sha256(orig).hexdigest() == f['sha256'], 'backup corrompido: ' + caminho
                    return orig
    return dados


# ---------------------------------------------------------------- XXH64 (seed 0)
_P1, _P2, _P3, _P4, _P5 = (0x9E3779B185EBCA87, 0xC2B2AE3D27D4EB4F, 0x165667B19E3779F9,
                           0x85EBCA77C2B2AE63, 0x27D4EB2F165667C5)
_M = 0xFFFFFFFFFFFFFFFF


def _rotl(x, r):
    return ((x << r) | (x >> (64 - r))) & _M


def _round(acc, lane):
    acc = (acc + lane * _P2) & _M
    return (_rotl(acc, 31) * _P1) & _M


def _merge(acc, v):
    acc ^= _round(0, v)
    return (acc * _P1 + _P4) & _M


def xxh64(data, seed=0):
    n = len(data)
    i = 0
    if n >= 32:
        v1, v2, v3, v4 = (seed + _P1 + _P2) & _M, (seed + _P2) & _M, seed, (seed - _P1) & _M
        lim = n - n % 32
        mv = memoryview(data)[:lim]
        for a, b, c, d in struct.iter_unpack('<4Q', mv):
            v1 = (_rotl((v1 + a * _P2) & _M, 31) * _P1) & _M
            v2 = (_rotl((v2 + b * _P2) & _M, 31) * _P1) & _M
            v3 = (_rotl((v3 + c * _P2) & _M, 31) * _P1) & _M
            v4 = (_rotl((v4 + d * _P2) & _M, 31) * _P1) & _M
        i = lim
        h = (_rotl(v1, 1) + _rotl(v2, 7) + _rotl(v3, 12) + _rotl(v4, 18)) & _M
        h = _merge(h, v1); h = _merge(h, v2); h = _merge(h, v3); h = _merge(h, v4)
    else:
        h = (seed + _P5) & _M
    h = (h + n) & _M
    while i + 8 <= n:
        k = struct.unpack_from('<Q', data, i)[0]
        h ^= _round(0, k)
        h = (_rotl(h, 27) * _P1 + _P4) & _M
        i += 8
    if i + 4 <= n:
        h ^= (struct.unpack_from('<I', data, i)[0] * _P1) & _M
        h = (_rotl(h, 23) * _P2 + _P3) & _M
        i += 4
    while i < n:
        h ^= (data[i] * _P5) & _M
        h = (_rotl(h, 11) * _P1) & _M
        i += 1
    h ^= h >> 33; h = (h * _P2) & _M
    h ^= h >> 29; h = (h * _P3) & _M
    h ^= h >> 32
    return h


# ---------------------------------------------------------------- cifra interna dos .db
def fase(cifrado, alvo=b'PLPcK'):
    for b in range(256):
        if all(cifrado[i] ^ KEY[(i + b) % 256] == alvo[i] for i in range(len(alvo))):
            return b
    return None


def xor(data, b):
    k = (KEY * (len(data) // 256 + 2))[b:b + len(data)]
    return (int.from_bytes(data, 'little') ^ int.from_bytes(k, 'little')).to_bytes(len(data), 'little')


# ---------------------------------------------------------------- manifest.ssra
class Manifest:
    def __init__(self, dados):
        d = self.dados = bytes(dados)
        assert d[:4] == b'SSRA', 'manifest.ssra sem assinatura SSRA'
        self.build = struct.unpack_from('<I', d, 8)[0]
        self.part_count, self.file_count = struct.unpack_from('<II', d, 12)
        self.names_off = struct.unpack_from('<I', d, 24)[0]
        self.files_off = struct.unpack_from('<Q', d, 0x30)[0]
        self.partes = []   # dict(k, idx, grp, fim_payload, total, xxh, nome)
        q = self.names_off
        for k in range(self.part_count):
            o = 0x40 + k * 32
            idx, grp, _ = struct.unpack_from('<IHH', d, o)
            pe, tot, h = struct.unpack_from('<QQQ', d, o + 8)
            e = d.index(b'\x00', q)
            self.partes.append(dict(k=k, idx=idx, grp=grp, fim_payload=pe, total=tot, xxh=h, nome=d[q:e].decode()))
            q = e + 1
        self.inicio = {}   # k -> offset do volume dentro do grupo
        por_grupo = {}
        for p in sorted(self.partes, key=lambda p: (p['grp'], p['idx'])):
            ini = por_grupo.get(p['grp'], 0)
            self.inicio[p['k']] = ini
            por_grupo[p['grp']] = ini + p['fim_payload']

    def registro(self, nome):
        alvo = nome.encode()
        d = self.dados
        for k in range(self.file_count):
            o = self.files_off + k * 40
            noff = struct.unpack_from('<I', d, o + 28)[0]
            if d[self.names_off + noff:self.names_off + noff + len(alvo) + 1] == alvo + b'\x00':
                off = struct.unpack_from('<Q', d, o + 8)[0]
                comp, dec = struct.unpack_from('<II', d, o + 16)
                meth, grp = struct.unpack_from('<HH', d, o + 32)
                return dict(k=k, pos=o, off=off, comp=comp, dec=dec, meth=meth, grp=grp)
        raise KeyError(nome)

    def volume_de(self, reg):
        """Volume (parte) onde o arquivo começa; exige que ele caiba inteiro nesse volume."""
        achados = [p for p in self.partes if p['grp'] == reg['grp']
                   and self.inicio[p['k']] <= reg['off'] < self.inicio[p['k']] + p['fim_payload']]
        assert len(achados) == 1, 'arquivo em %d volumes' % len(achados)
        p = achados[0]
        local = reg['off'] - self.inicio[p['k']]
        assert local + reg['comp'] <= p['fim_payload'], 'arquivo atravessa a borda do volume'
        return p, local

    def com_xxh_parte(self, k, h):
        m = bytearray(self.dados)
        struct.pack_into('<Q', m, 0x40 + k * 32 + 24, h)
        return Manifest(m)

    def com_dec(self, reg, dec):
        m = bytearray(self.dados)
        struct.pack_into('<I', m, reg['pos'] + 20, dec)
        return Manifest(m)


_VOLUMES = {}


def _volume(jogo, rel):
    """Volumes lidos ficam em memória (até 12) para extrair muitos arquivos pequenos sem reler o disco."""
    k = (jogo, rel)
    if k not in _VOLUMES:
        if len(_VOLUMES) >= 12:
            _VOLUMES.pop(next(iter(_VOLUMES)))
        _VOLUMES[k] = ler_original(jogo, rel)
    return _VOLUMES[k]


def extrair(jogo, nome, manifest=None, decifrar=True):
    """Bytes de um arquivo do pacote (descompactado e, nos .db, sem a cifra interna). Lê os originais."""
    M = manifest or Manifest(ler_original(jogo, 'manifest.ssra'))
    reg = M.registro(nome)
    blob = bytearray()
    for p in sorted((p for p in M.partes if p['grp'] == reg['grp']), key=lambda p: p['idx']):
        ini = M.inicio[p['k']]
        fim = ini + p['fim_payload']
        if reg['off'] < fim and reg['off'] + reg['comp'] > ini:
            vol = _volume(jogo, 'chunks/' + p['nome'])
            blob += vol[max(reg['off'], ini) - ini:min(reg['off'] + reg['comp'], fim) - ini]
    assert len(blob) == reg['comp'], 'volume ausente ou incompleto: ' + nome
    dados = zstd.decompress(bytes(blob)) if reg['meth'] == 1 else bytes(blob)
    if decifrar and nome.endswith('.db'):
        f = fase(dados[:64])
        if f is not None:
            dados = xor(dados, f)
    return dados


def conferir_volume(manifest, parte, vol):
    """Confere tamanho, rodapé e XXH64 de um volume contra o manifest."""
    assert len(vol) == parte['total'], 'tamanho do volume difere do manifest'
    assert vol[-16:-12] == b'SSRC' and struct.unpack_from('<I', vol, len(vol) - 12)[0] == parte['idx']
    h = xxh64(vol[:-16])
    assert h == struct.unpack_from('<Q', vol, len(vol) - 8)[0] == parte['xxh'], 'XXH64 do volume não confere'
    return h


# ---------------------------------------------------------------- text.db (PLPcK)
class TextDB:
    """Entradas na ordem física; reconstruir sem mudanças devolve o arquivo idêntico."""

    def __init__(self, plain):
        assert plain[:5] == b'PLPcK', 'text.db sem cabeçalho PLPcK'
        self.plain = plain
        self.hc = struct.unpack_from('<I', plain, 21)[0]
        self.base = 43 + self.hc * 5
        self.ents = []   # [offset, flags, chave, valor, proximo]
        o = self.base
        while o + 15 <= len(plain):
            tot, fl, kl, vs, hi, lo = struct.unpack_from('<IBBIBI', plain, o)
            if tot != 15 + kl + vs or o + tot > len(plain):
                break
            self.ents.append([o, fl, plain[o + 15:o + 15 + kl], plain[o + 15 + kl:o + tot], (hi << 32) | lo])
            o += tot
        self.cauda = plain[o:]
        self.por_chave = {e[2]: e for e in self.ents}

    def texto(self, chave):
        v = self.por_chave[chave.encode()][3]
        j = v.find(b'\x00')
        return v[j + 1:].rstrip(b'\x00').decode('utf-8')

    def montar(self, novos=None):
        """novos: {chave(str): texto(str)}. Mantém o id e o terminador de cada valor."""
        vals = {}
        for chave, texto in (novos or {}).items():
            v = self.por_chave[chave.encode()][3]
            j = v.find(b'\x00')
            assert j >= 0 and v.endswith(b'\x00'), chave
            vals[chave.encode()] = v[:j + 1] + texto.encode('utf-8') + b'\x00'
        novo_off, cur = {}, self.base
        for e in self.ents:
            novo_off[e[0]] = cur
            cur += 15 + len(e[2]) + len(vals.get(e[2], e[3]))
        m = lambda p: novo_off[p] if p else 0
        ht = bytearray(self.plain[43:self.base])
        for b in range(self.hc):
            p = (ht[b * 5] << 32) | struct.unpack_from('<I', ht, b * 5 + 1)[0]
            if p:
                p = m(p)
                ht[b * 5] = p >> 32
                struct.pack_into('<I', ht, b * 5 + 1, p & 0xFFFFFFFF)
        corpo = bytearray()
        for e in self.ents:
            v = vals.get(e[2], e[3])
            nx = m(e[4])
            corpo += struct.pack('<IBBIBI', 15 + len(e[2]) + len(v), e[1], len(e[2]), len(v), nx >> 32, nx & 0xFFFFFFFF)
            corpo += e[2] + v
        return self.plain[:43] + bytes(ht) + bytes(corpo) + self.cauda


# ---------------------------------------------------------------- remontagem do volume
def frame_do_tamanho(dados, tamanho):
    """Compacta em zstd e completa com um frame "skippable" até o tamanho exato (folga 0 ou >= 8)."""
    tentativas = []
    for nivel in (19, 22, 16, 12, 9, 6, 3):
        f = zstd.compress(dados, level=nivel)
        folga = tamanho - len(f)
        tentativas.append((nivel, folga))
        if folga == 0 or folga >= 8:
            if folga:
                f += SKIPPABLE + struct.pack('<I', folga - 8) + b'\x00' * (folga - 8)
            assert len(f) == tamanho
            assert zstd.decompress(f) == dados, 'frame remontado não volta igual'
            return f, nivel, folga
    raise ValueError('não cabe no espaço original: %r' % tentativas)


def remontar_volume(vol, parte, local, comp, frame):
    payload = vol[:local] + frame + vol[local + comp:len(vol) - 16]
    assert len(payload) == len(vol) - 16
    h = xxh64(payload)
    novo = payload + b'SSRC' + struct.pack('<I', parte['idx']) + struct.pack('<Q', h)
    assert len(novo) == len(vol)
    return novo, h


def rodape(payload, parte):
    h = xxh64(bytes(payload))
    return bytes(payload) + b'SSRC' + struct.pack('<I', parte['idx']) + struct.pack('<Q', h), h


# ---------------------------------------------------------------- JSON dos story.db
# O jogo grava o JSON com os separadores padrão e UTF-8 cru, mas escapa estes três espaços.
_ESCAPES_JSON = {'　': '\\u3000', ' ': '\\u00a0', '​': '\\u200b'}


def json_story(obj):
    """Serializa como o original (ida e volta exata nos 2.947 registros dos 27 story.db do build 196)."""
    import json
    s = json.dumps(obj, ensure_ascii=False)
    for a, b in _ESCAPES_JSON.items():
        s = s.replace(a, b)
    return s


def etag_com(etag, manifest_bytes):
    linhas = etag.split(b'\r\n')
    linhas[2] = str(xxh64(manifest_bytes)).encode()
    linhas[3] = str(len(manifest_bytes)).encode()
    return b'\r\n'.join(linhas)
