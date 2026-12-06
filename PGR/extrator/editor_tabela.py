"""Troca strings dentro de tabelas binárias (.tab.bytes) do PGR sem reconstruir o resto.

Só as strings mudam (no pool de strings ou dentro das linhas); ids, números,
índices e chave primária são copiados byte a byte. Os tamanhos e offsets
afetados (offsets das linhas, tamanho do conteúdo, offsets do pool) são
recalculados.

    novo = substituir_celulas(buf, lambda linha, coluna, valor: "texto novo" if ... else None)

Sem trocas, a saída tem que ser idêntica à entrada (ver testar_ida_volta).
"""
import struct
from tabela_binaria import Leitor


def leb(n: int) -> bytes:
    if n < 0:
        n &= 0xFFFFFFFF          # ints negativos: complemento de 2 em 32 bits
    out = bytearray()
    while True:
        b = n & 0x7F; n >>= 7
        if n:
            out.append(b | 0x80)
        else:
            out.append(b); return bytes(out)


class _LeitorSpans(Leitor):
    """Leitor que anota a posição de cada string inline lida."""
    def __init__(self, buf):
        super().__init__(buf)
        self.spans = []

    col = -1
    elem = 0          # posição da string dentro de uma coluna lista
    ultimo_int = None # última chave int lida (colunas dicionário int -> str)

    def int(self):
        v = super().int(); self.ultimo_int = v; return v

    def str(self, pool=None):
        ini = self.pos
        sub = (self.elem, self.ultimo_int); self.elem += 1
        if pool is True or (pool is None and self.usar_pool):
            i = self.int()
            self.spans.append((ini, self.pos, i, True, self.col, sub))   # índice do pool
            return self.pool_strs[i] if 0 <= i < len(self.pool_strs) else ''
        s = super().str(False)
        self.spans.append((ini, self.pos, s, False, self.col, sub))      # [ini, fim) inclui o \0
        return s


def _nome_celula(nome, tipo, sub):
    """Nome da célula como no CSV: Params[2] (dicionário int->str), Lista[0] (lista)."""
    if tipo in (10, 11, 13):          # chave k do binário = coluna [k-1] do CSV (tabela_binaria.celulas)
        return f'{nome}[{sub[1] - 1}]'
    if tipo == 4:
        return f'{nome}[{sub[0]}]'
    return nome


def _ler_cabecalho(r: Leitor):
    info_len = r.i32()
    ini = r.pos
    cols = []
    for _ in range(r.int()):
        t = r.int(); n = r.str(False); cols.append((t, n))
    tem_pk = r.bool()
    pk_idx = pk_len = None
    if tem_pk:
        pk_idx = r.int(); pk_len = r.int()
    row_len = r.int(); n_linhas = r.int(); cont_len = r.int()
    assert r.pos == ini + info_len, 'tamanho do cabeçalho inesperado'
    return dict(info_len=info_len, cols=cols, tem_pk=tem_pk, pk_idx=pk_idx, pk_len=pk_len or 0,
                row_len=row_len, n=n_linhas, cont_len=cont_len)


def _montar_cabecalho(h, row_len, cont_len) -> bytes:
    b = bytearray(leb(len(h['cols'])))
    for t, n in h['cols']:
        b += leb(t) + n.encode('utf-8') + b'\0'
    b.append(1 if h['tem_pk'] else 0)
    if h['tem_pk']:
        b += leb(h['pk_idx']) + leb(h['pk_len'])
    b += leb(row_len) + leb(h['n']) + leb(cont_len)
    return struct.pack('<i', len(b)) + bytes(b)


def _ler_pool(buf, base):
    """Devolve dict com a estrutura do pool, ou None se não houver pool."""
    r = Leitor(buf); r.pos = base
    if base + 4 > len(buf):
        return None
    head = r.i32()
    ini_campos = r.pos
    if head <= 0:
        return None
    ncol = r.int()
    if ncol <= 0:
        return None
    n_str = r.int(); col_len = r.int(); off_len = r.int()
    assert r.pos == ini_campos + head
    cols_bytes = buf[r.pos:r.pos + col_len]; r.pos += col_len
    i32 = off_len == n_str * 4
    offs = [r.i32() for _ in range(n_str)] if i32 else [r.int() for _ in range(n_str)]
    assert r.pos == ini_campos + head + col_len + off_len
    ini_str = r.pos
    strs = []
    ant = 0
    for o in offs:
        seg = buf[ini_str + ant:ini_str + o]
        assert seg.endswith(b'\0'), 'string do pool sem terminador'
        strs.append(seg[:-1].decode('utf-8'))
        ant = o
    fim = ini_str + (offs[-1] if offs else 0)
    return dict(ncol=ncol, cols_bytes=cols_bytes, i32=i32, strs=strs, fim=fim)


