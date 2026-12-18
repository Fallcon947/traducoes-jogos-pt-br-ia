"""Acha os vídeos (.usm) com a legenda em inglês desenhada na imagem e grava as falas em textos/videos/desenhadas.json.

Uso:
  python extrator/legendas_desenhadas.py "<pasta do jogo>"                   # mostra o que achou, não grava
  python extrator/legendas_desenhadas.py "<pasta do jogo>" --gravar          # grava textos/videos/desenhadas.json
  python extrator/legendas_desenhadas.py "<pasta do jogo>" --ids 10241,10180 # só esses Ids, para conferir (não grava)
  ... --recortes <pasta fora do repositório>                                 # um PNG da faixa por fala, para conferir

Parte dos vídeos não traz legenda em texto (blocos @SBT, legendas_video.py): o inglês vem desenhado na imagem. Para
cada vídeo das tabelas de vídeo (Id na VideoConfig ou na BigWorldVideoConfig) sem fala em inglês nos @SBT e sem
legenda transcrita em textos/legendas/, o script:
  1. decifra a imagem do .usm (VP9 com a máscara de vídeo da CRI; a chave do PGR é a mesma do áudio, listada no
     hca_keys.h do vgmstream) e a decodifica com o PyAV;
  2. mede, quadro a quadro, os pixels claros na faixa de baixo da imagem (onde fica a legenda);
  3. lê com o OCR do Windows (Windows.Media.Ocr, inglês) a faixa de um quadro a cada três que tenha pixels claros;
  4. junta as leituras iguais seguidas numa fala e acerta início e fim pelo brilho da faixa, quadro a quadro
     (o texto entra e sai com efeitos antes de ficar nítido).

O resultado vai em textos/videos/desenhadas.json, no formato de legendas.json (container "video:<nome do vídeo>", com
"_nome", "_ids" e uma linha por fala com "_tempo" e "Text": [EN, PT]); ao regravar, o PT segue a fala de mesmo EN no
mesmo vídeo, e um trecho que cai na maior parte numa fala já gravada dá lugar a ela, com tempo, EN e PT do arquivo:
corrija o EN e junte trechos à mão, que a correção fica (para apagar uma fala de vez, ponha o vídeo em SEM_FALA ou
deixe o PT igual ao EN). Vídeos conferidos sem fala (só placas, alfabeto do jogo, interface) ficam em SEM_FALA. O aplicar.py gera o PGR-PTBR/Legendas/<Id>.tsv dos vídeos com fala traduzida, como para legendas.json.
O OCR pode errar letras ou ler texto que não é legenda (logotipos, letreiros): confira com --recortes e corrija o EN
no JSON antes de traduzir, ou deixe o PT igual ao EN.
Só lê a pasta do jogo; nunca grava nela. Requer av, numpy e os pacotes winrt (requirements.txt) e o pacote de
idioma inglês do Windows (OCR). Decodifica cerca de 10 vezes mais rápido que o tempo real por núcleo: leva minutos.
"""
import asyncio, collections, difflib, mmap, os, re, struct, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import textos as T
import legendas_video as LV
from aplicar import PREF, NUCLEOS

SAIDA = 'videos/desenhadas.json'
CHAVE = 0x00DF4ED46995B1BC        # chave CRI do PGR (vgmstream, hca_keys.h: "Punishing: Gray Raven")
FAIXA = (0.78, 0.99)               # faixa da legenda, em fração da altura
CLARO = 200                        # brilho mínimo (0-255) de pixel de letra
MINIMO = 150                       # pixels claros na faixa para valer o OCR
PASSO = 3                          # OCR em um quadro a cada PASSO
PARECIDO = 0.6                     # semelhança mínima entre duas leituras da mesma fala
# Vídeos conferidos sem fala em inglês, onde o OCR lê outra coisa: placa no cenário, o alfabeto inventado do jogo
# (vídeos de presença), interface de tutorial.
SEM_FALA = {'10072': 'placa no cenário', '30060': 'alfabeto do jogo', '30061': 'alfabeto do jogo',
            '30064': 'alfabeto do jogo', **{str(i): 'interface de tutorial' for i in range(30075, 30086)}}
MINIMA = 0.4                       # fala mais curta que isso (segundos) é leitura de passagem
JUNTAR = 0.6                       # falas iguais separadas por até tantos segundos viram uma (efeito "glitch")


