"""Monta o pacote da tradução do CZN a partir de textos/ (Python 3.14; só lê a pasta do jogo).

Uso: python extrator/montar.py "<pasta do jogo>" [--textos <pasta>] [--saida <pasta>] [--ignorar-qa]

Gera, por padrão em ChaosZeroNightmare/: manifest.json, payload/objects/ e pacote.json (resumo). Depois, publique
pelo launcher/release.py (preparar, pacote, publicar): o launcher aceita o pacote pelo catálogo assinado.

O que entra:
- text/en/text.db: os textos de interface/, tabelas/ e cenas/ com PT diferente do EN. O arquivo precisa manter
  o tamanho exato; a folga vai como espaços no fim de um texto legado (enact@, não usado pelo jogo: teste D).
  Se o PT não couber, os 17.549 textos legados são esvaziados (~917 KB); se ainda não couber, o script para
  e diz quantos bytes faltam;
- db/*@story.db: as falas de historia/ com PT diferente do EN vão para text_en. Cada registro mantém o
  tamanho: os outros idiomas (ja/zht/zhs) das falas traduzidas são esvaziados (pacote.reescrever_story).
- quebras de linha (<br>) nos grupos de telas.json que o jogo cortaria no meio da palavra (quebra.py). Entram só no
  pacote: textos/ continua sem elas.

Conferências antes de gravar:
- o EN de cada texto traduzido tem de ser o EN atual do jogo (senão, reextraia com extrair_textos.py);
- as marcações (<...>, {...}, #xx#, [c]/[fc]/[/]) do PT têm de ser as mesmas do EN (--ignorar-qa pula).
"""
import os
import sys

import pacote
import config_jogo
import quebra
import ssra
import textos as T
from qa import marcas   # mesmas marcações que o QA confere


def traduzidos(dados):
    """{chave: (EN, PT)} só com PT preenchido e diferente do EN."""
    return {k: (v[0], v[1]) for k, v in dados.items() if v[1] is not None and v[1] != v[0]}


def conferir_qa(todos):
    erros = []
    for ns, dados in todos.items():
        for k, (en, pt) in traduzidos(dados).items():
            if marcas(en) != marcas(pt):
                faltam = marcas(en) - marcas(pt)
                sobram = marcas(pt) - marcas(en)
                erros.append(f'{ns} {k}: faltam {dict(faltam)} sobram {dict(sobram)}')
            if not pt.strip() and en.strip():
                erros.append(f'{ns} {k}: PT vazio')
    return erros


def transformar_text(mapa, resumo):
    def f(plain, info):
        db = ssra.TextDB(plain)
        novos = {}
        for k, (en, pt) in mapa.items():
            if k.encode() not in db.por_chave:
                raise SystemExit(f'chave {k} não existe mais no text.db: reextraia os textos')
            if db.texto(k) != en:
                raise SystemExit(f'o EN de {k} mudou no jogo: reextraia os textos')
            novos[k] = pt
        legado = [e[2].decode() for e in db.ents if e[2].startswith(b'enact@') and b'\x00' in e[3]]
        assert legado, 'text.db sem textos legados para a folga'
        for k in legado:
            novos.pop(k, None)              # legado não é usado pelo jogo: não vale traduzir
        folga = len(plain) - len(db.montar(novos))
        esvaziado = False
        if folga >= 0:
            novos[legado[0]] = db.texto(legado[0]) + ' ' * folga
        else:
            novos.update({k: '' for k in legado})
            folga = len(plain) - len(db.montar(novos))
            if folga < 0:
                raise SystemExit(f'o PT não cabe no text.db: faltam {-folga} bytes mesmo com o legado vazio. '
                                 'Encurte textos (veja AGENTS.md, seção "Tamanho").')
            novos[legado[0]] = ' ' * folga
            esvaziado = True
        novo = db.montar(novos)
        assert len(novo) == len(plain)
        info.update(textos=len(mapa), legado_esvaziado=esvaziado, folga_espacos=folga)
        resumo['text.db'] = dict(textos=len(mapa), legado_esvaziado=esvaziado, folga_bytes=folga)
        return novo
    return f


def transformar_story(banco, mapa, resumo):
    def f(plain, info):
        vistos = set()

        def mudar(l):
            k = l.get('yuna_key')
            if k not in mapa:
                return False
            en, pt = mapa[k]
            if l.get('text_en') != en:
                raise SystemExit(f'o EN da fala {k} de {banco} mudou no jogo: reextraia os textos')
            l['text_en'] = pt
            vistos.add(k)
            return True
        novo, falas = pacote.reescrever_story(plain, mudar)
        faltam = set(mapa) - vistos
        if faltam:
            raise SystemExit(f'{len(faltam)} falas de {banco} não existem mais no jogo (ex.: {sorted(faltam)[0]}): reextraia')
        info['falas'] = falas
        resumo[banco] = dict(falas=falas)
        return novo
    return f


def main():
    args = sys.argv[1:]
    def opcao(nome, padrao):
        if nome in args:
            i = args.index(nome)
            v = args[i + 1]
            del args[i:i + 2]
            return v
        return padrao
    base = opcao('--textos', T.TEXTOS)
    saida = opcao('--saida', T.RAIZ)
    ignorar_qa = '--ignorar-qa' in args
    args = [a for a in args if not a.startswith('--')]
    jogo = config_jogo.jogo(args[0] if args else None)

    todos = T.todos(base)
    erros = conferir_qa(todos)
    if erros:
        print(f'{len(erros)} problemas de marcação:')
        for e in erros[:50]:
            print('  ' + e)
        if not ignorar_qa:
            raise SystemExit('corrija os textos ou use --ignorar-qa')

    M = ssra.Manifest(ssra.ler_original(jogo, 'manifest.ssra'))
    resumo, transf = {}, {}
    mapa_text = traduzidos(todos.get('text', {}))
    if mapa_text:
        mapa_text, quebrados = quebra.aplicar(mapa_text, lambda: ssra.extrair(jogo, quebra.FONTE, M, decifrar=False))
        print(f'{quebrados} textos com quebras de linha para telas que cortam palavras (telas.json)', flush=True)
        transf[T.TEXT_DB] = transformar_text(mapa_text, resumo)
    bancos = set(pacote.story_dbs(M))
    for ns, dados in todos.items():
        if not ns.startswith('story:'):
            continue
        banco = ns[len('story:'):]
        mapa = traduzidos(dados)
        if not mapa:
            continue
        nome = 'db/' + banco + '@story.db'
        if nome not in bancos:
            raise SystemExit(f'{nome} não existe mais no jogo: reextraia os textos')
        transf[nome] = transformar_story(banco, mapa, resumo)
    if not transf:
        raise SystemExit('nenhum texto traduzido (PT diferente do EN) em ' + base)

    print(f'{len(transf)} arquivos: text.db {len(mapa_text)} textos; '
          f'{sum(1 for n in transf if n.endswith("@story.db"))} story.db', flush=True)
    os.makedirs(saida, exist_ok=True)
    h = pacote.gerar(jogo, saida, transf, dict(resumo=resumo), 'pacote.json')
    print(f'pacote em {saida}')
    if os.path.abspath(saida) == os.path.abspath(T.RAIZ):
        config_jogo.traducao().registrar_jogo(T.RAIZ, f'build {M.build}')
    print(f'manifest.json sha256: {h} (próximo passo: python ../launcher/release.py preparar czn --versao <nova>)')


if __name__ == '__main__':
    main()
