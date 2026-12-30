# common/

Código compartilhado entre os jogos. É um pacote Python (`common/__init__.py`): os scripts põem a raiz do
repositório no `sys.path` e importam `from common import lotes`, sem carregar arquivos pelo caminho.

## O que já está aqui

| Peça | Usada por |
|---|---|
| `lotes.py`: o motor dos lotes (`resumo`, `estado`, `glossario`, `novo`, `revisar`, `importar`, `ver`, `formatar`), as travas de branch (`conferir_branch`: recusa `importar` na `main`, avisa de branch atrás da `origin/main`), a troca de um termo em muitos textos (`revisar --regras`) e a classe `Jogo`, o adaptador que cada jogo preenche (como ler, gravar e listar os textos; ordem de prioridade; o que fica de fora) | `extrator/lotes.py` dos dois jogos (subclasses `PGR` e `CZN`) |
| `qa.py`: o motor do QA (`main`, `rodar`) e as checagens comuns (`glossario`, `variantes`, `concordancia`, `neutro`, `tamanho`, `repeticao`, `ingles`) | `extrator/qa.py` dos dois jogos, que só acrescentam as checagens próprias |
| `memoria.py`: memória de tradução (`exato`, `manter`, `modelo`), com a regra de "manter" e as variáveis passadas pelo jogo | lotes dos dois jogos (no PGR, com as regras de `PGR/extrator/memoria.py`) |
| `glossario.py`: formato do `glossario.json` (campos e categorias na docstring); `carregar`, `compilar`, `termos_em`, `variantes_em`, `formatar`, `validar`, `tabela` e `atualizar_guia` (gera a seção 2 do guia entre `<!-- glossario:... -->`) | `lotes.py glossario`/`estado` e `qa.py` dos dois jogos |
| `integridade.py`: `corrompido` (acento trocado por `?`, mojibake, controle), `verificar` (mais inglês misturado, `acento?`, `ordinal`, `europeu`, `hora`, `data`, `possessivo`, `espaco`, `milhar`, `repetida?`, marcas duplicadas e de enchimento), `sugerir_acentos` e `preencher_sugestoes` (`revisar --sugerir`), `ler_pt` e `recusar_corrompidos` (leitura e trava do `_pt.json` no `importar`), `avisar_soltos` (arquivos fora do git na pasta do jogo) | lotes, QA e `verificar_pr.py` |
| `estado.py`: `gerar` (regrava no `<Jogo>/ROADMAP.md` o bloco "Progresso", entre `<!-- estado:... -->`, a linha de progresso de cada etapa, entre `<!-- etapa: <prefixos> -->` e `<!-- /etapa -->`, e o "Mapa por arquivo", entre `<!-- mapa:... -->`; grava a % traduzida no `README.md` do jogo, entre `<!-- progresso:... -->`, e na linha do jogo no `README.md` da raiz) | `lotes.py estado` dos dois jogos |
| `verificar_pr.py`: compara os `textos/` do branch com a base (EN, quem fala, formato, acentos, lotes no commit, progresso do `ROADMAP.md`) e roda o QA do jogo só nos PT alterados. Com `ATUALIZACAO_DO_JOGO=1`, o que uma versão nova do jogo muda (EN, textos acrescentados e removidos) vira aviso | GitHub Actions (`.github/workflows/verificar-pr.yml`) e quem envia um PR |
| `ambiente.py`: `pasta(variavel, argumento)` e leitura do `.env` da raiz (configuração local, fora do git) | CZN (`extrator/config_jogo.py`), PGR (`extrator/bundle_pgr.py`) e `launcher/release.py` |
| `traducao.py`: `ler` e `registrar_jogo` (`traducao.json`: versão da tradução e última versão do jogo traduzida) | PGR (`extrator/aplicar.py`) e CZN (`extrator/montar.py`, via `config_jogo.traducao()`) |

Os testes ficam em `tests/` na raiz (`python -m unittest discover -s tests`); `tests/test_common.py` testa os
lotes com um jogo de mentira, sem precisar dos textos de nenhum jogo.

## O que pode migrar

| Peça | Hoje em | Quando migrar |
|---|---|---|
| Formato de `manifest.json` + `payload/` | `PGR/extrator/aplicar.py` e `ChaosZeroNightmare/extrator/pacote.py` | Quando um terceiro jogo precisar. |
| Regras de "manter original" e de variáveis da memória | `PGR/extrator/memoria.py` (o CZN usa só números, `RE_NUMERO` em `extrator/lotes.py`) | Se o CZN passar a usar outras variáveis nos modelos. |

O launcher (motor de aplicar, restaurar e fazer backup, catálogo e download dos pacotes) já é comum e fica em `launcher/`, com o `release.py`, que compila o launcher e monta os releases.

## Regras

- Scripts daqui não podem conter caminhos de um jogo específico: recebem a raiz do jogo (ou o adaptador
  `Jogo`) como argumento.
- Antes de mudar o motor, rode os testes e confira se os comandos documentados em `<Jogo>/AGENTS.md` continuam
  funcionando nos dois jogos.