def mascaras(chave=CHAVE):
    """Máscaras de vídeo da CRI (32 bytes) para a chave de 64 bits."""
    import numpy as np
    c = chave.to_bytes(8, 'little'); k = [0] * 0x20
    k[0x00] = c[0]; k[0x01] = c[1]; k[0x02] = c[2]
    k[0x03] = (c[3] - 0x34) % 256; k[0x04] = (c[4] + 0xF9) % 256; k[0x05] = c[5] ^ 0x13; k[0x06] = (c[6] + 0x61) % 256
    k[0x07] = k[0x00] ^ 0xFF; k[0x08] = (k[0x01] + k[0x02]) % 256; k[0x09] = (k[0x01] - k[0x07]) % 256
    k[0x0A] = k[0x02] ^ 0xFF; k[0x0B] = k[0x01] ^ 0xFF; k[0x0C] = (k[0x0B] + k[0x09]) % 256
    k[0x0D] = (k[0x08] - k[0x03]) % 256; k[0x0E] = k[0x0D] ^ 0xFF; k[0x0F] = (k[0x0A] - k[0x0B]) % 256
    k[0x10] = (k[0x08] - k[0x0F]) % 256; k[0x11] = k[0x10] ^ k[0x07]; k[0x12] = k[0x0F] ^ 0xFF
    k[0x13] = k[0x03] ^ 0x10; k[0x14] = (k[0x04] - 0x32) % 256; k[0x15] = (k[0x05] + 0xED) % 256
    k[0x16] = k[0x06] ^ 0xF3; k[0x17] = (k[0x13] - k[0x0F]) % 256; k[0x18] = (k[0x15] + k[0x07]) % 256
    k[0x19] = (0x21 - k[0x13]) % 256; k[0x1A] = k[0x14] ^ k[0x17]; k[0x1B] = (k[0x16] + k[0x16]) % 256
    k[0x1C] = (k[0x17] + 0x44) % 256; k[0x1D] = (k[0x03] + k[0x04]) % 256; k[0x1E] = (k[0x05] - k[0x16]) % 256
    k[0x1F] = k[0x1D] ^ k[0x13]
    m1 = np.array(k, np.uint8)
    return m1, m1 ^ 0xFF


