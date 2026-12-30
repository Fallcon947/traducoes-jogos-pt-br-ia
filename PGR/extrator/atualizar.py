"""Atualiza textos/ depois de uma atualização do jogo: EN novo, textos novos e onde cada tabela está.

Uso (antes, reextraia o jogo: python extrator/extrair_textos.py "<jogo>/PGR_Data/StreamingAssets" extracao):
  python extrator/atualizar.py "<pasta do jogo>"            # mostra o que mudou, não grava
  python extrator/atualizar.py "<pasta do jogo>" --gravar   # grava textos/ e traducao/indice.json

Para cada tabela das cenas, da interface, de traducao/alvos.json ou que já tem textos, e para os prefabs:
  - EN igual: mantém o PT;
  - EN mudou: grava o EN novo com PT null (volta para os lotes; o PT antigo fica em "_antes" da linha);
  - célula nova que é texto exibido: entra com PT null, ou com o PT de uma célula que saiu do mesmo
    container com o mesmo EN (o jogo trocou só a chave, como o path_id de um prefab reconstruído);
  - célula que sumiu do jogo: sai de textos/;
  - prefab cujo bundle saiu do jogo ou não é a cópia em uso: movido para o bundle de mesmo nome na outra pasta
    (o jogo baixa a versão nova em document/, ou apaga essa cópia e volta à de resource/) ou, sem ele, procurado pelo nome (_nome) nos bundles da mesma pasta;
  - cena no formato novo (drama): a chave é a posição na lista, que anda quando entra uma fala no meio; o PT
    segue o EN (e quem fala), não a posição.
Cenas novas vão para o arquivo do capítulo (mapa de extracao/). Depois rode lotes.py e aplicar.py.
Só lê a pasta do jogo; nunca grava nela.
"""
import collections, hashlib, json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import textos as T
from aplicar import original, hashes_nossos, sha1_do_indice, PREF, NUCLEOS


def _ler_bundle(args):
    """Worker: {container: {linha: {col: EN, '_quem', '_tipo'}}} e {path_id: EN} dos prefabs."""
    jogo, rel, conts, cols_existentes, alvos_tab, prefab, nossos = args
    from bundle_pgr import abrir
    try:
        raw = original(jogo, PREF + rel, nossos)
    except (FileNotFoundError, RuntimeError) as e:
        return rel, None, None, repr(e)[:200]
    env = abrir(raw); tabs = {}
    for c, obj in env.container.items():
        if c not in conts or obj.type.name != 'TextAsset':
            continue
        bruto = obj.read().m_Script.encode('utf-8', 'surrogateescape')
        tab = T.ler_tabela(bruto)
        if tab is None:
            continue
        cab, linhas = tab; ex = cols_existentes.get(c, {}); r = {}
        quem = T.quem_drama(bruto) if T.DRAMA in c else {}
        for k, lin in zip(T.chaves_linhas(linhas), linhas):
            d = {}
            for col, v in zip(cab, lin):
                if col in ex.get(k, ()) or T.celula_alvo(c, cab, lin, col, v, alvos_tab.get(c)):
                    d[col] = v
            if d:
                if T.FILMES in c and 'Type' in cab:
                    d['_tipo'] = str(lin[cab.index('Type')])
                    if d['_tipo'] == '301' and 'Params[1]' in cab:
                        d['_quem'] = lin[cab.index('Params[1]')]
                elif quem and str(k).isdigit():
                    d.update(quem.get(int(k), {}))
                r[k] = d
        tabs[c] = r
    pref = None
    if prefab is not None:           # set() = tela nova, ainda sem textos: ler também
        pref = {}
        for obj in env.objects:
            if obj.type.name == 'MonoBehaviour':
                try:
                    v = obj.read_typetree().get('m_Text')
                except Exception:
                    continue
                if isinstance(v, str) and (str(obj.path_id) in prefab or T.eh_texto(v)):
                    pref[str(obj.path_id)] = v
    return rel, tabs, pref, None


def _prefabs_no_bundle(args):
    """Worker: quais dos nomes de prefab procurados aparecem no bundle (sem o parsing do UnityPy)."""
    caminho, rel, nomes = args
    from prefiltro import primeiros_dados
    try:
        dados = primeiros_dados(caminho)
    except Exception:
        return rel, []
    return rel, [n for n in nomes if n.encode('utf-8') in dados]


