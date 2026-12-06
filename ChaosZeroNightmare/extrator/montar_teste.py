"""Monta pacotes de teste do CZN para o launcher (Python 3.14, só leitura no jogo).

Uso: python extrator/montar_teste.py "<pasta do jogo>" [C|D]   (padrão: D)

Gera ChaosZeroNightmare/teste_<X> com manifest.json + payload/objects/ e um teste.json com os hashes e o
que mudou. Arquivos do jogo que mudam: manifest.ssra (só o XXH64 dos volumes alterados), manifest.ssra.etag
(XXH64 e tamanho do manifest) e os volumes chunks/*.ssrc que contêm os arquivos alterados.

Os volumes têm de 190 a 300 MB, então o pacote leva só os trechos que mudam (o frame zstd de cada arquivo
e os 8 bytes finais do rodapé, com o XXH64): entradas com "ranges" no manifest.json, que o launcher grava
no lugar e cujo original guarda no backup. manifest.ssra e etag vão inteiros.

Regras confirmadas nos testes A, B e C: o tamanho descompactado (dec) e o tamanho de cada volume ficam
idênticos; o frame novo ocupa exatamente o espaço do antigo (completado com um frame zstd "skippable").

Histórico: o teste B (dec do text.db alterado no manifest) fez o jogo mostrar as chaves no lugar dos
textos; o teste A (mesmo tamanho, textos que não estavam na tela) não mostrou mudança; o teste C (textos
do lobby, text.db no tamanho original) funcionou.

Teste D:
- text.db: todas as 17.549 chaves enact@ (legado) viram "[L]", e os bytes liberados viram espaços numa
  delas; os menus do lobby e a tela de título ganham "[D]". Se aparecer "[L]" em algum lugar, o legado
  é usado; se o lobby mostrar "[D]", o text.db foi aplicado;
- 27 story.db: toda fala com text_en ganha "[D] " no começo; para caber, text_ja/text_zht/text_zhs dessas
  falas ficam vazios e cada registro é completado com espaços antes do "]" final do JSON, mantendo o
  tamanho de cada registro (e portanto do arquivo) idêntico.
"""
import os
import shutil
import sys

import pacote
import config_jogo
import ssra

RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEXT_DB = 'text/en/text.db'

# Tela de título e menus do lobby (os que apareceram como chaves no teste B).
TESTE_C = {
    'ui_intro_touch_to_start': '[C] TOQUE PARA COMEÇAR',
    'ui_lobby_btn_mission': '[C] História',
    'ui_lobby_operation_command': '[C] Comando Operacional',
    'ui_common_mode_simulation': '[C] Simulação',
    'ui_lobby_chaos': '[C] Caos',
    'ui_common_town': '[C] Cidade Ark',
    'ui_common_character': '[C] Combatentes',
    'ui_common_gacha': '[C] Resgate',
    'ui_common_event': 'Evento',
    'ui_common_guide': 'Atividades',
    'ui_common_supporter': 'Parceiros',
    'ui_common_inventory': 'Armazém',
    'ui_common_achievement': 'Conquistas',
    'ui_common_archive': 'Arquivo',
    'ui_common_cash_shop': 'Loja',
    'settings_category@title@graphics': '[C] Configurações gráficas',
    'settings_category@title@sound': '[C] Configurações de áudio',
}
LOBBY_D = {k: '[D] ' + v.replace('[C] ', '') for k, v in TESTE_C.items()}


# ---------------------------------------------------------------- transformações (plain -> plain do mesmo tamanho)
def compensar(db, textos, dec):
    """Teste C: corta do fim de um texto longo (fora do lobby) os bytes que os textos novos acrescentaram."""
    delta = len(db.montar(textos)) - dec
    if delta <= 0:
        return dict(textos), None, delta
    cands = []
    for e in db.ents:
        k = e[2].decode('utf-8', 'replace')
        if k in textos or k.startswith(('ui_', 'settings', 'text_common')):
            continue
        v = e[3]; j = v.find(b'\x00')
        if j < 0 or not v.endswith(b'\x00') or any(c in v for c in (b'<', b'{', b'[', b'\\')):
            continue   # só texto puro, para o corte não deixar tag ou placeholder pela metade
        cands.append((len(v) - j, k))
    for _, k in sorted(cands, reverse=True):
        b = db.texto(k).encode('utf-8')
        try:
            curto = b[:len(b) - delta].decode('utf-8')
        except UnicodeDecodeError:
            continue
        r = dict(textos); r[k] = curto
        if len(db.montar(r)) == dec:
            return r, k, delta
    raise ValueError('nenhum texto para compensar')


def text_c(plain, info):
    db = ssra.TextDB(plain)
    textos, cortado, delta = compensar(db, TESTE_C, len(plain))
    info.update(texto_cortado=cortado, bytes_cortados=delta, textos={k: [db.texto(k), t] for k, t in textos.items()})
    return db.montar(textos), textos


def text_d(plain, info):
    db = ssra.TextDB(plain)
    legado = [e[2].decode() for e in db.ents if e[2].startswith(b'enact@') and b'\x00' in e[3]]
    textos = {k: '[L]' for k in legado}
    textos.update(LOBBY_D)
    folga = len(plain) - len(db.montar(textos))
    assert folga >= 0, 'o legado não libera espaço suficiente'
    textos[legado[0]] = '[L]' + ' ' * folga
    info.update(legado=len(legado), legado_bytes_liberados=folga, legado_preenchido=legado[0],
                textos={k: [db.texto(k), t] for k, t in LOBBY_D.items()})
    return db.montar(textos), textos


def story_d(plain, info):
    """'[D] ' em toda fala com text_en; cada registro mantém o tamanho (ver pacote.reescrever_story)."""
    def mudar(l):
        if l.get('text_en'):
            l['text_en'] = '[D] ' + l['text_en']
            return True
        return False
    novo, falas = pacote.reescrever_story(plain, mudar)
    info['falas'] = falas
    return novo


def montar(jogo, nome, transformacoes):
    saida = os.path.join(RAIZ, nome)
    shutil.rmtree(saida, ignore_errors=True)
    os.makedirs(saida)
    pacote.gerar(jogo, saida, transformacoes, {}, 'teste.json')


if __name__ == '__main__':
    jogo = config_jogo.jogo(sys.argv[1] if len(sys.argv) > 1 else None)
    qual = (sys.argv[2] if len(sys.argv) > 2 else 'D').upper()
    if qual == 'C':
        montar(jogo, 'teste_C', {TEXT_DB: text_c})
    else:
        M = ssra.Manifest(ssra.ler_original(jogo, 'manifest.ssra'))
        t = {TEXT_DB: text_d}
        for n in pacote.story_dbs(M):
            t[n] = story_d
        montar(jogo, 'teste_D', t)
