"""Verificação dos textos de um pull request contra a base (roda no GitHub Actions e na máquina de quem envia).

Uso (a partir da pasta do jogo):  python ../common/verificar_pr.py [base]      (base padrão: origin/main)

Compara cada arquivo de textos/ alterado no branch com a versão da base e falha (código 1) se:
  - o arquivo não é JSON em UTF-8 ou está fora do formato do projeto (conserte com "lotes.py formatar");
  - um texto foi acrescentado ou removido, ou o EN ou quem fala mudaram (só o extrator do mantenedor muda isso);
  - um PT novo ou alterado vem corrompido (acento trocado por "?", mojibake, caractere de controle);
  - há lotes (traducao/lotes/) ou o qa.json no commit;
  - o progresso do ROADMAP.md não foi regravado depois da mudança (rode "lotes.py estado" e commite o que ele mudar).
Quando é o próprio jogo que muda (o extrator trouxe uma versão nova), textos acrescentados, removidos ou com EN ou quem
fala alterados são esperados: com ATUALIZACAO_DO_JOGO=1, viram avisos listados, e o resto continua a bloquear.
O GitHub Actions não define essa variável: lá, o check de um PR desses fica vermelho.
Também roda o QA do jogo só nos PT novos ou alterados e lista o que ele sinalizar, sem falhar: o QA tem falsos
positivos, e quem revisa o PR decide.
"""
import collections
import json
import os
import re
import subprocess
import sys

