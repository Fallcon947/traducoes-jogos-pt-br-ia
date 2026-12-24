"""Memória de tradução: resolve sem tradutor o que já tem tradução em textos/ (comum a todos os jogos).

Para cada texto EN:
  exato   – o mesmo texto EN já está traduzido em algum lugar de textos/ (vale a tradução mais usada);
  manter  – não se traduz (a função `manter` do jogo: só marcações, números, nomes próprios...);
  modelo  – o texto só difere em variáveis (números, {0}, tags...) de um texto já traduzido; as variáveis
            são recolocadas na tradução. Só com `variaveis` (regex das variáveis do jogo). Com `mesma_ordem`,
            só vale o modelo em que todas as traduções trazem as mesmas variáveis do EN, na mesma ordem.
O resto fica "novo" e vai para o tradutor.

Como módulo:  m = Memoria(pares, manter=f, variaveis=RE); m.sugerir(en) -> (tipo, pt) ou (None, None)
"""
import collections


class Memoria:
    def __init__(self, pares, manter=None, variaveis=None, mesma_ordem=False):
        votos_ex = collections.defaultdict(collections.Counter)
        for en, pt in pares:
            if pt and pt != en:
                votos_ex[en][pt] += 1
        self.exato = {en: c.most_common(1)[0][0] for en, c in votos_ex.items()}
        self.manter = manter
        self.variaveis = variaveis
        self.modelos = {}
        if variaveis is None:
            return
        # modelos: só pares em que cada variável do EN aparece, na mesma ordem relativa, no PT
        votos, recusados = collections.defaultdict(collections.Counter), set()
        for en, pt in self.exato.items():
            mod, vs = self._modelo(en)
            if not vs:
                continue
            if mesma_ordem and variaveis.findall(pt) != vs:
                recusados.add(mod)
                continue
            # as variáveis do PT são achadas pela mesma regex: uma busca de texto simples acharia o "5" de
            # "5 vezes" dentro de uma cor ("#6AA5E2"), que a regex do jogo não trata como variável
            pos, partes, k = 0, [], 0
            for m in variaveis.finditer(pt):
                if k < len(vs) and m.group(0) == vs[k]:
                    partes += [pt[pos:m.start()], f'\x01{k}\x01']
                    pos, k = m.end(), k + 1
            ok, ptm = k == len(vs), ''.join(partes) + pt[pos:]
            if ok:
                votos[mod][ptm] += 1
        self.modelos = {m: c.most_common(1)[0][0] for m, c in votos.items() if m not in recusados}

    def _modelo(self, en):
        return self.variaveis.sub('\x00', en), self.variaveis.findall(en)

    def sugerir(self, en):
        if en in self.exato:
            return 'exato', self.exato[en]
        if self.manter and self.manter(en or ''):
            return 'manter', en
        if self.variaveis is not None:
            mod, vs = self._modelo(en)
            if vs and mod in self.modelos:
                pt = self.modelos[mod]
                for k, v in enumerate(vs):
                    pt = pt.replace(f'\x01{k}\x01', v)
                if '\x01' not in pt:
                    return 'modelo', pt
        return None, None
