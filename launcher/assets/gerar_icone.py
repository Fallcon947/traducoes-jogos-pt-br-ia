"""Desenha o ícone do launcher Traduções PT-BR: um controle de videogame com um balão "PT".

Uso (Pillow, do requirements.txt): python gerar_icone.py launcher-icon.png launcher.ico
O ICO leva 256 px em PNG e 128, 64, 48, 32, 24 e 16 px em BMP com máscara (formato clássico, que o Explorer
e o compilador aceitam). De 32 px para baixo, o desenho é simplificado para continuar legível.
"""
import io
import struct
import sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter

FONTE = 'C:/Windows/Fonts/segoeuib.ttf'
FUNDO_A, FUNDO_B = (58, 82, 190), (22, 26, 48)      # azul do launcher → azul-marinho
CONTROLE = (240, 243, 250)
DETALHE = (30, 36, 56)
AZUL = (104, 136, 255)
VERDE = (24, 158, 88)
AMARELO = (255, 200, 50)
VERMELHO = (236, 84, 96)
BRANCO = (255, 255, 255)


def gradiente(lado, a, b):
    g = Image.new('RGB', (lado, lado))
    px = g.load()
    for y in range(lado):
        for x in range(lado):
            t = min(1.0, (0.35 * x + y) / (1.35 * (lado - 1)))
            px[x, y] = tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))
    return g


def sombra(base, desenho, k, deslocamento=20, raio=26, alfa=140):
    s = Image.new('RGBA', base.size, (0, 0, 0, 0))
    desenho(ImageDraw.Draw(s), (0, 0, 0, alfa), deslocamento * k)
    base.alpha_composite(s.filter(ImageFilter.GaussianBlur(raio * k)))


def controle(d, cor, dy, k, escala=1.0, cx=512, cy=600):
    """Corpo do controle: barra arredondada + duas alças."""
    def p(x, y):
        return (cx + (x - 512) * escala) * k, (cy + (y - 600) * escala + dy / k) * k
    x0, y0 = p(170, 440); x1, y1 = p(854, 690)
    d.rounded_rectangle((x0, y0, x1, y1), 150 * escala * k, fill=cor)
    for (ax, ay, bx, by) in ((150, 520, 430, 830), (594, 520, 874, 830)):
        a = p(ax, ay); b = p(bx, by)
        d.ellipse((a[0], a[1], b[0], b[1]), fill=cor)


def detalhes(d, k, escala=1.0, cx=512, cy=600, simples=False):
    def p(x, y):
        return (cx + (x - 512) * escala) * k, (cy + (y - 600) * escala) * k
    s = escala * k
    # direcional
    ox, oy = p(340, 585)
    braco, larg = 120 * s, 44 * s
    d.rounded_rectangle((ox - braco / 2, oy - larg / 2, ox + braco / 2, oy + larg / 2), 10 * s, fill=DETALHE)
    d.rounded_rectangle((ox - larg / 2, oy - braco / 2, ox + larg / 2, oy + braco / 2), 10 * s, fill=DETALHE)
    # quatro botões
    bx, by = p(684, 585)
    r, dist = (40 if simples else 33) * s, (66 if simples else 62) * s
    for (dx, dy, cor) in ((0, -1, VERDE), (1, 0, AMARELO), (0, 1, AZUL), (-1, 0, VERMELHO)):
        d.ellipse((bx + dx * dist - r, by + dy * dist - r, bx + dx * dist + r, by + dy * dist + r), fill=cor)
    if not simples:
        # botões centrais e analógicos
        for x in (468, 556):
            c = p(x, 520)
            d.rounded_rectangle((c[0] - 26 * s, c[1] - 11 * s, c[0] + 26 * s, c[1] + 11 * s), 11 * s, fill=(170, 178, 198))
        for x in (420, 604):
            c = p(x, 690)
            d.ellipse((c[0] - 50 * s, c[1] - 50 * s, c[0] + 50 * s, c[1] + 50 * s), fill=DETALHE)
            d.ellipse((c[0] - 30 * s, c[1] - 30 * s, c[0] + 30 * s, c[1] + 30 * s), fill=(62, 72, 102))


def balao(d, cor, dy, k, caixa, cauda, raio):
    x0, y0, x1, y1 = (v * k for v in caixa)
    d.rounded_rectangle((x0, y0 + dy, x1, y1 + dy), raio * k, fill=cor)
    d.polygon([(x * k, y * k + dy) for x, y in cauda], fill=cor)


