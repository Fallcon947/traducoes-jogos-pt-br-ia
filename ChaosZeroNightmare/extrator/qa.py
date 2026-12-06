"""QA e auditoria das traduções do CZN (EN -> PT). Só o que for sinalizado volta para revisão.

Verificações por texto:
  marcas      – <...>, {...}, #xx#, [c]/[fc]/[/], %s diferentes do EN (o montador recusa esses textos)
  glossario   – termo do glossário no EN sem a tradução padronizada no PT
  genero      – "(a)", "o(a)", "/a": o protagonista é o "Comandante" de qualquer gênero; reescreva sem marcar
  tamanho     – PT muito maior ou menor que o EN (possível corte ou alucinação)
  longo       – na interface, PT com mais de 1,6x os bytes do EN (botões e menus podem não caber)
  repeticao   – trecho repetido em loop
  ingles      – PT igual ao EN, com frase em inglês

Uso (a partir de ChaosZeroNightmare/):
  python extrator/qa.py                 # todos os textos traduzidos + espaço no text.db
  python extrator/qa.py historia/       # só os arquivos de textos/ que começam com o prefixo
  python extrator/qa.py --lote L0001    # só um lote (traducao/lotes/L0001_pt.json)
Grava traducao/qa.json ({tipo: [{arq, chave, en, pt, problema}]}) e imprime as contagens.

Espaço: o text.db não pode crescer. O relatório mostra quantos bytes o PT acrescenta ao text.db e quanto
sobra da folga dos textos legados (enact@, ~917 KB, que o montador esvazia se precisar). Os story.db têm
folga de sobra (os outros idiomas das falas traduzidas são esvaziados).
"""
import collections
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding='utf-8')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import lotes  # noqa: E402
import textos as T  # noqa: E402

MARCAS = re.compile(r'<[^>]*>|\{[^}]*\}|#[a-z_]+#|\[/?[a-z]{0,3}\]|\$[^$\s]+\$|%[0-9.]*[sdf]')
RE_NEUTRO = re.compile(r'\b\w+ ?\((?:a|as|o|os)\)|\b\w+[oa]/[ao]s?\b')
RE_LOOP = re.compile(r'(.{6,}?)(?:\W*\1){3,}', re.S)
FOLGA_LEGADO = 917222   # bytes liberados ao esvaziar os textos enact@ (build 196, teste D)
_G = None


def marcas(s):
    return collections.Counter(MARCAS.findall(s or ''))


def verificar(en, pt, arq=''):
    global _G
    if _G is None:
        _G = lotes.glossario()
    G, g = _G
    p = []
    if marcas(en) != marcas(pt):
        p.append('marcas')
    ptl = pt.lower()
    for t in G.termos_em(en, g):
        if t.get('traduzir') is False:
            if t['termo'].lower() not in ptl:
                p.append(f"glossario:{t['termo']}")
            continue
        palavra = t['traducao'].split()[0]
        raiz = palavra.lower()[:max(4, len(palavra) - 2)]
        if raiz not in ptl:
            p.append(f"glossario:{t['termo']}")
    if RE_NEUTRO.search(pt):
        p.append('genero')
    limpo_en = MARCAS.sub('', en)
    limpo_pt = MARCAS.sub('', pt)
    if len(limpo_en) >= 25 and not (0.45 <= len(limpo_pt) / max(1, len(limpo_en)) <= 2.2):
        p.append('tamanho')
    if arq.startswith('interface/') and len(pt.encode()) > 1.6 * len(en.encode()) + 4:
        p.append('longo')
    if RE_LOOP.search(pt) and not RE_LOOP.search(en):
        p.append('repeticao')
    if pt == en and re.search(r'[A-Za-z]{3,}\s+[A-Za-z]{3,}', limpo_en):
        p.append('ingles')
    return p


def espaco():
    """Bytes que o PT acrescenta ao text.db (só textos com PT diferente do EN, fora do legado)."""
    extra = 0
    for arq in T.arquivos():
        if T.espaco(arq) != 'text' or arq.startswith(lotes.IGNORAR):
            continue
        for v in T.ler(arq).values():
            if v[1] is not None and v[1] != v[0]:
                extra += len(v[1].encode()) - len(v[0].encode())
    return extra


def main():
    a = sys.argv[1] if len(sys.argv) > 1 else ''
    if a == '--lote':
        itens = lotes.itens_com_pt(sys.argv[2])
    else:
        itens = []
        for arq in T.arquivos():
            if arq.startswith(a) and not arq.startswith(lotes.IGNORAR):
                for k, v in T.ler(arq).items():
                    if v[1] is not None:
                        itens.append(dict(arq=arq, chave=k, en=v[0], pt=v[1]))
    res = collections.defaultdict(list)
    cont = collections.Counter()
    for x in itens:
        for prob in verificar(x['en'], x['pt'], x['arq']):
            tipo = prob.split(':')[0]
            cont[tipo] += 1
            res[tipo].append(dict(x, problema=prob))
    os.makedirs(T.TRADUCAO, exist_ok=True)
    saida = os.path.join(T.TRADUCAO, 'qa.json')
    json.dump(res, open(saida, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('verificados:', len(itens), '| sinalizados por tipo:', dict(cont), '->', saida)
    if a != '--lote':
        e = espaco()
        print(f'text.db: o PT acrescenta {e:+d} bytes; folga dos textos legados {FOLGA_LEGADO} '
              f'({100 * max(e, 0) / FOLGA_LEGADO:.1f}% usada). Acima de 100%, é preciso encurtar textos.')


if __name__ == '__main__':
    main()
