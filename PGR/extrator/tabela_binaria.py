"""Leitor das tabelas binárias (.tab.bytes) do PGR, para converter em CSV.

Formato estudado no pacote público pgr-assets 3.1.5. Configurado para a
versão 4.x do cliente: números "fix" no estilo novo (>= 3.3) e pool de
strings (>= 3.6), com offsets do pool em i32 fixo (>= 4.5) ou LEB128.
"""
import csv
import struct
from decimal import Decimal

MAX_I32 = 2_147_483_647


class ErroTabela(Exception):
    pass


class Leitor:
    def __init__(self, buf: bytes):
        self.b = buf
        self.pos = 0
        self.usar_pool = False
        self.pool_cb = None

    def u8(self):
        v = self.b[self.pos]; self.pos += 1; return v

    def i32(self):
        v = struct.unpack_from('<i', self.b, self.pos)[0]; self.pos += 4; return v

    def leb(self):
        r = s = 0
        while True:
            x = self.b[self.pos]; self.pos += 1
            r |= (x & 0x7F) << s
            if not x & 0x80:
                return r
            s += 7

    def int(self):
        x = self.leb()
        return x if x <= MAX_I32 else -(((~x) & MAX_I32) + 1)

    def bool(self):
        return self.u8() == 1

    def str(self, pool=None):
        if pool is True or (pool is None and self.usar_pool):
            i = self.int()
            return self.pool_cb(i) if self.pool_cb else ''
        fim = self.b.index(0, self.pos)
        s = self.b[self.pos:fim].decode('utf-8'); self.pos = fim + 1
        return s

    def float(self):
        x = self.int()
        return 0.0 if x == 0 else x / 10_000

    def fix(self):
        n = Decimal(self.leb())
        if n == 0:
            return 0
        sh = self.u8()
        n = n.scaleb(-(sh & 0x7F))
        return -n if sh & 0x80 else n

    def lista(self, f):
        return [f() for _ in range(self.int())]

    def dic(self, fk, fv):
        d = {}
        for _ in range(self.int()):
            k = fk(); d[k] = fv()
        return d

    def por_tipo(self, t):
        f2 = lambda: [self.fix(), self.fix()]
        f3 = lambda: [self.fix(), self.fix(), self.fix()]
        f4 = lambda: [self.fix(), self.fix(), self.fix(), self.fix()]
        m = {
            1: self.bool, 2: self.str, 3: self.fix,
            4: lambda: self.lista(self.str), 5: lambda: self.lista(self.bool),
            6: lambda: self.lista(self.int), 7: lambda: self.lista(self.float),
            8: lambda: self.lista(self.fix),
            9: lambda: self.dic(self.str, self.str), 10: lambda: self.dic(self.int, self.int),
            11: lambda: self.dic(self.int, self.str), 12: lambda: self.dic(self.str, self.int),
            13: lambda: self.dic(self.int, self.float),
            14: self.int, 15: self.float, 16: f2, 17: f3, 18: f4,
            19: lambda: self.lista(f2), 20: lambda: self.lista(f3), 21: lambda: self.lista(f4),
        }
        if t not in m:
            raise ErroTabela(f'tipo de coluna desconhecido: {t}')
        return m[t]()


class Coluna:
    def __init__(self, nome, tipo):
        self.nome, self.tipo = nome, tipo
        self.tam = 0          # maior lista / maior chave int
        self.chaves = []      # chaves de dicionários com chave string
        self._vistas = set()

    def dic(self): return 9 <= self.tipo <= 13
    def dic_int(self): return self.tipo in (10, 11, 13)
    def lista_vet(self): return 19 <= self.tipo <= 21
    def lista(self): return 4 <= self.tipo <= 8 or 16 <= self.tipo <= 21


class Tabela:
    def __init__(self, buf: bytes):
        r = self.r = Leitor(buf)
        r.pool_cb = self._str_pool
        self.offsets = []
        self.pool_cols = set()
        self.pool_ini = 0
        # cabeçalho
        self.info_len = r.i32()
        self.colunas = []
        for _ in range(r.int()):
            t = r.int(); n = r.str(False)
            self.colunas.append(Coluna(n, t))
        self.pk_len = 0
        self.pk = ''
        if r.bool():
            self.pk = self.colunas[r.int()].nome
            self.pk_len = r.int()
        self.row_len = r.int()
        self.n_linhas = r.int()
        self.cont_len = r.int()
        self._ler_pool()
        self.linhas = []
        if self.cont_len and self.n_linhas:
            r.pos = 4 + self.info_len + self.pk_len + self.row_len
            self.linhas = [self._linha(i) for i in range(self.n_linhas)]

    def _ler_pool(self):
        r = self.r
        if not self.cont_len:
            return
        base = 4 + self.info_len + self.pk_len + self.row_len + self.cont_len
        r.pos = base
        try:
            head = r.i32()
        except struct.error:
            return
        if head <= 0:
            return
        ncol = r.int()
        if ncol <= 0:
            return
        n_str = r.int(); col_len = r.int(); off_len = r.int()
        self.pool_ini = base + head + 4 + col_len + off_len
        if col_len <= 0:
            return
        for _ in range(ncol):
            self.pool_cols.add(r.int() + 1)
        if off_len <= 0:
            return
        if off_len == n_str * 4:
            self.offsets = [r.i32() for _ in range(n_str)]
        else:
            self.offsets = [r.int() for _ in range(n_str)]

    def _str_pool(self, i):
        if i + 1 > len(self.offsets):
            return ''
        ini = 0 if i <= 0 else self.offsets[i - 1]
        atual = self.r.pos
        self.r.pos = self.pool_ini + ini
        s = self.r.str(False)
        self.r.pos = atual
        return s

    def _linha(self, idx):
        r = self.r; linha = []
        for j, c in enumerate(self.colunas):
            r.usar_pool = (j + 1) in self.pool_cols
            try:
                v = r.por_tipo(c.tipo)
            except Exception as e:
                raise ErroTabela(f'coluna {c.nome}, linha {idx}: {e!r}') from e
            linha.append(v)
            if c.dic_int():
                if v:
                    c.tam = max(c.tam, *v.keys())
            elif c.dic():
                for k in v:
                    if k not in c._vistas:
                        c._vistas.add(k); c.chaves.append(k)
            elif c.lista():
                c.tam = max(c.tam, len(v))
        return linha

    def valida(self):
        return bool(self.colunas) and all(c.nome and c.nome.isascii() and c.nome.isprintable() for c in self.colunas)

    def cabecalho(self):
        for c in self.colunas:
            if c.tam > 0:
                yield from (f'{c.nome}[{i}]' for i in range(c.tam))
            elif c.dic():
                yield from (f'{c.nome}[{k}]' for k in c.chaves)
            else:
                yield c.nome

    def celulas(self, linha):
        for c, v in zip(self.colunas, linha):
            if c.dic_int():
                for i in range(c.tam):
                    yield v.get(i + 1, '')
            elif c.tam > 0:
                for i in range(c.tam):
                    if i >= len(v):
                        yield ''
                    elif c.lista_vet():
                        yield ';'.join(str(x) for x in v[i])
                    else:
                        yield v[i]
            elif c.dic():
                for k in c.chaves:
                    yield v.get(k, '')
            else:
                yield v

    def para_csv(self, f):
        w = csv.writer(f, lineterminator='\n')
        w.writerow(self.cabecalho())
        for l in self.linhas:
            w.writerow(self.celulas(l))
