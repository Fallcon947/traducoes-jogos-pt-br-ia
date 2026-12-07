"""QA automático de traduções (EN -> PT). Só as linhas sinalizadas voltam para revisão.

Verificações:
  tags        – tags, placeholders ({0}, %s, 【kuroname】) e \\n literais diferentes do EN
  glossario   – termo do glossário no EN sem a tradução padronizada no PT, ou variante proibida no PT
  comandante  – "(a)", "o(a)", "/a" ou particípio/adjetivo com gênero referido ao Comandante
  tamanho     – PT muito maior ou menor que o EN (possível corte ou alucinação)
  repeticao   – trecho repetido em loop
  ingles      – PT igual ao EN sem ser caso de "manter original"
  acento      – '?' no lugar de letra acentuada ("voc?", "ap?s", " ? "): o texto passou por um terminal sem UTF-8
  acento?     – suspeita mais fraca do mesmo defeito ("est? ali")
  mojibake    – UTF-8 lido como Latin-1 ("Ã©") ou U+FFFD; controle: caractere de controle que o EN não tem
  misto       – palavras do inglês no meio do PT ("the", "will"... fora de nomes): retraduza a frase inteira
  marcas      – a mesma tag de abertura repetida em sequência
As verificações de codificação e de inglês misturado ficam em common/integridade.py (as mesmas no CZN).
Para corrigir o que foi sinalizado: python extrator/lotes.py revisar <qtd> --qa <tipo>.

Uso:
  python extrator/qa.py                 # todos os textos traduzidos de textos/
  python extrator/qa.py historia/01     # só os arquivos de textos/ que começam com o prefixo
  python extrator/qa.py --lote L0001    # só um lote (traducao/lotes/L0001_pt.json)
Grava traducao/qa.json ({tipo: [{arq, chave, linha, col, en, pt, problema}]}).
Imprime só as contagens; os detalhes vão para o arquivo.
"""
import collections, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import glossario
from memoria import manter_original
import textos as T
sys.path.append(os.path.join(os.path.dirname(T.RAIZ), 'common'))   # no fim: não encobre os módulos do jogo
import integridade as I

RE_TAG = re.compile(r'<[^<>]+>|\{\d+\}|%[sd]|【[^】]*】|\\n')
RE_NEUTRO = re.compile(r'\b\w+\((?:a|as|o|os)\)|\b\w+[oa]/[ao]s?\b')
# Comandante + (verbo de ligação) + palavra com gênero
RE_CMD = re.compile(r'\bComandante\b(?:,\s+você)?\s+(?:\w+\s+){0,2}?(?:está|estava|esteve|parece|parecia|ficou|fica|foi|é|era|'
                    r'anda|continua|permanece|se sente|sentiu-se)\s+(?:muito\s+|tão\s+|bem\s+)?'
                    r'(\w+(?:ado|ada|ido|ida|oso|osa|ado|eiro|eira|inho|inha))\b', re.I)
RE_CMD_VOC = re.compile(r'\b(?:o|a)\s+Comandante\s+(?:é|está|parece)\s+(\w+(?:ado|ada|ido|ida))\b', re.I)
RE_LOOP = re.compile(r'(.{6,}?)(?:\W*\1){3,}', re.S)
_G = None


def _tags(s):
    # o valor de <phonetic=...> é traduzido de propósito: compara só o nome da tag
    return collections.Counter(re.sub(r'^<phonetic=.*', '<phonetic>', t.lower()) for t in RE_TAG.findall(s))


def verificar(en, pt, fala=''):
    global _G
    if _G is None:
        _G = glossario.carregar()
    p = []
    if _tags(en) != _tags(pt):
        p.append('tags')
    ptl = pt.lower()
    for g in glossario.termos_em(en, _G):
        if g['termo'] in ('squad', 'EMP', 'Agent', 'Scavenger') or g['traducao'] == g['termo']:
            continue
        raiz = g['traducao'].lower().split()[0][:max(4, len(g['traducao'].split()[0]) - 2)]
        if raiz not in ptl:
            p.append(f"glossario:{g['termo']}")
    for g in _G:
        for v in g['variantes']:
            if len(v) > 4 and v != g['traducao'] and re.search(r'(?<!\w)' + re.escape(v) + r'(?!\w)', pt) \
                    and g['traducao'] not in pt and g['termo'] != 'frame':
                p.append(f'variante:{v}')
    if RE_NEUTRO.search(pt):
        p.append('comandante:(a)')
    if re.search(r'\bCommandant\b', en):
        for m in list(RE_CMD.finditer(pt)) + list(RE_CMD_VOC.finditer(pt)):
            p.append(f'comandante:{m.group(1)}'); break
    if len(en) >= 25 and not re.search(r'[぀-鿿]', en) and not (0.45 <= len(pt) / len(en) <= 2.2):
        p.append('tamanho')
    if RE_LOOP.search(pt) and not RE_LOOP.search(en):
        p.append('repeticao')
    if pt == en and not manter_original(en) and re.search(r'[a-z]{3,}\s+[a-z]{3,}', en):
        p.append('ingles')
    return p + I.verificar(en, pt)


def _rodar(itens, saida):
    res = collections.defaultdict(list); cont = collections.Counter()
    for x in itens:
        for prob in verificar(x['en'], x['pt'], x.get('quem', '')):
            tipo = prob.split(':')[0]; cont[tipo] += 1
            res[tipo].append(dict(x, problema=prob))
    json.dump(res, open(saida, 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    print('verificados:', len(itens), 'sinalizados por tipo:', dict(cont), '->', os.path.relpath(saida, T.RAIZ))


def main():
    a = sys.argv[1] if len(sys.argv) > 1 else ''
    if a == '--lote':
        import lotes
        itens = lotes.itens_com_pt(sys.argv[2])
    else:
        itens = [dict(arq=arq, chave=c, linha=k, col=col, en=en, pt=pt, quem=lin.get('_quem', ''))
                 for arq, c, k, col, en, pt, lin in T.entradas() if pt and arq.startswith(a)]
    _rodar(itens, os.path.join(T.TRADUCAO, 'qa.json'))
    if a != '--lote':
        I.avisar_soltos(T.RAIZ)


if __name__ == '__main__':
    main()