def copias_antigas(jogo, bundles, nossos):
    """Bundles que têm cópia nas duas pastas e não são a que o jogo usa. Vale a de document/ quando o original
    dela é o do índice do jogo (a de resource/ é a versão de fábrica); com outro SHA-1, ela é sobra (ex.: reposta
    do backup ao restaurar) e vale a de resource/. As fora de uso contam como removidas."""
    idx = sha1_do_indice(jogo); r = set(); vale = {}
    for b in bundles:
        doc = b.replace('resource/', 'document/', 1); res = b.replace('document/', 'resource/', 1)
        if doc not in vale:
            vale[doc] = None
            if idx.get(doc) and all(os.path.exists(os.path.join(jogo, PREF + x)) for x in (doc, res)):
                try:
                    vale[doc] = hashlib.sha1(original(jogo, PREF + doc, nossos)).hexdigest() == idx[doc]
                except (FileNotFoundError, RuntimeError):
                    pass
        if vale[doc] is not None and b == (res if vale[doc] else doc):
            r.add(b)
    return r


def realocar_prefabs(jogo, existente, arq_de, prefabs, antigas=frozenset()):
    """Prefabs cujo bundle saiu do jogo: acha pelo nome do prefab (_nome) o bundle que o tem agora e move a
    chave para ele (o PT segue; o path_id que mudou é resolvido pelo EN na mescla). Devolve [[de, para]]."""
    outra = lambda b: b.replace('document/', 'resource/', 1) if b.startswith('document/') else b.replace('resource/', 'document/', 1)
    faltam = {b: existente[T.PREFAB + b].get('_nome') for b in prefabs
              if T.PREFAB + b in existente and (b in antigas or not os.path.exists(os.path.join(jogo, PREF + b)))}
    if not faltam:
        return []
    pastas = sorted({os.path.dirname(b) for b in faltam})
    mesmo = {b: outra(b) for b in faltam if os.path.exists(os.path.join(jogo, PREF + outra(b)))}
    nomes = sorted({n for b, n in faltam.items() if n and b not in mesmo})
    rels = [d + '/' + n for d in pastas if nomes and os.path.isdir(os.path.join(jogo, PREF + d))
            for n in os.listdir(os.path.join(jogo, PREF + d)) if n.endswith('.uab')]
    print(f'prefabs em bundles removidos: {len(faltam)}; procurando em {len(rels)} bundles', flush=True)
    import multiprocessing as mp
    achado = collections.defaultdict(set)
    with mp.Pool(NUCLEOS) as pool:
        for rel, ns in pool.imap_unordered(_prefabs_no_bundle, [(os.path.join(jogo, PREF + r), r, nomes) for r in rels],
                                           chunksize=16):
            for n in ns:
                achado[n].add(rel)
    movidos = []
    for b, nome in sorted(faltam.items()):
        novos = {mesmo[b]} if b in mesmo else set(achado.get(nome, ()))
        if len(novos) != 1:
            continue                     # não achou ou ambíguo: fica como está e aparece nos ausentes
        novo = novos.pop(); de, para = T.PREFAB + b, T.PREFAB + novo
        dados = existente.pop(de); arq = arq_de.pop(de); prefabs.pop(b)
        if para in existente:            # dois bundles antigos viraram um só
            existente[para].update({k: v for k, v in dados.items() if not k.startswith('_')})
        else:
            existente[para] = dados; arq_de[para] = arq
        prefabs[novo] = set(k for k in existente[para] if not k.startswith('_'))
        movidos.append([b, novo])
    return movidos


def mover_cenas(arquivos, cenas):
    """Leva para o arquivo certo as cenas cujo capítulo mudou de número ou de nome no jogo
    (ex.: "044 44 …" → "045 44 …"). Altera `arquivos` ({arq: {container: dados}}) e devolve [[de, para, n]]."""
    mov = collections.Counter()
    for arq in list(arquivos):
        for chave in [c for c in arquivos[arq] if T.eh_cena(c)]:
            novo = T.destino(chave, cenas)
            if novo != arq:
                arquivos[novo][chave] = arquivos[arq].pop(chave); mov[(arq, novo)] += 1
    for arq in list(arquivos):          # mantém a ordem da história dentro de cada arquivo
        if any(d == arq for _, d in mov):
            ordem = lambda c: cenas.get(T.nome_cena(c), ('', 0, ''))[1]
            arquivos[arq] = dict(sorted(arquivos[arq].items(), key=lambda kv: ordem(kv[0])))
    return [[a, d, n] for (a, d), n in mov.items()]


