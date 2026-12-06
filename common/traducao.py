"""traducao.json: versão da tradução e última versão do jogo traduzida (lido pelo launcher).

Cada pasta de jogo tem um traducao.json com:
  traducao       versão da tradução (ex.: "1.0");
  jogo           última versão do jogo para a qual o pacote foi montado, no formato que o launcher lê
                 da instalação (PGR: "4.9.1", de version.json; CZN: "build 196", do manifest.ssra);
  atualizado_em  data (AAAA-MM-DD) em que "jogo" foi gravado;
  conteudo       uma linha sobre o que está traduzido (aparece na tela do jogo).

Os montadores chamam registrar_jogo() ao gravar o pacote. A versão da tradução muda só à mão, em release.
"""
import datetime
import json
import os


def caminho(raiz):
    return os.path.join(raiz, 'traducao.json')


def ler(raiz):
    p = caminho(raiz)
    if not os.path.exists(p):
        return {}
    with open(p, encoding='utf-8') as f:
        return json.load(f)


def registrar_jogo(raiz, versao_jogo):
    """Grava em <raiz>/traducao.json a versão do jogo usada na montagem e a data de hoje."""
    dados = ler(raiz)
    dados['jogo'] = versao_jogo
    dados['atualizado_em'] = datetime.date.today().isoformat()
    ordem = ['traducao', 'jogo', 'atualizado_em', 'conteudo']
    dados = {k: dados[k] for k in ordem if k in dados} | {k: v for k, v in dados.items() if k not in ordem}
    with open(caminho(raiz), 'w', encoding='utf-8', newline='\n') as f:
        json.dump(dados, f, ensure_ascii=False, indent=2)
        f.write('\n')
    print(f'traducao.json: jogo {versao_jogo}')