def _montar_pool(p, strs) -> bytes:
    corpo = bytearray(); offs = []
    for s in strs:
        corpo += s.encode('utf-8') + b'\0'; offs.append(len(corpo))
    if p['i32']:
        offb = b''.join(struct.pack('<i', o) for o in offs)
    else:
        offb = b''.join(leb(o) for o in offs)
    campos = leb(p['ncol']) + leb(len(strs)) + leb(len(p['cols_bytes'])) + leb(len(offb))
    return struct.pack('<i', len(campos)) + campos + p['cols_bytes'] + offb + bytes(corpo)


def substituir_celulas(buf: bytes, troca, contagem=None) -> bytes:
    """troca(i_linha, nome_coluna, valor) -> str | None: texto novo de uma célula (None = mantém).
    nome_coluna como no CSV (Params[2], Name...). Uma string do pool não é alterada no lugar (pode ser
    compartilhada com outras células, inclusive chaves internas): a célula passa a apontar para uma string
    nova acrescentada ao fim do pool. Ids, números e o resto da tabela são copiados byte a byte."""
    r = Leitor(buf)
    h = _ler_cabecalho(r)
    pos_pk = 4 + h['info_len']
    pos_rows = pos_pk + h['pk_len']
    pos_cont = pos_rows + h['row_len']
    base_pool = pos_cont + h['cont_len']
    pool = _ler_pool(buf, base_pool)
    pool_cols = set()
    if pool:
        rc = Leitor(pool['cols_bytes'])
        while rc.pos < len(pool['cols_bytes']):
            pool_cols.add(rc.int() + 1)

    rs = _LeitorSpans(buf)
    rs.pool_strs = pool['strs'] if pool else []
    rs.pos = pos_cont
    novo_cont = bytearray(); fins = []
    tipos = [t for t, _ in h['cols']]
    nomes = [n for _, n in h['cols']]
    extras = []; idx_extra = {}          # strings novas do pool
    n_pool = len(rs.pool_strs)
    if h['cont_len'] and h['n']:
        for i in range(h['n']):
            ini_linha = rs.pos; rs.spans = []
            for j, t in enumerate(tipos):
                rs.usar_pool = (j + 1) in pool_cols
                rs.col = j; rs.elem = 0
                rs.por_tipo(t)
            fim_linha = rs.pos
            cur = ini_linha
            for a, b, s, eh_pool, j, sub in rs.spans:
                novo_cont += buf[cur:a]; cur = b
                orig = (rs.pool_strs[s] if 0 <= s < n_pool else None) if eh_pool else s
                novo = troca(i, _nome_celula(nomes[j], tipos[j], sub), orig) if orig is not None else None
                if novo is None or novo == orig:
                    novo_cont += buf[a:b]
                    continue
                if eh_pool:
                    if novo not in idx_extra:
                        idx_extra[novo] = n_pool + len(extras); extras.append(novo)
                    novo_cont += leb(idx_extra[novo])
                else:
                    novo_cont += novo.encode('utf-8') + b'\0'
                if contagem is not None:
                    contagem['células'] += 1
            novo_cont += buf[cur:fim_linha]
            fins.append(len(novo_cont))
        assert rs.pos == base_pool, 'conteúdo não terminou onde o cabeçalho indica'
    else:
        novo_cont = bytearray(buf[pos_cont:base_pool])

    novo_rows = b''.join(leb(f) for f in fins) if fins else buf[pos_rows:pos_cont]
    if pool and extras:
        novo_pool = _montar_pool(pool, pool['strs'] + extras) + buf[pool['fim']:]
    else:
        novo_pool = buf[base_pool:]
    cab = _montar_cabecalho(h, len(novo_rows), len(novo_cont))
    return cab + buf[pos_pk:pos_rows] + novo_rows + bytes(novo_cont) + novo_pool


def testar_ida_volta(buf: bytes) -> bool:
    return substituir_celulas(buf, lambda i, col, v: None) == buf
