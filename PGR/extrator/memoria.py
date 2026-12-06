"""Memória de tradução: resolve sem tradutor o que já tem tradução em textos/.

Para cada texto EN:
  exato   – o mesmo texto EN já está traduzido em algum lugar de textos/ (vale a tradução mais usada);
  modelo  – o texto só difere em variáveis (números, {0}, %s, tags, 【kuroname】) de um texto
            já traduzido; as variáveis são recolocadas na tradução;
  manter  – não se traduz (só nomes próprios, onomatopeias, pontuação, números, códigos).
O resto fica "novo" e vai para o tradutor.

Como módulo:  m = Memoria(); m.sugerir(en, nomes) -> (tipo, pt) ou (None, None)
"""
import collections, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import textos as T

RAIZ = T.RAIZ

# variáveis: tags, placeholders, 【...】, números (com . , : %)
RE_VAR = re.compile(r'<[^<>]+>|\{\d+\}|%[sd]|【[^】]*】|\d+(?:[.,:]\d+)*%?')
ONOMATOPEIAS = {'ah', 'ahh', 'oh', 'ohh', 'hmm', 'hm', 'mm', 'mmm', 'hmph', 'huh', 'uh', 'um', 'umm', 'ugh',
                'eh', 'heh', 'hehe', 'haha', 'hahaha', 'ha', 'tsk', 'tch', 'ow', 'argh', 'aah', 'ahem',
                'phew', 'whoa', 'wah', 'eek', 'gah', 'grr', 'zzz', 'shh', 'psst', 'ooh', 'aha', 'nn', 'ngh'}
RE_SO_SIMBOLOS = re.compile(r'^[\W\d_]*$')


def _modelo(en):
    vs = RE_VAR.findall(en)
    return RE_VAR.sub('\x00', en), vs


class Memoria:
    def __init__(self):
        votos_ex = collections.defaultdict(collections.Counter)
        for _, _, _, _, en, pt, _ in T.entradas():
            if pt and pt != en:
                votos_ex[en][pt] += 1
        self.exato = {en: c.most_common(1)[0][0] for en, c in votos_ex.items()}
        # modelos: só pares em que cada variável do EN aparece, na mesma ordem relativa, no PT
        votos = collections.defaultdict(collections.Counter)
        for en, pt in self.exato.items():
            mod, vs = _modelo(en)
            if not vs:
                continue
            pos, ptm, ok = 0, pt, True
            for k, v in enumerate(vs):
                p = ptm.find(v, pos)
                if p < 0:
                    ok = False; break
                ptm = ptm[:p] + f'\x01{k}\x01' + ptm[p + len(v):]; pos = p + len(f'\x01{k}\x01')
            if ok:
                votos[mod][ptm] += 1
        self.modelos = {m: c.most_common(1)[0][0] for m, c in votos.items()}

    def sugerir(self, en, nomes=()):
        if en in self.exato:
            return 'exato', self.exato[en]
        if manter_original(en, nomes):
            return 'manter', en
        mod, vs = _modelo(en)
        if vs and mod in self.modelos:
            pt = self.modelos[mod]
            for k, v in enumerate(vs):
                pt = pt.replace(f'\x01{k}\x01', v)
            if '\x01' not in pt:
                return 'modelo', pt
        return None, None


def manter_original(en, nomes=()):
    """Texto que não se traduz: só símbolos/números, onomatopeia, ou só nome(s) próprio(s)."""
    s = RE_VAR.sub(' ', en).strip()
    if RE_SO_SIMBOLOS.match(s):
        return True
    palavras = re.findall(r"[A-Za-z][A-Za-z'.-]*", s)
    if palavras and all(p.lower().strip(".'-") in ONOMATOPEIAS for p in palavras):
        return True
    limpo = re.sub(r'[\s.!?…,~—-]+', ' ', s).strip()
    return bool(limpo) and limpo in nomes


def nomes_proprios():
    """Nomes de quem fala nas cenas + termos do glossário mantidos em inglês."""
    import glossario
    n = {l[3] for ls in T.cenas().values() for l in ls if l[3]}
    n |= {g['termo'] for g in glossario.carregar() if g['termo'] == g['traducao']}
    return {x for x in n if x and not re.search(r'\b(Child|Man|Woman|Soldier|Voice|Guard|Girl|Boy)\b', x)}
