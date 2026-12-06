"""Extrai os textos em inglês do CZN para textos/ (Python 3.14; só lê a pasta do jogo).

Uso: python extrator/extrair_textos.py "<pasta do jogo>" [--gravar]

Sem --gravar, só mostra o que mudaria. Preserva o PT já feito:
- EN igual ao anterior: o PT continua;
- EN mudou: o PT volta a null e o PT antigo vai para traducao/mudancas.json, para revisão;
- chave que sumiu do jogo: vai para traducao/removidos.json.
Confere também a ida e volta: remontar o text.db com o EN extraído tem que dar o arquivo original byte a byte.

Fontes: text/en/text.db (interface, tabelas, cenas, encontros) e db/*@story.db (roteiros da história, com o
nome de quem fala resolvido pelo actor@name do text.db). Nos roteiros cada linha é [EN, PT, quem fala].
"""
import hashlib
import json
import os
import re
import shutil
import sys
from compression import zstd

import config_jogo
import ssra
import textos as T


def ler_jogo(jogo):
    M = ssra.Manifest(ssra.ler_original(jogo, 'manifest.ssra'))
    reg = M.registro(T.TEXT_DB)
    parte, local = M.volume_de(reg)
    vol = ssra.ler_original(jogo, 'chunks/' + parte['nome'])
    ssra.conferir_volume(M, parte, vol)
    enc = zstd.decompress(vol[local:local + reg['comp']])
    assert len(enc) == reg['dec']
    db = ssra.TextDB(ssra.xor(enc, ssra.fase(enc)))
    assert db.montar() == db.plain, 'remontagem sem mudanças não é idêntica'
    info = dict(build=M.build, volume=parte['nome'], comp=reg['comp'], dec=reg['dec'],
                volume_sha256=hashlib.sha256(vol).hexdigest(), entradas=len(db.ents))
    return db, info


def textos_do_db(db):
    """{chave: EN} na ordem física, só das entradas com texto (sem índices nem metadados)."""
    res = {}
    for e in db.ents:
        k = e[2].decode('utf-8')
        if k.startswith('\t') or b'\x00' not in e[3]:
            continue
        res[k] = db.texto(k)
    return res


def roteiros(jogo, M, nomes):
    """{banco: {yuna_key: [EN, quem]}} de todos os db/*@story.db, na ordem das cenas."""
    import struct
    d = M.dados
    bancos = []
    for k in range(M.file_count):
        o = M.files_off + k * 40
        noff = struct.unpack_from('<I', d, o + 28)[0]
        e = d.index(b'\x00', M.names_off + noff)
        n = d[M.names_off + noff:e].decode()
        if n.startswith('db/') and n.endswith('@story.db'):
            bancos.append(n)
    res, fontes = {}, {}
    for n in sorted(bancos):
        dados = ssra.extrair(jogo, n, M)
        fontes[n] = hashlib.sha256(dados).hexdigest()
        db = ssra.TextDB(dados)
        linhas = {}
        for e in db.ents:
            if e[2].startswith(b'\t'):
                continue
            v = e[3]
            j = v.index(b'\x00\x00')
            for l in json.loads(v[j + 2:].rstrip(b'\x00')):
                if l.get('text_en'):
                    assert l['yuna_key'] not in linhas, (n, l['yuna_key'])
                    linhas[l['yuna_key']] = [l['text_en'], T.falante(l.get('talker'), l.get('name'), l.get('text_type'), nomes)]
        res[n[3:-len('@story.db')]] = linhas
    return res, fontes


ROTULOS_ACAO = {'narration': 'Narração', 'text_card': '[cartão]', 'toast': '[aviso]', 'location': '[local]',
                'flavor_text': '[descrição]'}
ROTULOS_SUFIXO = {'sm': '[resumo]', 'sbl': '[botão]'}


def _colunas(db):
    """Linhas de uma tabela PLPcK (id -> lista de colunas)."""
    res = {}
    for e in db.ents:
        if not e[2].startswith(b'\t'):
            c = e[3].split(b'\x00')
            res[c[0].decode()] = [x.decode('utf-8', 'replace') for x in c]
    return res


def falantes_cenas(jogo, M, nomes, monstros):
    """{chave: quem fala} das cenas do text.db, lendo os roteiros enact/*.sract.

    Cada ação com "yuna" (uma ou mais chaves separadas por #nx#) diz o tipo (narration, balloon, mini_speech...)
    e quem fala: target "p_<id>_.." (modelo) ou file_name "face_character_<id>_.." (retrato).
    O id vira nome pelo actor.db (coluna spine), pelo monster@name@<id>_NN do text.db ou pelo model_define.db
    (nome coreano, passado pelo actor@name).
    """
    import struct
    atores = {c[2]: c[0] for c in _colunas(ssra.TextDB(ssra.extrair(jogo, 'db/actor@actor.db', M))).values()}
    modelos = {i: c[1] for i, c in _colunas(ssra.TextDB(ssra.extrair(jogo, 'db/model_define@model_define.db', M))).items()}
    d = M.dados
    regs = []
    for k in range(M.file_count):
        o = M.files_off + k * 40
        noff = struct.unpack_from('<I', d, o + 28)[0]
        e = d.index(b'\x00', M.names_off + noff)
        n = d[M.names_off + noff:e].decode()
        if n.endswith('.sract'):
            regs.append((struct.unpack_from('<HH', d, o + 32)[1], struct.unpack_from('<Q', d, o + 8)[0], n))
    acoes = {}

    def andar(x):
        if isinstance(x, dict):
            if isinstance(x.get('yuna'), str):
                for k in x['yuna'].split('#nx#'):
                    acoes[k.strip()] = x
            for v in x.values():
                andar(v)
        elif isinstance(x, list):
            for v in x:
                andar(v)

    for _, _, n in sorted(regs):                    # na ordem dos volumes, para aproveitar o cache
        andar(json.loads(ssra.extrair(jogo, n, M)))

    def quem(a):
        t = a.get('type')
        if t in ROTULOS_ACAO:
            return ROTULOS_ACAO[t]
        if a.get('target') == 'SCREEN':
            return 'Narração'
        m = re.match(r'p_(?:skin_)?(\d+)', a.get('target') or '') or re.search(r'face_character_(\d+)', a.get('file_name') or '')
        if not m:
            return ''
        i = m.group(1)
        if i in atores:
            return T.falante(atores[i], '', '', nomes)
        if i in monstros:                           # monster@name@<modelo>_NN; mantém a letra do figurante
            letra = re.search(r'\s([A-Z])$', modelos.get(i, ''))
            return monstros[i] + (' ' + letra.group(1) if letra else '')
        if i in modelos:
            return T.falante(modelos[i], '', '', nomes)
        return ''

    res = {k: quem(a) for k, a in acoes.items()}
    return res