def main():
    jogo = sys.argv[1]; gravar = '--gravar' in sys.argv
    man = json.load(open(os.path.join(T.RAIZ, 'manifest.json'), encoding='utf-8'))
    nossos = hashes_nossos(jogo, man)
    mapa = json.load(open(os.path.join(T.RAIZ, 'extracao', '_mapa.json'), encoding='utf-8'))
    onde = {}
    for a in mapa['arquivos']:          # a versão de document tem prioridade (é a que o jogo usa)
        if a['container'] not in onde or a['bundle'].startswith('document/'):
            onde[a['container']] = a['bundle']
    alvos = T.alvos(); ind = T.indice()

    # o que já existe em textos/
    existente = {}; arq_de = {}; cols_ex = collections.defaultdict(dict)
    for arq, chave, cont in T.todos():
        existente[chave] = cont; arq_de[chave] = arq
        if not chave.startswith(T.PREFAB):
            for k, lin in cont.items():
                if not k.startswith('_'):
                    cols_ex[chave][k] = {c for c in lin if not c.startswith('_')}

    prefabs = {chave[len(T.PREFAB):]: set(k for k in cont if not k.startswith('_'))
               for chave, cont in existente.items() if chave.startswith(T.PREFAB)}
    antigas = copias_antigas(jogo, set(prefabs) | set(alvos.get('prefabs', [])) | {b for bs in ind['tabelas'].values() for b in bs},
                             nossos)
    if antigas:
        print('cópias que o jogo não usa (vale a da outra pasta):', len(antigas), flush=True)

    # containers a ler: os que têm textos, cenas, interface e alvos
    quer = set(c for c in existente if not c.startswith(T.PREFAB))
    quer |= {c for c in onde if T.eh_cena(c) or c in T.TABELAS_UI or c in alvos['tabelas']}
    por_bundle = collections.defaultdict(set)
    for c in quer:
        b = onde.get(c) if (onde.get(c) or '').startswith('document/') else None
        velho = (ind['tabelas'].get(c) or [None])[0]
        if velho and (velho in antigas or not os.path.exists(os.path.join(jogo, PREF + velho))):
            velho = None            # o jogo removeu o bundle do índice: vale onde a extração achou a tabela
        b = b or velho or onde.get(c)
        if b:
            por_bundle[b].add(c)
    for b in alvos.get('prefabs', []):
        if b in antigas:                 # alvo gravado com a outra pasta: vale a cópia em uso
            b = b.replace('document/', 'resource/', 1) if b.startswith('document/') else b.replace('resource/', 'document/', 1)
            if T.PREFAB + b not in existente:
                prefabs.setdefault(b, set())
        elif (os.path.exists(os.path.join(jogo, PREF + b)) or not os.path.exists(
                os.path.join(jogo, PREF + b.replace('document/', 'resource/', 1)))):
            prefabs.setdefault(b, set())
    realocados = realocar_prefabs(jogo, existente, arq_de, prefabs, antigas)
    if realocados:
        print('prefabs realocados para o bundle novo:', len(realocados), flush=True)
    bundles = sorted(set(por_bundle) | set(prefabs))
    tarefas = [(jogo, b, por_bundle.get(b, set()), {c: cols_ex[c] for c in por_bundle.get(b, ()) if c in cols_ex and T.DRAMA not in c},
                alvos['tabelas'], prefabs.get(b) if b in prefabs else None, nossos) for b in bundles]
    print('bundles a ler:', len(tarefas), flush=True)

    import multiprocessing as mp
    jogo_tabs = {}; jogo_pref = {}; erros = []; novo_ind = {}
    with mp.Pool(NUCLEOS) as pool:
        for k, (rel, tabs, pref, erro) in enumerate(pool.imap_unordered(_ler_bundle, tarefas, chunksize=2), 1):
            if erro:
                erros.append((rel, erro)); continue
            for c, r in tabs.items():
                jogo_tabs[c] = r; novo_ind[c] = [rel]
            if pref is not None:
                jogo_pref[T.PREFAB + rel] = pref
            if k % 200 == 0:
                print(f'  {k}/{len(tarefas)}', flush=True)
    if erros:
        print('bundles ausentes ou ilegíveis (textos mantidos como estão):', len(erros), erros[:3])

    cenas = T.mapa_cenas(); total = collections.Counter(); arquivos = collections.defaultdict(dict)
    for chave, cont_ex in existente.items():
        arquivos[arq_de[chave]][chave] = cont_ex
    det = {}
    def mesclar(chave, jogo_linhas, eh_pref):
        cont = collections.Counter(); ex = []
        dados = existente.get(chave); novo = None
        if dados is None:
            dados = {}
            if chave in jogo_tabs and T.eh_cena(chave):
                info = cenas.get(T.nome_cena(chave))
                if info and info[2]:
                    dados['_nome'] = info[2]
            novo = T.destino(chave, cenas)
        # PT das células que vão sair, pelo EN: o jogo às vezes só troca a chave (path_id do prefab
        # reconstruído, linha renumerada), e a célula nova com o mesmo EN reaproveita a tradução
        saem = {}
        for k, lin in dados.items():
            if k.startswith('_'):
                continue
            for col, v in lin.items():
                if not col.startswith('_') and v[1] is not None and col not in jogo_linhas.get(k, {}):
                    saem.setdefault(v[0], v[1])
        por_en = {}                      # drama: PT por (quem fala, EN) e só por EN
        if T.DRAMA in chave:
            for k, lin in dados.items():
                if not k.startswith('_'):
                    for col, v in lin.items():
                        if not col.startswith('_') and v[1] is not None:
                            por_en.setdefault((lin.get('_quem'), v[0]), v[1]); por_en.setdefault(v[0], v[1])
        for k in [k for k in dados if not k.startswith('_')]:
            if k not in jogo_linhas:
                del dados[k]; cont['linhas removidas'] += 1
        for k, cols in jogo_linhas.items():
            lin = dados.setdefault(k, {})
            for col, en in cols.items():
                if col.startswith('_'):
                    lin[col] = en; continue
                v = lin.get(col)
                if v is None and en in por_en:
                    lin[col] = [en, por_en.get((cols.get('_quem'), en), por_en[en])]
                    cont['chave nova, PT reaproveitado'] += 1
                elif v is None and en in saem:
                    lin[col] = [en, saem[en]]; cont['chave nova, PT reaproveitado'] += 1
                elif v is None:
                    lin[col] = [en, None]; cont['textos novos'] += 1
                elif v[0] != en and en in por_en:
                    lin[col] = [en, por_en.get((cols.get('_quem'), en), por_en[en])]
                    lin.pop('_antes', None); cont['chave nova, PT reaproveitado'] += 1
                elif v[0] != en:
                    if v[1] is not None:
                        lin['_antes'] = {**lin.get('_antes', {}), col: v}
                    lin[col] = [en, None]; cont['EN mudou'] += 1
                    if len(ex) < 3:
                        ex.append([k, col, v[0], en])
            for col in [c for c in lin if not c.startswith('_') and c not in cols]:
                del lin[col]; cont['células removidas'] += 1
            if not any(not c.startswith('_') for c in lin):
                del dados[k]
        if novo and any(not k.startswith('_') for k in dados):
            arquivos[novo][chave] = dados; existente[chave] = dados; cont['containers novos'] += 1
        if cont:
            det[chave] = dict(cont, exemplos=ex) if ex else dict(cont)
            total.update(cont)
    for c, r in jogo_tabs.items():
        mesclar(c, r, False)
    for chave, pref in jogo_pref.items():
        mesclar(chave, {k: {'m_Text': v} for k, v in pref.items()}, True)
    movidas = mover_cenas(arquivos, cenas)
    if movidas:
        total['cenas movidas de arquivo'] = len(movidas); det['_cenas_movidas'] = movidas
    if realocados:
        total['prefabs realocados'] = len(realocados); det['_prefabs_realocados'] = realocados
    print(dict(total), '| detalhes em traducao/atualizacao.json')
    json.dump(det, open(os.path.join(T.TRADUCAO, 'atualizacao.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    if not gravar:
        print('Diagnóstico concluído (use --gravar).'); return
    for arq, conts in arquivos.items():
        caminho = os.path.join(T.TEXTOS, arq)
        if conts:
            T.gravar(caminho, conts)
        elif os.path.exists(caminho):
            os.remove(caminho)        # ficou vazio (as cenas foram para outro arquivo)
    ind['tabelas'].update(novo_ind)
    json.dump(ind, open(os.path.join(T.TRADUCAO, 'indice.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=0)
    print('textos/ e traducao/indice.json gravados')


if __name__ == '__main__':
    main()