def decifrar(dados, m1, m2):
    """Decifra o conteúdo de um bloco @SFV. Os primeiros 0x40 bytes vão abertos; de 0x140 em diante, cada coluna
    (posição módulo 32) é um XOR acumulado; os 0x100 bytes de 0x40 usam a máscara 1 e o trecho já aberto."""
    import numpy as np
    d = np.frombuffer(dados, np.uint8).copy()
    if len(d) - 0x40 < 0x200:
        return d.tobytes()
    corpo = d[0x140:]; linhas = -(-len(corpo) // 32)
    e = np.zeros(linhas * 32, np.uint8); e[:len(corpo)] = corpo
    d[0x140:] = np.bitwise_xor.accumulate(e.reshape(linhas, 32) ^ m2, axis=0).reshape(-1)[:len(corpo)]
    d[0x40:0x140] ^= (np.bitwise_xor.accumulate(d[0x140:0x240].reshape(8, 32), axis=0) ^ m1).reshape(-1)
    return d.tobytes()


def pacotes(caminho):
    """[(codec, tempo, taxa, quadro)] da imagem do .usm (tempo na unidade do bloco; veja segundos()). Em VP9, cada bloco traz um quadro com o cabeçalho IVF
    (12 bytes) e o primeiro é o cabeçalho do arquivo IVF ("DKIF"); os vídeos antigos são H.264 (Annex B), sem
    cabeçalho."""
    m1, m2 = mascaras(); codec = None
    with open(caminho, 'rb') as fh:
        d = mmap.mmap(fh.fileno(), 0, access=mmap.ACCESS_READ)
        try:
            for p, sig, tam in LV.blocos(d):
                desloc = d[p + 9]; enchimento = struct.unpack_from('>H', d, p + 10)[0]
                if sig == b'@SFV' and d[p + 15] & 3 == 0:
                    tempo, taxa = struct.unpack_from('>II', d, p + 16)
                    q = decifrar(d[p + 8 + desloc:p + 8 + tam - enchimento], m1, m2)
                    if codec is None:
                        codec = 'vp9' if q[:4] == b'DKIF' else 'h264'
                    if codec == 'vp9':
                        q = q[32:] if q[:4] == b'DKIF' else q          # cabeçalho do arquivo IVF (32 bytes)
                        q = q[12:]                                     # cabeçalho do quadro IVF
                    if taxa and q:
                        yield codec, tempo, taxa, q
        finally:
            d.close()


def segundos(tempos, taxa):
    """Tempos dos blocos em segundos. A taxa do bloco é quadros por segundo x 100 (3000, 6000, 2500), mas o passo
    do tempo por quadro varia com ela (100 a 30 fps, 50 a 60 fps, 120 a 25 fps): mede o passo e conta quadros."""
    passos = sorted(b - a for a, b in zip(tempos, tempos[1:]) if b > a)
    passo = passos[len(passos) // 2] if passos else 100
    return [t / passo / (taxa / 100) for t in tempos]


class Ocr:
    """OCR do Windows em inglês, numa imagem em tons de cinza (numpy)."""

    def __init__(self):
        from winrt.windows.media.ocr import OcrEngine
        from winrt.windows.globalization import Language
        self.motor = OcrEngine.try_create_from_language(Language('en-US'))
        if self.motor is None:
            raise RuntimeError('OCR do Windows sem inglês: instale o idioma inglês nas configurações do Windows')
        self.laco = asyncio.new_event_loop()

    def ler(self, cinza):
        import numpy as np
        from winrt.windows.graphics.imaging import SoftwareBitmap, BitmapPixelFormat, BitmapAlphaMode
        from winrt.windows.storage.streams import DataWriter
        a, l = cinza.shape
        bgra = np.dstack([cinza, cinza, cinza, np.full_like(cinza, 255)])
        w = DataWriter(); w.write_bytes(bgra.tobytes())
        bmp = SoftwareBitmap.create_copy_from_buffer(w.detach_buffer(), BitmapPixelFormat.BGRA8, l, a,
                                                     BitmapAlphaMode.PREMULTIPLIED)
        r = self.laco.run_until_complete(self.motor.recognize_async(bmp))
        return '\n'.join(linha.text.strip() for linha in r.lines if linha.text.strip())


def limpo(texto):
    """O texto, se parecer fala (letras suficientes), ou ''."""
    texto = re.sub(r'[ \t]+', ' ', texto.replace('\uFFFD', '')).strip()
    letras = sum(ch.isalpha() for ch in texto)
    return texto if letras >= 4 and letras >= 0.5 * len(texto.replace(' ', '').replace('\n', '')) else ''


def semelhanca(a, b):
    return difflib.SequenceMatcher(None, a, b).ratio()


def representante(txts):
    """A leitura que melhor representa um grupo: a mais frequente ou, sem repetição, a mais parecida com as outras
    (o OCR erra letras diferentes em cada quadro de texto tremido ou entrando com efeito)."""
    cont = collections.Counter(txts)
    texto, n = cont.most_common(1)[0]
    if n > 1:
        return texto
    return max(cont, key=lambda t: sum(semelhanca(t, o) for o in cont))


def falas(tempos, brilho, leituras):
    """[(início, fim, texto)] a partir do brilho de cada quadro e das leituras ({índice do quadro: texto})."""
    grupos = []                                     # [índices das leituras, textos]
    for i in sorted(leituras):
        t = leituras[i]
        if not t:
            continue
        g = grupos[-1] if grupos else None
        if g and i - g[0][-1] <= 2 * PASSO and max(semelhanca(t, o) for o in g[1][-6:]) >= PARECIDO:
            g[0].append(i); g[1].append(t)
        else:
            grupos.append([[i], [t]])
    r = []
    for idx, txts in grupos:
        if len(idx) < 2:                            # uma leitura só (0,1 s): ruído
            continue
        texto = representante(txts)
        if r and semelhanca(r[-1][2], texto) >= PARECIDO and tempos[idx[0]] - tempos[r[-1][1]] <= JUNTAR:
            r[-1][1] = idx[-1]; r[-1][3] += txts; r[-1][2] = representante(r[-1][3]); continue
        r.append([idx[0], idx[-1], texto, list(txts)])
    dur = (tempos[-1] - tempos[0]) / max(1, len(tempos) - 1) if len(tempos) > 1 else 1 / 30
    saida = []; fim_ant = -1
    for k, (ini, fim, texto, txts) in enumerate(r):
        nivel = max(sorted(brilho[ini:fim + 1])[(fim - ini) // 2] * 0.3, MINIMO / 3)
        limite_fim = r[k + 1][0] - 1 if k + 1 < len(r) else len(brilho) - 1
        while ini - 1 > fim_ant and brilho[ini - 1] >= nivel:
            ini -= 1
        while fim + 1 <= limite_fim and brilho[fim + 1] >= nivel:
            fim += 1
        fim_ant = fim
        saida.append((round(tempos[ini], 2), round(tempos[fim] + dur, 2), texto, txts))
    return saida


def vocabulario():
    """Palavras (minúsculas) do inglês do jogo, de todos os textos de textos/ menos este arquivo."""
    voc = set(); saida = os.path.normpath(os.path.join(T.TEXTOS, SAIDA))

    def andar(o):
        if isinstance(o, dict):
            for v in o.values():
                andar(v)
        elif isinstance(o, list):
            if len(o) == 2 and isinstance(o[0], str):
                voc.update(w.lower() for w in re.findall(r"[A-Za-z]+", o[0]))
            else:
                for v in o:
                    andar(v)
    for rel in T.arquivos():
        p = os.path.normpath(os.path.join(T.TEXTOS, rel))
        if p != saida:
            andar(T.ler(p))
    return voc


def palavras(texto):
    """Palavras de 2 letras ou mais (letras soltas, como as de "M.I.N.D.", não contam a favor nem contra)."""
    return [w for w in re.findall(r"[A-Za-z]+", texto) if len(w) >= 2]


def conhecidas(texto, voc):
    return sum(w.lower() in voc for w in palavras(texto))


def pontos(texto, voc):
    """Qualidade de uma leitura: palavras conhecidas, menos o dobro das desconhecidas e o triplo dos caracteres
    estranhos (o OCR troca letras por "•", "å", "]" quando o texto treme)."""
    ws = palavras(texto); k = conhecidas(texto, voc)
    estranhos = len(re.findall(r"[^A-Za-z0-9 \n.,!?'\"“”‘’…—\-:;()\[\]/&%]", texto))
    return k - 2 * (len(ws) - k) - 3 * estranhos


def linhas_de_fala(texto, voc):
    """Só as linhas lidas que parecem fala em inglês: 80% das palavras no vocabulário do jogo e alguma palavra
    minúscula ou pontuação de frase no fim; uma palavra só, com pontuação e sem ser toda maiúscula. Tira créditos,
    letreiros, elementos de interface e o que o OCR inventa em texto chinês ou tremido."""
    boas = []
    for linha in texto.split('\n'):
        ws = palavras(linha); fim = re.search(r'[.!?…—-]["”\']?$', linha.strip())
        if not ws or conhecidas(linha, voc) < 0.8 * len(ws):
            continue
        if len(ws) == 1 and (not re.search(r'[.,!?…—]["”\']?$', linha.strip()) or ws[0].isupper()):
            continue
        if not fim and not any(w[0].islower() for w in ws):
            continue
        boas.append(linha)
    return '\n'.join(boas)


def contido(a, b):
    """Se a leitura mais curta está quase toda (70% das letras, em ordem) dentro da mais longa: o texto que se
    revela aos poucos é lido em pedaços."""
    a, b = sorted((re.sub(r'[^a-z]', '', a.lower()), re.sub(r'[^a-z]', '', b.lower())), key=len)
    if not a:
        return True
    m = difflib.SequenceMatcher(None, a, b, autojunk=False)
    return sum(x.size for x in m.get_matching_blocks()) >= 0.7 * len(a)


def depurar(segs, voc):
    """[(início, fim, texto, leitura de origem)]. Falas finais: filtra as leituras (linhas_de_fala), escolhe a melhor (pontos; depois a mais
    frequente), junta trechos seguidos da mesma fala (inteira ou em parte, como quando o texto entra com efeito)
    e descarta o que dura menos de MINIMA segundos."""
    r = []
    for ini, fim, _, txts in segs:
        origem = {}
        for t in txts:
            c = linhas_de_fala(t, voc)
            if c:
                origem.setdefault(c, t)
        cands = collections.Counter(c for c in (linhas_de_fala(t, voc) for t in txts) if c)
        if not cands:
            continue
        texto = max(cands, key=lambda c: (pontos(c, voc), cands[c]))
        if r and ini - r[-1][1] <= JUNTAR:
            a, b = set(w.lower() for w in palavras(r[-1][2])), set(w.lower() for w in palavras(texto))
            if semelhanca(r[-1][2], texto) >= PARECIDO or a <= b or b <= a or contido(r[-1][2], texto):
                r[-1][1] = fim
                if pontos(texto, voc) > pontos(r[-1][2], voc):
                    r[-1][2] = texto; r[-1][3] = origem[texto]
                continue
        r.append([ini, fim, texto, origem[texto]])
    return [tuple(x) for x in r if x[1] - x[0] >= MINIMA]


_ocr = None


def analisar(args):
    """(arquivo, [(início, fim, texto)], recortes {texto: png}, erro) de um .usm."""
    caminho, arq, com_recortes = args
    global _ocr
    try:
        import av, numpy as np
        if _ocr is None:
            _ocr = Ocr()
        cc = None; falhas = 0
        tempos, brilho, leituras, recortes = [], [], {}, {}

        def quadro(f):
            y = np.frombuffer(f.planes[0], np.uint8).reshape(f.height, f.planes[0].line_size)[:, :f.width]
            faixa = y[int(f.height * FAIXA[0]):int(f.height * FAIXA[1])]
            n = len(tempos); claros = int((faixa > CLARO).sum())
            tempos.append(f.pts); brilho.append(claros)
            if n % PASSO == 0:
                t = limpo(_ocr.ler(np.ascontiguousarray(faixa))) if claros >= MINIMO else ''
                leituras[n] = t
                if t and com_recortes and t not in recortes:
                    recortes[t] = faixa.copy()
        taxa = 0
        for codec, tempo, taxa, q in pacotes(caminho):
            if cc is None:
                cc = av.CodecContext.create(codec, 'r'); cc.thread_count = 2
            p = av.Packet(q); p.pts = tempo
            try:
                for f in cc.decode(p):
                    quadro(f)
            except av.error.InvalidDataError:          # quadro isolado ilegível: segue com os outros
                falhas += 1
                if falhas > 50 and not tempos:
                    raise
        for f in (cc.decode(None) if cc else []):
            quadro(f)
        if not tempos:
            return arq, [], {}, None
        tempos = segundos(tempos, taxa)
        r = falas(tempos, brilho, leituras)
        png = {}
        if com_recortes:
            import io
            from PIL import Image
            for t in {t for s in r for t in s[3]}:
                if t in recortes:
                    b = io.BytesIO(); Image.fromarray(recortes[t]).save(b, 'PNG'); png[t] = b.getvalue()
        return arq, r, png, None
    except Exception as e:                       # arquivo truncado ou ilegível: avisa e segue
        return arq, [], {}, repr(e)[:200]


def main():
    args = sys.argv[1:]
    jogo = args[0]; gravar = '--gravar' in args
    ids_pedidos = set(args[args.index('--ids') + 1].split(',')) if '--ids' in args else None
    recortes = args[args.index('--recortes') + 1] if '--recortes' in args else None
    if gravar and ids_pedidos:
        sys.exit('--ids é só para conferir; rode sem ele para gravar')
    sa = os.path.join(jogo, PREF.rstrip('/'))
    arqs = {}                                    # arquivo (hash) -> caminho (document tem prioridade)
    for pasta in ('resource/matrix', 'document/matrix'):
        d = os.path.join(sa, pasta)
        for n in (os.listdir(d) if os.path.isdir(d) else []):
            if n.lower().endswith('.usm'):
                arqs[n] = os.path.join(d, n)
    quais = LV.videos_do_manifesto(jogo); tit = LV.titulos(); manuais = LV.transcritas()
    alvos = {}; fora = collections.Counter()     # arquivo -> [(vídeo, [(Id, título)])]
    for arq, caminho in arqs.items():
        for video in quais.get(arq, []):
            ids = [(i, t) for i, t in tit.get(video, [])
                   if (i in ids_pedidos if ids_pedidos else i not in manuais and i not in SEM_FALA)]
            if not ids:
                fora['sem Id ou com legenda transcrita'] += 1; continue
            alvos.setdefault(arq, []).append((video, ids))
    texto_sbt = [a for a in alvos if any(t.strip() for _, _, t in LV.legendas(arqs[a]))]
    for a in texto_sbt:
        if not ids_pedidos:
            del alvos[a]; fora['com legenda em texto (legendas.json)'] += 1
    print('vídeos a analisar:', len(alvos), '| de fora:', dict(fora), flush=True)
    if recortes:
        os.makedirs(recortes, exist_ok=True)
    voc = vocabulario()
    import multiprocessing as mp
    achados = {}; erros = []
    with mp.Pool(max(1, NUCLEOS // 2)) as pool:
        tarefas = [(arqs[a], a, bool(recortes)) for a in sorted(alvos, key=lambda a: -os.path.getsize(arqs[a]))]
        for k, (arq, r, png, erro) in enumerate(pool.imap_unordered(analisar, tarefas), 1):
            if erro:
                erros.append((arq, erro))
                continue
            r = depurar(r, voc)
            if r:
                achados[arq] = r
                if recortes:
                    nome = alvos[arq][0][1][0][0]
                    for j, (_, _, _, t) in enumerate(r):
                        if t in png:
                            open(os.path.join(recortes, f'{nome}_{j}.png'), 'wb').write(png[t])
            if k % 20 == 0 or ids_pedidos:
                print(f'  {k}/{len(tarefas)}', flush=True)
    if erros:
        print('vídeos ilegíveis:', len(erros), erros[:3])
    novo = {}
    for arq, r in achados.items():
        for video, ids in alvos[arq]:
            cont = {'_nome': ids[0][1], '_ids': ' '.join(i for i, _ in ids)}
            for i, (ini, fim, txt, _) in enumerate(r):
                cont[str(i)] = {'_tempo': f'{ini:.2f}-{fim:.2f}', 'Text': [txt, None]}
            novo[LV.PREFIXO + video] = cont
    if ids_pedidos:
        for chave, c in novo.items():
            print(chave, c['_ids'])
            for k, v in c.items():
                if not k.startswith('_'):
                    print(' ', v['_tempo'], v['Text'][0].replace('\n', ' / '))
        return
    caminho = os.path.join(T.TEXTOS, SAIDA)
    antigo = T.ler(caminho) if os.path.exists(caminho) else {}
    cont = collections.Counter()
    for chave, c in novo.items():
        velhas = [v for k, v in antigo.get(chave, {}).items() if not k.startswith('_')]
        pt = {v['Text'][0]: v['Text'][1] for v in velhas if v['Text'][1] is not None}
        falas_novas = []; usadas = set()
        for k, v in c.items():
            if k.startswith('_'):
                continue
            # trecho que cai (na maior parte) numa fala já gravada: fica a fala do arquivo, com tempo, EN e PT (o EN
            # pode ter sido corrigido e trechos juntados à mão); vários trechos na mesma fala viram um só
            ini, fim = map(float, v['_tempo'].split('-'))

            def sobra(x):
                a, b = map(float, x['_tempo'].split('-'))
                return max(0.0, min(fim, b) - max(ini, a)) / max(fim - ini, 0.01)
            dentro = max(range(len(velhas)), key=lambda j: sobra(velhas[j]), default=None)
            if dentro is not None and sobra(velhas[dentro]) < 0.5:
                dentro = None
            if dentro is not None:
                if dentro not in usadas:
                    usadas.add(dentro); falas_novas.append(dict(velhas[dentro], Text=list(velhas[dentro]['Text'])))
                continue
            v['Text'][1] = pt.get(v['Text'][0]); falas_novas.append(v)
        # falas do arquivo sem trecho novo (acrescentadas à mão ou que o OCR deixou de achar) ficam
        falas_novas += [dict(x, Text=list(x['Text'])) for j, x in enumerate(velhas) if j not in usadas]
        falas_novas.sort(key=lambda x: float(x['_tempo'].split('-')[0]))
        for k in [k for k in c if not k.startswith('_')]:
            del c[k]
        for i, v in enumerate(falas_novas):
            c[str(i)] = v
        for k, v in c.items():
            if k.startswith('_'):
                continue
            if any(v is x or v == x for x in velhas):
                cont['mantidas do arquivo'] += 1
            cont['falas'] += 1; cont['já traduzidas' if v['Text'][1] is not None else 'pendentes'] += 1
    cont['vídeos com legenda desenhada'] = len(novo); cont['vídeos que saíram'] = len(set(antigo) - set(novo))
    print(dict(cont))
    if not gravar:
        print('Diagnóstico concluído (use --gravar).'); return
    ordem = lambda kv: (int(kv[1]['_ids'].split()[0]), kv[0])
    T.gravar(caminho, dict(sorted(novo.items(), key=ordem)))
    print('gravado:', os.path.relpath(caminho, T.RAIZ))


if __name__ == '__main__':
    main()
