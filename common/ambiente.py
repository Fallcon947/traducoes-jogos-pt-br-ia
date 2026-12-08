"""Configuração local de cada máquina: variáveis de ambiente, com um `.env` opcional na raiz do repositório.

O `.env` não vai para o git (veja `.gitignore`); copie `.env.example` e preencha. Uma variável já
definida no ambiente tem prioridade sobre o `.env`.
"""
import os

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def _carregar_env():
    caminho = os.path.join(RAIZ, '.env')
    if not os.path.exists(caminho):
        return
    with open(caminho, encoding='utf-8') as f:
        linhas = f.read().splitlines()
    for linha in linhas:
        linha = linha.strip()
        if not linha or linha.startswith('#') or '=' not in linha:
            continue
        chave, valor = linha.split('=', 1)
        os.environ.setdefault(chave.strip(), valor.strip().strip('"').strip("'"))


_carregar_env()


def valor(variavel):
    """Valor obrigatório de uma variável (por exemplo, chaves de cifra que não vão para o repositório)."""
    v = os.environ.get(variavel)
    if not v:
        raise SystemExit(f'Defina {variavel} no ambiente ou no .env da raiz (veja .env.example).')
    return v


def pasta(variavel, argumento=None):
    """Pasta passada como argumento ou, na falta dele, a da variável de ambiente."""
    valor = argumento or os.environ.get(variavel)
    if not valor:
        raise SystemExit(f'Passe a pasta como argumento ou defina {variavel} '
                         f'(no ambiente ou num .env na raiz, a partir de .env.example).')
    return valor