def texto(d, centro, s, tam, cor):
    f = ImageFont.truetype(FONTE, int(tam))
    l, t, r, b = d.textbbox((0, 0), s, font=f)
    d.text((centro[0] - (l + r) / 2, centro[1] - (t + b) / 2), s, font=f, fill=cor)


def desenhar(lado=1024):
    simples = lado <= 32
    sem_balao = lado <= 24
    S = 8 if lado < 64 else 4 if lado < 256 else 2   # supersampling
    L = lado * S
    k = L / 1024
    mascara = Image.new('L', (L, L), 0)
    ImageDraw.Draw(mascara).rounded_rectangle((0, 0, L - 1, L - 1), int(200 * k), fill=255)
    base = Image.new('RGBA', (L, L), (0, 0, 0, 0))
    base.paste(gradiente(256, FUNDO_A, FUNDO_B).resize((L, L), Image.BICUBIC), (0, 0), mascara)

    if sem_balao:
        esc, cx, cy = 1.32, 512, 560
    elif simples:
        esc, cx, cy = 1.12, 470, 640
    else:
        esc, cx, cy = 1.0, 512, 600
    sombra(base, lambda d, c, dy: controle(d, c, dy, k, esc, cx, cy), k)
    camada = Image.new('RGBA', (L, L), (0, 0, 0, 0))
    d = ImageDraw.Draw(camada)
    controle(d, CONTROLE, 0, k, esc, cx, cy)
    detalhes(d, k, esc, cx, cy, simples)
    base.alpha_composite(camada)

    if not sem_balao:
        if simples:
            caixa, cauda, raio = (470, 70, 960, 430), [(560, 410), (500, 530), (690, 420)], 110
            centro, tam = (715, 250), 300
        else:
            caixa, cauda, raio = (560, 96, 920, 356), [(640, 340), (600, 430), (740, 345)], 84
            centro, tam = (740, 218), 190
        sombra(base, lambda d, c, dy: balao(d, c, dy, k, caixa, cauda, raio), k, 14, 18, 150)
        camada = Image.new('RGBA', (L, L), (0, 0, 0, 0))
        d = ImageDraw.Draw(camada)
        balao(d, VERDE, 0, k, caixa, cauda, raio)
        texto(d, (centro[0] * k, centro[1] * k), 'PT', tam * k, BRANCO)
        if not simples:
            fy = (centro[1] + tam * 0.40) * k
            d.rounded_rectangle(((centro[0] - tam * 0.5) * k, fy, (centro[0] + tam * 0.5) * k, fy + 24 * k), 12 * k, fill=AMARELO)
        base.alpha_composite(camada)

    final = Image.new('RGBA', (L, L), (0, 0, 0, 0))
    final.paste(base, (0, 0), mascara)
    return final.resize((lado, lado), Image.LANCZOS)


TAMANHOS = [256, 128, 64, 48, 32, 24, 16]


def entrada_bmp(im):
    """DIB 32 bits de baixo para cima + máscara AND (zerada), como o Windows espera em ícones clássicos."""
    w, h = im.size
    cabecalho = struct.pack('<IiiHHIIiiII', 40, w, h * 2, 1, 32, 0, 0, 0, 0, 0, 0)
    r, g, b, a = im.split()
    bgra = Image.merge('RGBA', (b, g, r, a)).transpose(Image.FLIP_TOP_BOTTOM).tobytes()
    linha_mascara = ((w + 31) // 32) * 4
    return cabecalho + bgra + bytes(linha_mascara * h)


def entrada_png(im):
    buf = io.BytesIO()
    im.save(buf, format='PNG', optimize=True)
    return buf.getvalue()


def gravar_ico(caminho, imagens):
    """ICO com 256 px em PNG (padrão desde o Vista) e os demais em BMP, para qualquer leitor."""
    dados = [entrada_png(im) if im.size[0] >= 256 else entrada_bmp(im) for im in imagens]
    saida = struct.pack('<HHH', 0, 1, len(imagens))
    pos = 6 + 16 * len(imagens)
    for im, d in zip(imagens, dados):
        w = im.size[0]
        saida += struct.pack('<BBBBHHII', w % 256, w % 256, 0, 0, 1, 32, len(d), pos)
        pos += len(d)
    with open(caminho, 'wb') as f:
        f.write(saida + b''.join(dados))


def main(png, ico):
    desenhar(1024).save(png, optimize=True)
    gravar_ico(ico, [desenhar(t).convert('RGBA') for t in TAMANHOS])


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2])
