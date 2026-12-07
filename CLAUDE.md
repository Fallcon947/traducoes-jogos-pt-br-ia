# CLAUDE.md

Este projeto traduz vários jogos para PT-BR, todos instalados pelo mesmo launcher. As instruções gerais estão em `AGENTS.md`, importado abaixo. As de cada jogo ficam na pasta dele, sempre com os mesmos documentos (`AGENTS.md`, `TRANSLATION_GUIDE.md`, `ROADMAP.md`, `STATUS.md` e `README.md`; veja "Estrutura de cada jogo" no `AGENTS.md`):

- `PGR/`: Punishing: Gray Raven;
- `ChaosZeroNightmare/`: Chaos Zero Nightmare.

Leia o `AGENTS.md` e o `TRANSLATION_GUIDE.md` do jogo antes de trabalhar nele.

@AGENTS.md

## Notas específicas para o Claude Code

- Responda sempre em português do Brasil.
- Scripts de um jogo rodam a partir da pasta dele (`cd PGR; python extrator/...`).
- Python: um só para o projeto todo, o 3.14, no venv da raiz (`venv/`, fora do git), criado com `py -3.14 -m venv venv` e `venv\Scripts\python.exe -m pip install -r requirements.txt`. Rode os scripts com `..\venv\Scripts\python.exe` a partir da pasta do jogo, ou ative o venv e use `python`. Não use o Python do MSYS nem outras versões.
- Ao imprimir texto do jogo, defina `PYTHONIOENCODING=utf-8`.
- No Bash do Windows, evite `sed -i` ou heredocs com `\b`, `\1`, `\v`, `\a` etc. dentro de strings Python não cruas: as barras viram caracteres de controle. Prefira a ferramenta Edit.
- PGR: `aplicar.py` só remonta os bundles cujos textos mudaram (de segundos a poucos minutos); com `--tudo` ou na primeira vez, leva cerca de 30 min. `atualizar.py`, `extrair_textos.py` e as auditorias usam todos os núcleos e levam minutos: rode-os em segundo plano.
- Não crie scripts nem listas temporárias no repositório para traduzir, consultar ou corrigir textos: use `lotes.py` (`ver`, `novo`, `revisar`, `importar`) e `qa.py` (veja `AGENTS.md`, "use as ferramentas"). Grave os `_pt.json` com a ferramenta Write, nunca por comando no terminal.
- PGR, antes de traduzir: rode `python extrator/lotes.py novo <qtd> <pasta>` (dentro de `PGR/`) e leia o `TRANSLATION_GUIDE.md` (fluxo dos lotes na seção 10). Para o contexto de uma fala, abra a cena em `PGR/textos/historia/` (seção 9 do guia).
- Não rode os jogos, não leia a memória deles e não instale nem execute `pgr-assets` ou toolkits de terceiros.
