"""Lotes de tradução do PGR sobre textos/. Os comandos são os de ../common/lotes.py (os mesmos em todos os
jogos); aqui fica só como o PGR guarda os textos: arquivo > container > linha > coluna = [EN, PT].

Uso (a partir de PGR/): python extrator/lotes.py <comando>; veja a lista com "python extrator/lotes.py ajuda".
  resumo, estado, glossario, novo, revisar, importar, ver, formatar   (comuns)
  importar-por-linha <arquivo.json>
      correções de falas específicas da história: {cena: {Id: {coluna: PT}}} (revisão por contexto).
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(1, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
import textos as T  # noqa: E402
from common import integridade as I  # noqa: E402
from common import lotes as L  # noqa: E402


class PGR(L.Jogo):
    NOME = 'Punishing: Gray Raven'
    RAIZ = T.RAIZ
    CAMPOS = ('chave', 'linha', 'col')
    NOTA_ESTADO = ('Pendentes incluem marcadores e nomes que talvez fiquem em inglês; a memória dos lotes '
                   'marca esses como "manter". Para traduzir um arquivo ou tabela: '
                   '`python extrator/lotes.py novo <qtd> <arquivo>`.')
    NOME_PARTE = 'tabela'

    def gravar(self, arq, dados):
        T.gravar(os.path.join(T.TEXTOS, arq), dados)

    def formatar(self, dados):
        return T.formatar(dados)

    def celulas(self, arq, dados=None):
        r = []
        for chave, cont in (dados or self.ler(arq)).items():
            for k, lin in cont.items():
                if k.startswith('_'):
                    continue
                for col, v in lin.items():
                    if not col.startswith('_'):
                        r.append(dict(arq=arq, chave=chave, linha=k, col=col, en=v[0], pt=v[1],
                                      quem=lin.get('_quem', '')))
        return r

    def valor(self, dados, x):
        return dados.get(x['chave'], {}).get(str(x['linha']), {}).get(x['col'])

    def area(self, arq):
        return '/'.join(arq.split('/')[:2]) if arq.startswith(('historia/', 'interface/telas')) else arq.split('/')[0]

    def grupo(self, x):
        return f"{x['arq']} | {x['chave']}"

    def rotulo(self, x):
        return x.get('quem') or x['col']

    def parte(self, x):
        return x['chave'].rsplit('/', 1)[-1]

    def memoria(self):
        from memoria import Memoria
        return Memoria(self.pares())


JOGO = PGR()


def itens_com_pt(nome):
    return L.itens_com_pt(JOGO, nome)


def importar_por_linha(args):
    """{cena: {Id: {coluna: PT}}}: cena = nome do container sem extensão (ex.: moviezx00101ba; nas cenas no formato
    novo, movie<id> ou <id>) ou a tabela de falas de batalha (ex.: movietalk000006, em combate/)."""
    L.conferir_branch(JOGO, 'importar')
    arquivo = args[0]
    onde = {}
    for arq in JOGO.arquivos('historia/') + JOGO.arquivos('combate/'):
        for chave in JOGO.ler(arq):
            if arq.startswith('combate/') and '/fightmovietalknew/' not in chave:
                continue
            base = os.path.basename(chave).split('.')[0]
            onde[base] = (arq, chave)
            if '/client/movie/drama/' in chave:
                onde['movie' + base] = (arq, chave)
    itens, falta = [], 0
    with open(arquivo, encoding='utf-8') as f:
        for cena, linhas in json.load(f).items():
            if cena.startswith('_'):
                continue                  # marcas (ex.: "_batalha": "revisada")
            if cena not in onde:
                falta += 1
                continue
            arq, chave = onde[cena]
            for k, cols in linhas.items():
                for col, pt in cols.items():
                    itens.append(dict(arq=arq, chave=chave, linha=str(k), col=col, en=None, pt=pt))
    I.recusar_corrompidos(os.path.basename(arquivo), [dict(id=f"{x['chave']}/{x['linha']}", chave=x['col'], en='',
                                                           pt=x['pt']) for x in itens if x['pt']])
    cont = L.gravar_mudancas(JOGO, itens, conferir_en=False)
    print(os.path.basename(arquivo), dict(cont), '| cenas não encontradas:', falta)


if __name__ == '__main__':
    L.main(JOGO, {'importar-por-linha': importar_por_linha}, L.__doc__ + __doc__)
