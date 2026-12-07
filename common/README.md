# common/

Código compartilhado entre os jogos. A migração é gradual: uma peça sai da pasta de um jogo e vem para cá
quando o segundo jogo precisa dela. Até lá, ela fica no jogo onde nasceu.

## O que já está aqui

| Peça | Usada por |
|---|---|
| `ambiente.py`: `pasta(variavel, argumento)` e leitura do `.env` da raiz (configuração local, fora do git) | CZN (`extrator/config_jogo.py`) |
| `traducao.py`: `ler` e `registrar_jogo` (`traducao.json`: versão da tradução e última versão do jogo traduzida) | PGR (`extrator/aplicar.py`) e CZN (`extrator/montar.py`, via `config_jogo.traducao()`) |
| `glossario.py`: formato do `glossario.json` (campos e categorias na docstring); `carregar`, `compilar`, `termos_em`, `variantes_em`, `formatar`, `validar`, `tabela` e `atualizar_guia` (gera a seção 2 do guia entre `<!-- glossario:... -->`) | `lotes.py glossario`/`estado` e `qa.py` dos dois jogos (no PGR, por `PGR/extrator/glossario.py`) |
| `integridade.py`: `corrompido` (acento trocado por `?`, mojibake, controle), `verificar` (mais inglês misturado, `acento?`, marcas duplicadas e de enchimento), `sugerir_acentos` e `preencher_sugestoes` (`revisar --sugerir`), `ler_pt` e `recusar_corrompidos` (leitura e trava do `_pt.json` no `importar`), `avisar_soltos` (arquivos fora do git na pasta do jogo) | `lotes.py` e `qa.py` dos dois jogos (pelo `sys.path`, acrescentado no fim para não encobrir os módulos do jogo) |
| `estado.py`: `gerar` (grava `<Jogo>/STATUS.md` com o mapa por arquivo, ✅ 🔄 ⬜ e %, e atualiza o bloco "Progresso" do `ROADMAP.md` entre os marcadores `<!-- estado:... -->`; grava a % traduzida no `README.md` do jogo, entre `<!-- progresso:... -->`, e na linha do jogo no `README.md` da raiz) | `lotes.py estado` dos dois jogos |

Como os módulos dos jogos têm o mesmo nome, carregue pelo caminho (`importlib.util.spec_from_file_location`),
como em `PGR/extrator/glossario.py` e `ChaosZeroNightmare/extrator/lotes.py`.

## O que deve migrar

| Peça | Hoje em | Quando migrar |
|---|---|---|
| QA de tags e placeholders (`【...】`, `<color>`, `{0}`) | `PGR/extrator/qa.py` e `ChaosZeroNightmare/extrator/qa.py` (marcações diferentes) | Quando as regras comuns (tamanho, repetição, inglês, gênero) valerem a pena unificar. |
| Lotes e memória de tradução (`lotes.py`) | um por jogo (formatos de `textos/` diferentes: aninhado no PGR, plano no CZN) | Quando os dois formatos convergirem. |
| Formato dos textos `[EN, PT]` (`textos.py`) | `PGR/extrator/` | Junto com os lotes. |
| Formato de `manifest.json` + `payload/` | `PGR/extrator/aplicar.py` | Quando o montador do CZN existir. |

O launcher (motor de aplicar, restaurar e fazer backup, catálogo e download dos pacotes) já é comum e fica em `launcher/`, com o `release.py`, que monta os releases.

## Regras

- Scripts daqui não podem conter caminhos de um jogo específico: recebem a raiz do jogo como argumento
  ou por variável.
- Antes de mover um script, confira se os comandos documentados em `<Jogo>/AGENTS.md` continuam funcionando.