def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    gravar = '--gravar' in sys.argv
    jogo = config_jogo.jogo(args[0] if args else None)
    db, info = ler_jogo(jogo)
    en = textos_do_db(db)
    # Ida e volta: reescrever cada valor com o próprio EN tem que dar o mesmo arquivo.
    assert db.montar(en) == db.plain, 'ida e volta do EN não reproduz o text.db'

    M = ssra.Manifest(ssra.ler_original(jogo, 'manifest.ssra'))
    nomes = {k: v for k, v in en.items() if k.startswith('actor@name@')}
    rot, fontes = roteiros(jogo, M, nomes)
    info['story_db_sha256'] = fontes
    monstros = {}
    for k, v in en.items():
        m = re.match(r'monster@name@(\d+)_\d+$', k)
        if m and v:
            monstros.setdefault(m.group(1), v)
    quem_cenas = falantes_cenas(jogo, M, nomes, monstros)

    def quem(k):
        if k in quem_cenas:
            return quem_cenas[k]
        suf = re.sub(r'[_\d-]+$', '', k.rsplit('@', 1)[-1])
        return ROTULOS_SUFIXO.get(suf, '')

    antigos = T.todos() if os.path.isdir(T.TEXTOS) else {}
    mudancas, removidos, cont = {}, {}, dict(mantidos=0, novos=0)

    def linha(ns, k, en_k, extra):
        pt = None
        ant = antigos.get(ns, {}).get(k)
        if ant is None:
            cont['novos'] += 1
        elif ant[0] == en_k:
            pt = ant[1]
            cont['mantidos'] += pt is not None
        elif ant[1] is not None:
            mudancas[ns + ' ' + k] = dict(en_antigo=ant[0], en_novo=en_k, pt_antigo=ant[1])
        return [en_k, pt] + extra

    saida = {}
    for (cat, arq), chaves in T.agrupar(en.keys()).items():
        saida[T.caminho(cat, arq)] = {k: linha('text', k, en[k], [quem(k)] if cat == 'cenas' else []) for k in chaves}
    for banco, linhas in rot.items():
        saida[T.caminho('historia', banco)] = {k: linha('story:' + banco, k, v[0], [v[1]]) for k, v in linhas.items()}
    atuais = {'text': set(en)}
    for banco, linhas in rot.items():
        atuais['story:' + banco] = set(linhas)
    for ns, dados in antigos.items():
        for k, v in dados.items():
            if k not in atuais.get(ns, ()):
                removidos[ns + ' ' + k] = v
    mantidos, novos = cont['mantidos'], cont['novos']

    total = sum(len(d) for d in saida.values())
    feitos = sum(1 for d in saida.values() for v in d.values() if v[1] is not None)
    por_cat = {}
    for p, d in saida.items():
        c = os.path.basename(os.path.dirname(p))
        por_cat.setdefault(c, [0, 0, 0])
        por_cat[c][0] += 1; por_cat[c][1] += len(d); por_cat[c][2] += sum(len(v[0].encode()) for v in d.values())
    print(f'build {info["build"]} | {total} textos | {len(saida)} arquivos')
    for c, (n, t, b) in sorted(por_cat.items()):
        print(f'  {c:10s} {n:4d} arquivos {t:7d} textos {b // 1024:6d} KB')
    print(f'PT preservado {mantidos} | traduzidos {feitos} | novos {novos} | EN mudou com PT {len(mudancas)} | removidos {len(removidos)}')
    if not gravar:
        print('simulação: use --gravar para escrever textos/')
        return

    # Grava numa pasta nova e só troca no fim, para não perder o PT se algo falhar no meio.
    tmp = T.TEXTOS + '.novo'
    shutil.rmtree(tmp, ignore_errors=True)
    for p, d in saida.items():
        T.gravar(tmp + p[len(T.TEXTOS):], d)
    if os.path.isdir(T.TEXTOS):
        velho = T.TEXTOS + '.anterior'
        shutil.rmtree(velho, ignore_errors=True)
        os.rename(T.TEXTOS, velho)
        os.rename(tmp, T.TEXTOS)
        shutil.rmtree(velho)
    else:
        os.rename(tmp, T.TEXTOS)
    os.makedirs(T.TRADUCAO, exist_ok=True)
    os.makedirs(T.EXTRACAO, exist_ok=True)
    for nome, dados in (('mudancas.json', mudancas), ('removidos.json', removidos)):
        p = os.path.join(T.TRADUCAO, nome)
        if dados:
            json.dump(dados, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
        elif os.path.exists(p):
            os.remove(p)
    json.dump(info, open(os.path.join(T.EXTRACAO, 'info.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('gravado em', T.TEXTOS)


if __name__ == '__main__':
    main()
