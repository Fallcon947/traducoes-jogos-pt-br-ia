"""Motor dos pacotes do CZN para o launcher (Python 3.14; só lê a pasta do jogo).

Recebe, para cada arquivo do pacote do jogo (text.db, story.db...), uma função que devolve o conteúdo novo
decifrado com o MESMO tamanho. Refaz o frame zstd no espaço exato do antigo, recalcula o XXH64 de cada
volume alterado no manifest.ssra e o etag, e grava manifest.json + payload/objects no formato do launcher:
manifest.ssra e etag inteiros; volumes (190–300 MB) só pelos trechos que mudam ("ranges").
Regras confirmadas nos testes A–D: ver AGENTS.md.
"""
import hashlib
import json
import os
import shutil
import struct
from compression import zstd

import ssra


def sha(b):
    return hashlib.sha256(b).hexdigest()


# ---------------------------------------------------------------- story.db
def story_dbs(M):
    """Nomes de todos os db/*@story.db do manifest, em ordem."""
    d = M.dados
    res = []
    for k in range(M.file_count):
        o = M.files_off + k * 40
        noff = struct.unpack_from('<I', d, o + 28)[0]
        e = d.index(b'\x00', M.names_off + noff)
        n = d[M.names_off + noff:e].decode()
        if n.startswith('db/') and n.endswith('@story.db'):
            res.append(n)
    return sorted(res)


OUTROS_IDIOMAS = ('text_ja', 'text_zht', 'text_zhs')


def reescrever_story(plain, mudar):
    """Aplica mudar(linha) -> bool (True se mudou) em cada fala dos registros de um story.db.

    Cada registro mantém o tamanho: nas falas alteradas, text_ja/zht/zhs ficam vazios; se ainda faltar
    espaço, esvazia também os das outras falas do registro e, por fim, o coreano (text). O resto é completado
    com espaços antes do ']' final do JSON (aceito pelo jogo no teste D). Devolve (plain novo, falas alteradas).
    """
    db = ssra.TextDB(plain)
    out = bytearray(plain)
    total = 0
    for e in db.ents:
        if e[2].startswith(b'\t'):
            continue
        p = e[3].split(b'\x00')
        assert len(p) == 4 and p[1] == p[3] == b'', e[2]
        js = p[2]
        obj = json.loads(js)
        assert ssra.json_story(obj).encode() == js, 'ida e volta do JSON falhou: %r' % e[2]
        mudadas = [l for l in obj if mudar(l)]
        if not mudadas:
            continue
        total += len(mudadas)
        etapas = ([(l, OUTROS_IDIOMAS) for l in mudadas], [(l, OUTROS_IDIOMAS) for l in obj], [(l, ('text',)) for l in obj])
        for etapa in etapas:
            for l, campos in etapa:
                for c in campos:
                    if l.get(c):
                        l[c] = ''
            nv = ssra.json_story(obj).encode()
            if len(nv) <= len(js):
                break
        falta = len(js) - len(nv)
        if falta < 0:
            raise ValueError('registro %s do story.db não comporta o texto novo (%d bytes a mais)' % (e[2].decode(), -falta))
        assert nv.endswith(b']')
        nv = nv[:-1] + b' ' * falta + b']'
        val = p[0] + b'\x00\x00' + nv + b'\x00'
        assert len(val) == len(e[3])
        vo = e[0] + 15 + len(e[2])
        out[vo:vo + len(val)] = val
    return bytes(out), total


