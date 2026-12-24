"""Varredura automática de erros que dependem de contexto, sobre as cenas de textos/historia.

Verificações:
  genero_falante   – fala em 1ª pessoa com gênero ("obrigado", "estou cansada", "sozinho") contrário ao
                     gênero de quem fala (tabela FIXOS ou maioria das falas do próprio personagem)
  genero_terceiro  – "<Nome> está/parece/ficou … -ado/-ada" com gênero contrário ao do personagem
  comandante       – escolha do Comandante (302) ou fala de 【kuroname】 com 1ª pessoa com gênero
  tu               – formas de "tu" (contigo, teu, tens, és…) — o padrão do projeto é "você"
  frame_ela        – EN fala de frame/body com "it" e o PT usa "ela/dela" perto de "frame"
  incoerente       – a mesma fala EN do mesmo personagem traduzida de formas diferentes

Grava contexto/varredura.json ({tipo: [ {cena, id, quem, en, pt, nota} ]}),
contexto/generos.json (gênero inferido por falante) e imprime contagens.
"""
import collections, json, os, re, sys
sys.stdout.reconfigure(encoding='utf-8')
RAIZ = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import textos as T

FIXOS = {  # personagens principais (gênero conhecido)
    'F': 'Lucia Liv Nanami Karenina Bianca Vera Ayla Luna Qu Selena Rosetta Lamia Alpha Sophia Hanying Pulao '
         'Haicma Ishmael Leia Vanessa Bridget Nirvatia Adelyde Cordelia Jetavie Helentine Celica Veronica Lilith '
         'Eleanor Rusalka Teddy? No. 21 α Echo Cradle Wanshi? Yata Noctis? Iris Reika Saotome Yuka Saotome Sica '
         'Madam Monzano Chiko Diana Rosa Marlis Lena Tatyana Martha Arcana Lesti Melinoe Ophelia Bambinata '
         'Jagienka Eileena Lillian Rachel Margaret Serra Valeria Odile Yuko Kirishima Joanne Jamilah Alisa Grace '
         'Dolores Kurumi Tokisaki Leonie Aisling Hilda Yulia Leora Olivia Palma Renee Emma Lucille Herta Cassandra '
         'Flora Bella Mara Rebecca Cecily Suma Lumi Victoria Petra Yelena Elene Ellen Jada Chiko Kirishima Canary '
         'Natalie Gwynneth Eve Lulu Nia Mina Ann Raheleh Amberia Bonnie Amy Atiel Mother Mom Girl Little Girl '
         'Woman Wife Granny Wang Madam Raphael Female Researcher Female Voice Witch Haida Witch of the Sea '
         'Cinderella Dulcinea Mio Kurono Vie-chan Yoyo Morigan Shiva Chessia Snow Yui Hippocrates Vesalius Trojan Canon Windger Saran Cinderelik',
    'M': 'Lee Kamui Asimov Watanabe Roland Hassen Chrome Noan Nikola Vonnegut Changyu Camu Arius Lithos Azael '
         'Murray Gabriel Collins Dominik Ballard Cervantes Tavis Wells Haniff Eric Lloyd Villier '
         'Hans Simon Schulz Huaxu Larsen Old Man Allen Zack Chaofeng Landau Duheng Spooner Trillard Moineau Beardy '
         'Staessen Horst Zavier John Liszt Moore Zheng Aleksei Leonardo Haynes Kalon Dante Arnold Captain Gunnar '
         'Jonathan Crassus Chiron Zong Major Li Max Kouhei Wanxu Korolev Bruce Chris Stanley Cyril Issarius Shin '
         'Huainan Pickman Yan Zhen Commander Li Dimitri Clausen Martin Victor Kordes Kephart Boy Man Young Man A '
         'Nigel Nithart Norman Evan Thompson Kiske Leif Weixian Carl Hiro Charles Jerome Aston Michele '
         'Trout Kilgore Trout Thomas Hell Jorge Godwin Pieter Yoshihiro Osako Vergil Kai Assad Bancroft Father '
         'Male Researcher Old Tailor Psychologist John Wen Fann Ephialtes Discord Shorthalt Kurono-San Yarha Salans Lilin Musar',
}


GEN = re.compile(r"\b(obrigad[oa]|sozinh[oa]|cansad[oa]|preocupad[oa]|assustad[oa]|pront[oa]|"
                 r"cert[oa] de que|feliz[a]?|eu mesm[oa]|ansios[oa]|nervos[oa]|curios[oa]|"
                 r"(?:estou|sou|fiquei|estava|era|fui|me sinto|me senti|sinto-me|ando|continuo|"
                 r"tô|tou)\s+(?:muito\s+|tão\s+|um pouco\s+|bem\s+)?(\w+?(?:ad|id|os|eir|inh)[oa]))\b", re.I)
FIRST = re.compile(r'\b(eu|estou|sou|fiquei|estava|me|meu|minha|tô)\b', re.I)
TU = re.compile(r'\b(contigo|teu|tua|teus|tuas|tens|és|estás|podes|queres|sabes|vais|fizeste|disseste|'
                r'foste|estiveste|tiveste|deves)\b', re.I)
TERC = r'\b({n})\s+(?:\w+\s+)?(?:está|estava|parece|parecia|ficou|fica|foi|é|era|continua|permanece)\s+' \
       r'(?:muito\s+|tão\s+|bem\s+|um pouco\s+|meio\s+)?(\w+(?:ad|id|os)[oa])\b'
