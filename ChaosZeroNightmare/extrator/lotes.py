"""Lotes de tradução do CZN sobre textos/. Os comandos são os de ../common/lotes.py (os mesmos em todos os
jogos); aqui fica só como o CZN guarda os textos: arquivo > chave = [EN, PT, quem fala].

Uso (a partir de ChaosZeroNightmare/): python extrator/lotes.py <comando>; lista com "python extrator/lotes.py ajuda".
Sem prefixo, o "novo" segue a ordem de prioridade (ORDEM): interface (ui_* antes), história principal, outras
histórias, cenas, tabelas. O legado (textos/legado/, chaves enact@) não entra em lotes nem no QA: o jogo não usa
esses textos (teste D).
"""
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(1, os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
import textos as T  # noqa: E402
from common import lotes as L  # noqa: E402
from common.memoria import Memoria  # noqa: E402

# Nada a traduzir: só marcações, números, pontuação ou placeholders.
RE_VAZIO = re.compile(r'^(?:<[^>]*>|\{[^}]*\}|#[a-z_]+#|\[/?[a-z]{0,3}\]|\$[^$\s]+\$|[\W\d_])*$')

# Números inteiros ou decimais fora de códigos (c_1021, #4C9F83): as variáveis dos modelos da memória.
RE_NUMERO = re.compile(r'(?<![\w.,])\d+(?:[.,]\d+)*(?!\w)')


class CZN(L.Jogo):
    NOME = 'Chaos Zero Nightmare'
    RAIZ = T.RAIZ
    CAMPOS = ('chave',)
    IGNORAR = ('legado/',)
    ORDEM = ('interface/ui_', 'interface/', 'historia/story_main', 'historia/', 'cenas/', 'tabelas/')
    NOTA_ESTADO = ('O legado (`textos/legado/`) fica de fora: o jogo não usa esses textos. Para traduzir um arquivo: '
                   '`python extrator/lotes.py novo <qtd> <arquivo>`.')

    def gravar(self, arq, dados):
        T.gravar(os.path.join(T.TEXTOS, arq), dados)

    def formatar(self, dados):
        return T.formatar(dados)

    def celulas(self, arq, dados=None):
        return [dict(arq=arq, chave=k, en=v[0], pt=v[1], quem=v[2] if len(v) > 2 else '')
                for k, v in (dados or self.ler(arq)).items()]

    def valor(self, dados, x):
        return dados.get(x['chave'])

    def memoria(self):
        return Memoria(self.pares(), manter=RE_VAZIO.match, variaveis=RE_NUMERO, mesma_ordem=True)


JOGO = CZN()
IGNORAR = CZN.IGNORAR


def itens_com_pt(nome):
    return L.itens_com_pt(JOGO, nome)


def importar_revisao(args):
    """importar-revisao <arquivo>: grava em textos/ as correções da revisão por contexto, {chave: PT}
    (contexto/revisao/<parte>/<capítulo>.json; veja extrator/revisar.py). O arquivo fica: marca o capítulo como
    revisado."""
    if not args:
        sys.exit('uso: python extrator/lotes.py importar-revisao contexto/revisao/<parte>/<capítulo>.json')
    L.conferir_branch(JOGO, 'importar')
    import json
    from common import integridade as I
    with open(args[0], encoding='utf-8') as f:
        corr = json.load(f)
    onde = {}
    for arq in JOGO.arquivos('historia/') + JOGO.arquivos('tabelas/story.json'):
        for k, v in JOGO.ler(arq).items():
            onde[k] = (arq, v[0])
    falta = [k for k in corr if k not in onde]
    if falta:
        sys.exit(f'{len(falta)} chave(s) não encontradas em textos/: {", ".join(falta[:10])}')
    itens = [dict(id=k, arq=onde[k][0], chave=k, en=onde[k][1], pt=pt) for k, pt in corr.items()]
    I.recusar_corrompidos(os.path.basename(args[0]), itens)
    print(os.path.basename(args[0]), dict(L.gravar_mudancas(JOGO, itens)))


if __name__ == '__main__':
    L.main(JOGO, {'importar-revisao': importar_revisao}, L.__doc__ + __doc__)