# ---------------------------------------------------------------- pacote
def gerar(jogo, saida, transformacoes, info, info_nome='pacote.json'):
    """Gera <saida>/manifest.json, <saida>/payload/objects/ e <saida>/<info_nome>.

    transformacoes: {arquivo do pacote: função(plain, info_do_arquivo) -> plain novo do mesmo tamanho}.
    Apaga só <saida>/payload antes de gravar. Devolve o SHA-256 do manifest.json.
    """
    nome = os.path.basename(os.path.normpath(saida))
    rel = lambda *p: '/'.join((ssra.GAMERES.replace(os.sep, '/'),) + p)
    man_b = ssra.ler_original(jogo, 'manifest.ssra')
    etag_b = ssra.ler_original(jogo, 'manifest.ssra.etag')
    M = ssra.Manifest(man_b)
    assert etag_b.split(b'\r\n')[2] == str(ssra.xxh64(man_b)).encode(), 'etag não confere com o manifest atual'

    por_parte = {}
    for arq in transformacoes:
        reg = M.registro(arq)
        assert reg['meth'] == 1, arq + ' não está em zstd'
        parte, local = M.volume_de(reg)
        por_parte.setdefault(parte['k'], []).append((local, arq, reg))

    shutil.rmtree(os.path.join(saida, 'payload'), ignore_errors=True)
    objetos = os.path.join(saida, 'payload', 'objects')
    os.makedirs(objetos)

    def guardar(dados, ext):
        h = sha(dados)
        open(os.path.join(objetos, h + ext), 'wb').write(dados)
        return 'objects/' + h + ext, h

    files, M2, arquivos_info = [], M, {}
    for k in sorted(por_parte):
        parte = M.partes[k]
        vol = ssra.ler_original(jogo, 'chunks/' + parte['nome'])
        ssra.conferir_volume(M, parte, vol)
        payload = bytearray(vol[:-16])
        trechos, novos = [], {}
        for local, arq, reg in sorted(por_parte[k]):
            assert vol[local:local + 4] == ssra.ZSTD_MAGIC
            enc = zstd.decompress(vol[local:local + reg['comp']])
            assert len(enc) == reg['dec']
            f = ssra.fase(enc)
            plain = ssra.xor(enc, f) if f is not None else enc
            ia = arquivos_info.setdefault(arq, {})
            novo = transformacoes[arq](plain, ia)
            if isinstance(novo, tuple):
                novo = novo[0]
            assert len(novo) == len(plain), arq + ': o arquivo precisa manter o tamanho original'
            frame, nivel, folga = ssra.frame_do_tamanho(ssra.xor(novo, f) if f is not None else novo, reg['comp'])
            payload[local:local + reg['comp']] = frame
            trechos.append((local, reg['comp']))
            novos[arq] = (local, reg, novo, f)
            ia.update(volume=parte['nome'], comp=reg['comp'], dec=reg['dec'], nivel_zstd=nivel, folga_preenchida=folga)
            print(f'  {arq}: dec {reg["dec"]} | zstd {nivel}, folga {folga}', flush=True)
        novo_vol, h = ssra.rodape(payload, parte)
        assert len(novo_vol) == len(vol)
        trechos.append((len(vol) - 8, 8))
        M2 = M2.com_xxh_parte(k, h)
        # Conferência: relê os arquivos do volume novo como o jogo leria.
        assert M2.partes[k]['xxh'] == h == struct.unpack_from('<Q', novo_vol, len(novo_vol) - 8)[0]
        assert novo_vol[-16:-12] == b'SSRC' and novo_vol[-16:-8] == vol[-16:-8]
        for arq, (local, reg, novo, f) in novos.items():
            enc = zstd.decompress(novo_vol[local:local + reg['comp']])
            assert (ssra.xor(enc, f) if f is not None else enc) == novo, arq
        ranges = []
        for off, tam in trechos:
            blob, hp = guardar(novo_vol[off:off + tam], '.bin')
            ranges.append(dict(offset=off, size=tam, blob=blob, original_sha256=sha(vol[off:off + tam]), patched_sha256=hp))
        # Fora dos trechos, o volume novo é igual ao original.
        cobertos = bytearray(vol)
        for off, tam in trechos:
            cobertos[off:off + tam] = novo_vol[off:off + tam]
        assert bytes(cobertos) == novo_vol
        caminho = rel('chunks', parte['nome'])
        files.append(dict(path=caminho, source=caminho, baseline_sha256=sha(vol), original_sha256=sha(vol),
                          patched_sha256=sha(novo_vol), blob=None, size=len(vol), ranges=ranges))
        del vol, novo_vol, payload, cobertos

    novo_man = M2.dados
    novo_etag = ssra.etag_com(etag_b, novo_man)
    assert novo_etag.split(b'\r\n')[2] == str(ssra.xxh64(novo_man)).encode()
    for arq in transformacoes:   # registros intactos: só o XXH64 das partes mudou
        assert M2.registro(arq) == M.registro(arq)
    for caminho, orig, novo, ext in ((rel('manifest.ssra'), man_b, novo_man, '.ssra'),
                                     (rel('manifest.ssra.etag'), etag_b, novo_etag, '.etag')):
        blob, hn = guardar(novo, ext)
        files.insert(0 if ext == '.ssra' else 1, dict(path=caminho, source=caminho, baseline_sha256=sha(orig),
                     original_sha256=sha(orig), patched_sha256=hn, blob=blob, size=len(novo)))
    man_json = json.dumps(dict(indexes=[], files=files, previous_files=[]), ensure_ascii=False, indent=1).encode('utf-8')
    open(os.path.join(saida, 'manifest.json'), 'wb').write(man_json)
    total = sum(os.path.getsize(os.path.join(objetos, n)) for n in os.listdir(objetos))
    info.update(pacote=nome, build=M.build, volumes=len(por_parte), arquivos=arquivos_info,
                xxh_manifest=[ssra.xxh64(man_b), ssra.xxh64(novo_man)], payload_bytes=total,
                manifest_json_sha256=sha(man_json))
    json.dump(info, open(os.path.join(saida, info_nome), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print(f'{nome}: {len(transformacoes)} arquivos em {len(por_parte)} volumes | payload {total // 1024} KB | '
          f'manifest.json sha256 {sha(man_json)}')
    return sha(man_json)