OUVINTE = re.compile(r'(?:\b(?:está|estiver|esteja|estava|parece|parecia|ficou|fica|ficar|seja|for|anda|'
                     r'pareça|sente)\s+(?:muito\s+|tão\s+|um pouco\s+|meio\s+|bem\s+)?|^(?:Um pouco|Muito|Tão)\s+)'
                     r'(\w+(?:ad|id|os|eir)o)\b', re.I | re.M)
EXC_FEM = {'pessoa', 'criança', 'vítima', 'testemunha'}


def genero_palavra(w):
    w = w.lower()
    if w.startswith(('obrigad', 'sozinh', 'cansad', 'preocupad', 'assustad', 'pront', 'ansios', 'nervos',
                     'curios', 'eu mesm', 'cert')) or re.search(r'(ad|id|os|eir|inh)[oa]$', w):
        last = w.split()[-1] if ' ' in w and not w.startswith('cert') else w
        if w.startswith('cert'):
            last = w.split()[0]
        return 'F' if last.endswith('a') else 'M' if last.endswith('o') else None
    return None


def marcas(pt):
    """Lista de (trecho, gênero) de 1ª pessoa com gênero."""
    r = []
    for m in GEN.finditer(pt):
        t = m.group(0)
        g = genero_palavra(m.group(2) if m.group(2) else m.group(1))
        if g:
            r.append((t, g))
    return r


def main():
    cenas = T.cenas()
    fix = {}
    falantes = collections.Counter(l[3] for ls in cenas.values() for l in ls if l[3])
    for g, s in FIXOS.items():
        for nome in falantes:
            if nome and (re.search(r'(?:^| )' + re.escape(nome) + r'(?: |$)', s) and len(nome) > 1):
                fix.setdefault(nome, g)
    # 1) gênero por maioria
    votos = collections.defaultdict(collections.Counter)
    for linhas in cenas.values():
        for i, t, col, quem, en, pt in linhas:
            if t == '301' and quem:
                for _, g in marcas(pt):
                    votos[quem][g] += 1
    generos = {}
    for q, c in votos.items():
        tot = sum(c.values()); g, n = c.most_common(1)[0]
        if q in fix:
            generos[q] = (fix[q], 'fixo', dict(c))
        elif tot >= 4 and n / tot >= 0.8:
            generos[q] = (g, 'maioria', dict(c))
    for q, g in fix.items():
        generos.setdefault(q, (g, 'fixo', {}))
    out = collections.defaultdict(list)

    def add(tipo, cena, i, quem, en, pt, nota):
        out[tipo].append(dict(cena=cena, id=i, col=col, quem=quem, en=en, pt=pt, nota=nota))
    nomes_g = {q: g for q, (g, _, _) in generos.items() if len(q) > 2 and re.match(r'^[A-Z][\w .\-]+$', q)}
    re_terc = re.compile(TERC.format(n='|'.join(sorted(map(re.escape, nomes_g), key=len, reverse=True))))
    trad = collections.defaultdict(set)
    for cena, linhas in cenas.items():
        for i, t, col, quem, en, pt in linhas:
            if not pt or pt == en:
                continue
            if t == '301' and quem in generos:
                g = generos[quem][0]
                for trecho, gm in marcas(pt):
                    if gm != g:
                        add('genero_falante', cena, i, quem, en, pt, f'{trecho} (falante {g})'); break
            if (t == '302' or quem == '【kuroname】') and FIRST.search(pt):
                ms = marcas(pt)
                if ms:
                    add('comandante', cena, i, quem, en, pt, ms[0][0])
            if t == '301' and 'Commandant' in en and quem != '【kuroname】':
                m = OUVINTE.search(pt)
                if m and not re.search(r'\b(he|him|his|it)\b', en):
                    add('comandante_ouvinte', cena, i, quem, en, pt, m.group(0))
            if TU.search(pt):
                add('tu', cena, i, quem, en, pt, TU.search(pt).group(0))
            if re.search(r'\bframes?\b', en, re.I) and re.search(r'\bit\b', en) and \
                    re.search(r'\bframe\b', pt, re.I) and re.search(r'\b(ela|dela|nela|a mesma)\b', pt):
                add('frame_ela', cena, i, quem, en, pt, '')
            for m in re_terc.finditer(pt):
                gm = genero_palavra(m.group(2))
                if gm and gm != nomes_g[m.group(1)] and m.group(2).lower() not in EXC_FEM:
                    add('genero_terceiro', cena, i, quem, en, pt, f'{m.group(0)} ({m.group(1)} {nomes_g[m.group(1)]})')
                    break
            if t == '301' and len(en) > 12:
                trad[(quem, en)].add(pt)
    for (quem, en), pts in trad.items():
        if len(pts) > 1:
            out['incoerente'].append(dict(quem=quem, en=en, pts=sorted(pts)))
    json.dump(out, open(os.path.join(RAIZ, 'contexto', 'varredura.json'), 'w', encoding='utf-8'),
              ensure_ascii=False, indent=0)
    json.dump({q: [g, o, c] for q, (g, o, c) in sorted(generos.items())},
              open(os.path.join(RAIZ, 'contexto', 'generos.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    print('falantes com gênero:', len(generos), '(fixos', sum(1 for v in generos.values() if v[1] == 'fixo'), ')')
    print('sinalizados:', {k: len(v) for k, v in out.items()},
          '| cenas:', len({x['cena'] for k, v in out.items() if k != 'incoerente' for x in v}))


if __name__ == '__main__':
    main()