PASTA = os.getcwd()
sys.path.insert(0, os.path.join(PASTA, 'extrator'))
sys.path.insert(1, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from common import integridade as I  # noqa: E402
from common import lotes as L  # noqa: E402


def git(*args, ok=False):
    r = subprocess.run(['git', *args], capture_output=True, cwd=PASTA)
    if r.returncode and not ok:
        sys.exit(f'git {" ".join(args)}: {r.stderr.decode(errors="replace").strip()}')
    return r.stdout if r.returncode == 0 else None


def main():
    for s in (sys.stdout, sys.stderr):
        s.reconfigure(encoding='utf-8')
    base = sys.argv[1] if len(sys.argv) > 1 else 'origin/main'
    from lotes import JOGO
    import qa
    pasta_git = git('rev-parse', '--show-prefix').decode().strip()      # ex.: "PGR/"
    mudados = [p for p in git('diff', '--name-only', f'{base}...HEAD', '--', '.').decode().splitlines()]
    erros, avisos = [], collections.Counter()
    do_jogo = []   # o que só o extrator muda
    if os.environ.get('ATUALIZACAO_DO_JOGO') != '1':
        do_jogo = erros
    sinalizados = []

    for p in mudados:
        rel = p[len(pasta_git):] if p.startswith(pasta_git) else p
        if rel.startswith('traducao/lotes/') or rel == 'traducao/qa.json':
            if os.path.exists(os.path.join(PASTA, rel)):
                erros.append(f'{p}: lotes e qa.json não vão para o git (git rm --cached {p})')

    textos = [p[len(pasta_git):] for p in mudados if p.startswith(pasta_git + 'textos/') and p.endswith('.json')]
    total_novos = 0
    for rel in textos:
        arq = rel[len('textos/'):]
        caminho = os.path.join(PASTA, rel)
        if not os.path.exists(caminho):
            do_jogo.append(f'{rel}: arquivo removido (só o extrator do mantenedor remove arquivos de textos/)')
            continue
        with open(caminho, 'rb') as f:
            bruto = f.read()
        try:
            dados = json.loads(bruto.decode('utf-8'))
        except ValueError as e:
            erros.append(f'{rel}: não é JSON em UTF-8 ({e})')
            continue
        if bruto != JOGO.formatar(dados).encode('utf-8'):
            erros.append(f'{rel}: fora do formato do projeto (rode "python extrator/lotes.py formatar")')
        antigo = git('show', f'{base}:{pasta_git}{rel}', ok=True)
        if antigo is None:
            do_jogo.append(f'{rel}: arquivo novo (só o extrator do mantenedor cria arquivos de textos/)')
            continue
        velhos = {JOGO.id(x): x for x in JOGO.celulas(arq, json.loads(antigo.decode('utf-8')))}
        novos = {JOGO.id(x): x for x in JOGO.celulas(arq, dados)}
        for i in velhos.keys() - novos.keys():
            do_jogo.append(f'{rel}: texto removido {"/".join(i[1:])}')
        for i in novos.keys() - velhos.keys():
            do_jogo.append(f'{rel}: texto acrescentado {"/".join(i[1:])}')
        for i in velhos.keys() & novos.keys():
            v, n = velhos[i], novos[i]
            ident = '/'.join(i[1:])
            if v['en'] != n['en']:
                do_jogo.append(f'{rel}: o EN de {ident} mudou (o EN nunca se edita)')
            if (v.get('quem') or '') != (n.get('quem') or ''):
                do_jogo.append(f'{rel}: quem fala em {ident} mudou')
            if n['pt'] is None or n['pt'] == v['pt']:
                continue
            total_novos += 1
            for prob in I.corrompido(n['en'], n['pt']):
                erros.append(f'{rel}: {ident}: PT com {prob}: {n["pt"][:80]!r}')
            for prob in qa.verificar(n['en'], n['pt'], n) + I.verificar(n['en'], n['pt']):
                avisos[prob.split(':')[0]] += 1
                sinalizados.append(f'{arq}|{ident}|{prob}|{L.linha(n["en"])[:70]}|{L.linha(n["pt"])[:70]}')

    if textos:
        status = os.path.join(PASTA, 'ROADMAP.md')
        antes = open(status, encoding='utf-8').read() if os.path.exists(status) else ''
        import io
        from contextlib import redirect_stdout
        with redirect_stdout(io.StringIO()):
            L.estado(JOGO)
        depois = open(status, encoding='utf-8').read() if os.path.exists(status) else ''
        sem_data = lambda s: re.sub(r'\d{4}-\d{2}-\d{2}|\d{2}/\d{2}/\d{4}', '', s)
        if sem_data(antes) != sem_data(depois):
            erros.append('Progresso do ROADMAP.md desatualizado: rode "python extrator/lotes.py estado" e commite o que ele mudar')

    print(f'{JOGO.NOME}: {len(textos)} arquivo(s) de textos/ alterado(s), {total_novos} PT novo(s) ou alterado(s)')
    if do_jogo is not erros and do_jogo:
        print(f'Atualização do jogo: {len(do_jogo)} mudança(s) do extrator (confira, não bloqueiam):')
        for e in do_jogo[:300]:
            print('  ' + e)
    if sinalizados:
        print(f'QA nos PT alterados (avisos, não bloqueiam): {dict(avisos)}')
        for s in sinalizados[:200]:
            print('  ' + s)
        if len(sinalizados) > 200:
            print(f'  ... e mais {len(sinalizados) - 200}')
    resumo = os.environ.get('GITHUB_STEP_SUMMARY')
    if resumo:
        with open(resumo, 'a', encoding='utf-8') as f:
            f.write(f'### {JOGO.NOME}\n\n{len(textos)} arquivo(s) de textos/, {total_novos} PT novo(s) ou alterado(s).\n\n')
            if erros:
                f.write('**Erros (bloqueiam o merge):**\n\n' + ''.join(f'- {e}\n' for e in erros[:100]) + '\n')
            if do_jogo is not erros and do_jogo:
                f.write(f'**Atualização do jogo: {len(do_jogo)} mudança(s) do extrator (confira):**\n\n'
                        + ''.join(f'- {e}\n' for e in do_jogo[:100]) + '\n')
            if sinalizados:
                f.write(f'**QA (avisos):** {dict(avisos)}\n\n```\n' + '\n'.join(sinalizados[:100]) + '\n```\n')
    if erros:
        print(f'\n{len(erros)} erro(s):')
        for e in erros[:300]:
            print('  ' + e)
        sys.exit(1)
    print('ok')


if __name__ == '__main__':
    main()
