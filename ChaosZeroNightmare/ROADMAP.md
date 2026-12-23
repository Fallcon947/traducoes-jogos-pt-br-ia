# Roadmap — tradução PT-BR de Chaos Zero Nightmare

Este documento junta as etapas da tradução, em ordem de prioridade, e o progresso de cada uma. Formato, testes e
scripts estão em `AGENTS.md`; regras de estilo, glossário e o fluxo dos lotes, em `TRANSLATION_GUIDE.md`.

**Como usar.** Veja a % por área em [Progresso](#progresso) e escolha uma etapa com ⬜ ou 🔄. Para traduzir, pegue no
[Mapa por arquivo](#mapa-por-arquivo) os arquivos da área da etapa: o caminho de cada um é o prefixo de
`python extrator/lotes.py novo <qtd> <prefixo>`. Para pedir a um agente, use os modelos do `CONTRIBUTING.md`, seção 5,
com a etapa e os arquivos daqui.

**Partes geradas.** `python extrator/lotes.py estado` regrava o bloco "Progresso", a linha "Progresso" de cada etapa
e o "Mapa por arquivo"; não as edite à mão. O resto é escrito à mão. A linha de cada etapa diz, num comentário
HTML, quais caminhos de `textos/` ela cobre.

Etiquetas: ✅ feito · 🔄 em andamento · ⬜ não iniciado. O consumo estimado de tokens de cada etapa segue a tabela
"Consumo de tokens".

<!-- estado:inicio (gerado por lotes.py estado; não edite à mão) -->
## Progresso

Atualizado em 2026-12-23 por `python extrator/lotes.py estado`. O que falta, arquivo por arquivo, no [mapa](#mapa-por-arquivo) no fim deste documento.

**68,6% traduzido**: 125.160 de 182.472 textos (57.312 pendentes). Arquivos: 131 de 272 completos; faltam 141 (114 🔄 parciais e 27 ⬜ não iniciados).

| Área | % | Textos traduzidos | Pendentes | Arquivos ✅ / 🔄 / ⬜ | Arquivos faltando |
|---|---:|---:|---:|---:|---:|
| cenas | 92,7% | 15.563 / 16.792 | 1.229 | 26 / 8 / 2 | 10 |
| historia | 97,1% | 77.573 / 79.865 | 2.292 | 13 / 14 / 2 | 16 |
| interface | 96,3% | 12.553 / 13.040 | 487 | 53 / 42 / 1 | 43 |
| tabelas | 26,8% | 19.471 / 72.775 | 53.304 | 39 / 50 / 22 | 72 |
<!-- estado:fim -->

## Consumo de tokens

| Etiqueta | O que significa | Referência |
|---|---|---|
| **[mínimo]** | Só scripts ou decisões do usuário; a IA quase não lê texto | menos de ~20 mil tokens |
| **[pouco]** | Scripts + conferência de poucos textos | até ~60 itens a ler ou traduzir |
| **[médio]** | Um bloco de leitura ou tradução de tamanho normal | ~60 a 200 itens com contexto, ou algumas centenas de textos curtos |
| **[alto]** | Vários arquivos ou milhares de textos curtos | ~200 a 500 itens com contexto, ou alguns milhares de textos |
| **[muito alto]** | Grupos inteiros ou dezenas de milhares de textos; dividir em vários agentes e sessões | mais de ~500 itens com contexto, ou mais de ~5 mil textos |

Volume total (build 198, sem o legado): **175.742 textos, ~1,8 milhão de palavras em inglês**; 131.404 textos
têm EN único (a memória dos lotes repete o PT dos repetidos).

---

# Tarefas contínuas

Se repetem a cada atualização do jogo, a cada lote ou a cada versão, e nunca "acabam".

## 1. Acompanhar o jogo (sempre que houver atualização) — [pouco]

O jogo atualiza pelo launcher da STOVE e troca o `manifest.ssra`. Quando o launcher de tradução acusar
"Original incompatível ou já modificado" ou o montador recusar o EN:

1. Restaurar a tradução pelo launcher, se estiver aplicada (o extrator também lê os originais do backup). **[mínimo]**
2. `python extrator/extrair_textos.py "<jogo>"` (simulação) e depois `--gravar`. EN igual mantém o PT; EN
   mudado volta a pendente e o PT antigo vai para `traducao/mudancas.json`; chaves removidas vão para
   `traducao/removidos.json`. **[mínimo]**
3. Rever `mudancas.json` (aproveitar o PT antigo quando a mudança for pequena) e traduzir o que ficou
   pendente com os lotes. Costuma ser **[pouco]**; um evento ou capítulo novo chega a **[médio]** ou **[alto]**.
4. Conferir se o formato mudou: o montador relê tudo e para se o `text.db`, os `story.db` ou o volume não
   baterem. Se parar, investigar antes de forçar (ver `AGENTS.md`). **[pouco]**
5. Publicar (etapa 4).

Última vez: ✅ build 210 (dezembro de 2026, v0.5). Nenhum texto mudou; o pacote foi só remontado sobre os arquivos novos.
Antes: build 198, com um texto novo (`err:stove_iap_initialize_failed`); a STOVE trocou os arquivos traduzidos pelos
originais novos, e o launcher v1.2 passou a refazer o backup sozinho ao aplicar.

## 2. QA contínuo — [mínimo] por lote

- `qa.py --lote L####` antes de `lotes.py importar`, revisando o que for sinalizado.
- `qa.py` em todo `textos/` antes de cada pacote: corrigir pelo menos **marcas** (o montador recusa) e ficar de
  olho no **espaço do `text.db`** (acima de 100% da folga do legado, é preciso encurtar textos).
- Registrar na seção 4 do guia a voz de cada personagem na primeira cena importante dele.
- O QA dos PT novos ou alterados também roda na verificação automática de cada pull request (`../common/verificar_pr.py`).

## 3. Testar no jogo (usuário) — [mínimo]

A cada pacote novo, aplicar pelo launcher e conferir:

- abertura do jogo e lobby, sem chaves no lugar de textos nem novo download;
- as telas do que foi traduzido (menus, cartas, uma cena da história);
- textos longos que podem não caber (botões, títulos de carta, nomes de status);
- acentos e símbolos (já confirmados nos testes C e D, mas vale olhar fontes de outras telas).

- ✅ Testes C e D (lobby e história em PT, acentos, gravação por trechos).
- 🔄 Interface conferida em parte: textos cortados, texto sob botão, "Concluído", "Pegar tudo" e "Éter" corrigidos
  na v0.5.1 e na v0.6 (seção 8 do guia).
- ⬜ Histórias da v0.7 (aconselhamento e eventos) no jogo, ainda não relatadas.
- ⬜ v0.8: títulos dos episódios, mapa da história e condições de desbloqueio em PT (e "Ponto de Retorno" na Torre).
- ⬜ v0.9: tabelas menores no jogo (efeitos de status, loja, gacha, correio, configurações): textos longos que não cabem.

Depois, restaurar se for só teste. Não testar sem o usuário: o jogo tem proteção própria (`ssr-stove-shield`).

## 4. Publicar cada versão — [mínimo]

- `python extrator/montar.py "<jogo>"` e `python ../launcher/release.py preparar czn --versao <nova>` (o launcher aceita o
  pacote pelo catálogo assinado, sem recompilar).
- `--jogo czn --verify` no jogo real (só leitura) e teste no jogo pelo usuário (etapa 3).
- Manter o `ChaosZeroNightmare/README.md` em dia (o release leva `manifest.json`, `payload/`,
  `traducao.json`, o README como LEIA-ME.md e, se houver, `icone.png`). Opcional: ícone em `icone.png` (senão, vem do exe do jogo).
- `python ../launcher/release.py pacote czn` e `publicar czn`; commitar `catalogo.json` e `catalogo.sig`.
- `Atualizacoes.VersaoAtual` só muda em release oficial.

Última vez: ✅ v0.9 (dezembro de 2026, build 210, primeiras tabelas: as iniciadas e as menores que 200 textos). Com o launcher v1.5, a versão nova se
aplica por cima da anterior, sem restaurar antes.

---

# Tarefas completáveis

Têm fim; as concluídas vêm primeiro.

## Já concluídas

- ✅ Formato decifrado: `manifest.ssra`, volumes `.ssrc`, cifra XOR dos `.db`, XXH64 e etag (`ssra.py`).
- ✅ Testes no jogo: A (sem efeito visível), B (tamanho alterado → chaves na tela), C (lobby em PT) e D (história
  em PT, legado não usado).
- ✅ Extrator com ida e volta exata (`extrair_textos.py`), textos em `textos/` e quem fala em cada fala da
  história e das cenas.
- ✅ Montador do pacote (`montar.py` + `pacote.py`), com gravação só dos trechos alterados dos volumes no
  launcher (`ranges`).
- ✅ Entrada "Chaos Zero Nightmare" no launcher (aparece quando existir o pacote).
- ✅ Preparação da tradução: guia, glossário (135 termos aprovados), lotes, QA; glossário comum em `common/`.
- ✅ Decisões de estilo: Comandante neutro, Dados Salvos, Incursão, Aconselhamento, Epifania, palavras-chave de
  carta, tom misto (seção 12 do guia).
- ✅ Etapas 5 e 6: toda a interface traduzida (12.677 textos).
- ✅ Primeiro pacote real publicado (v0.1, build 196) e adaptado ao build 198 (v0.2).
- ✅ História principal no pacote (v0.3, build 198) e histórias secundárias (v0.4).
- ✅ Launcher que reaplica e restaura mesmo depois de a STOVE trocar os arquivos (v1.2).
- ✅ QA de integridade comum (`../common/integridade.py`) e progresso por arquivo neste roadmap (`lotes.py estado`).
- ✅ Data da última atualização da tradução no launcher (v1.3).
- ✅ Motor comum dos lotes e do QA (`../common/lotes.py`, `../common/qa.py`), verificação automática dos pull requests e testes (`../tests/`).
- ✅ Cenas, visitas e seis Trauma Codes (v0.5, build 210); amizade, mensagens, eventos ao vivo e a versão antiga
  da parte 1 (v0.6); aconselhamento, os demais Trauma Codes e as histórias dos eventos (v0.7). Toda a história
  traduzida, a maior parte por colaboradores, com revisão do gênero do Comandante em cada PR.
- ✅ Launcher que aplica uma versão nova por cima da anterior (v1.5).

## 5. Interface principal (`interface/ui_*`) — ✅ concluída

<!-- etapa: interface/ui_ -->**Progresso:** 93,7% (3.721 de 3.970 textos); 249 pendentes em 20 de 48 arquivo(s).<!-- /etapa -->

3.770 textos curtos, ~22 mil palavras. Menus, botões, títulos de tela. É o que aparece o tempo todo e serve de
base para a memória (os mesmos rótulos se repetem em tabelas e cenas).

- Atenção ao tamanho: o QA sinaliza PT com mais de 1,6x os bytes do EN.
- ⬜ Teste no jogo (etapa 3), para ver se os textos cabem.

## 6. Demais textos de interface (`interface/` fora de `ui_*`) — ✅ concluída

<!-- etapa: interface/ !interface/ui_ -->**Progresso:** 97,4% (8.832 de 9.070 textos); 238 pendentes em 23 de 48 arquivo(s).<!-- /etapa -->

8.906 textos, ~104 mil palavras: popups, toasts, erros, tutoriais rápidos, títulos, SNS, Unigram (mensagens),
aconselhamento, cidade.

## 7. História principal (`historia/story_main_*`) — ✅ concluída

<!-- etapa: historia/story_main -->**Progresso:** 94,8% (24.552 de 25.893 textos); 1.341 pendentes em 5 de 8 arquivo(s).<!-- /etapa -->

24.570 falas, ~224 mil palavras. Traduzir parte por parte, na ordem, com o contexto contínuo (quem fala, fala
anterior). Um agente ou sessão por bloco de ~1.000 falas.

| Parte | Falas | Estado |
|---|---:|---|
| `story_main_part1` | 2.644 | ✅ (v0.6) |
| `story_main_part1new` | 3.416 | ✅ |
| `story_main_part2` | 2.102 | ✅ |
| `story_main_part3` | 3.179 | ✅ |
| `story_main_part4` | 3.774 | ✅ |
| `story_main_part5` | 4.098 | ✅ |
| `story_main_part6` | 5.357 | ✅ |

- As duas versões da parte 1 foram traduzidas (`part1new` é o prólogo refeito; só 191 falas em comum), então não
  é mais preciso descobrir qual delas o jogo usa.
- Resumos por parte em `contexto/resumos/<parte>.md` (enredo, personagens com gênero e voz, notas de
  tradução), como no PGR; leia os anteriores antes de cada bloco.

## 8. Cartas, combatentes e combate (`tabelas/card`, `combatant`, `keyword`, `ego`, `relic`, `savedata`, `stat`, `class`) — ⬜ [muito alto]

<!-- etapa: tabelas/card.json tabelas/combatant.json tabelas/keyword.json tabelas/ego.json tabelas/relic.json tabelas/savedata.json tabelas/stat.json tabelas/class.json -->**Progresso:** 9,6% (1.079 de 11.243 textos); 10.164 pendentes em 6 de 8 arquivo(s).<!-- /etapa -->

~12 mil textos, ~95 mil palavras. Descrições com muitas marcações (`$Shield$`, `<color_orange>`, `{0}`):
o QA de marcas é essencial. Seguir o glossário à risca (palavras-chave de carta). Vem cedo porque aparece em
toda partida.

## 9. Cenas e encontros (`cenas/`, `tabelas/encounter`) — 🔄 cenas prontas, faltam os encontros [muito alto]

<!-- etapa: cenas/ tabelas/encounter.json -->**Progresso:** 57,9% (15.563 de 26.862 textos); 11.299 pendentes em 11 de 37 arquivo(s).<!-- /etapa -->

15.609 falas de cenas (~159 mil palavras) e 9.831 textos de encontros (~39 mil palavras). As cenas têm quem
fala; os encontros são escolhas e resultados de eventos durante a Incursão.

## 10. Histórias secundárias (`historia/` fora de `story_main`) — ✅ concluída

<!-- etapa: historia/ !historia/story_main -->**Progresso:** 98,2% (53.021 de 53.972 textos); 951 pendentes em 11 de 21 arquivo(s).<!-- /etapa -->

| Arquivo | Falas | Estado |
|---|---:|---|
| `story_sub_part*` (7) | 7.946 | ✅ (v0.4) |
| `story_trauma_code_*` (6) | 8.018 | ✅ Trauma Codes (v0.5 e v0.7) |
| `story_counseling*` (2) | 13.816 | ✅ Aconselhamento (v0.7) |
| `story_friendship` | 5.369 | ✅ afinidade (v0.6) |
| `story_char_messenger_chat` | 4.716 | ✅ Unigram, mensagens (v0.6) |
| `story_visit` | 3.747 | ✅ visitas (v0.5) |
| `story_etc` | 9.005 | ✅ eventos e diversos (v0.7) |
| `story_live_event` | 436 | ✅ eventos ao vivo (v0.6) |

## 11. Demais tabelas (`tabelas/` restantes) — ⬜ [muito alto]

<!-- etapa: tabelas/ !tabelas/card.json !tabelas/combatant.json !tabelas/keyword.json !tabelas/ego.json !tabelas/relic.json !tabelas/savedata.json !tabelas/stat.json !tabelas/class.json !tabelas/encounter.json !tabelas/story.json -->**Progresso:** 30,7% (14.646 de 47.642 textos); 32.996 pendentes em 64 de 101 arquivo(s).<!-- /etapa -->

~45 mil textos, ~400 mil palavras: itens, conquistas, missões, cidade, tutoriais, tooltips, codex, arquivo,
eventos, monstros, parceiros e as 86 tabelas menores de `_outros`/eventos. Priorizar o que aparece em menus
(item, tooltip, tutorial, quest, achievement) antes de lore (archive, codex, event).

## 12. Pendências técnicas — 🔄 [pouco] cada

- ⬜ Confirmar em mais telas que o legado (`enact@`) nunca aparece, antes de depender dos ~917 KB (o teste D não
  mostrou "[L]" no que foi visto).
- ⬜ Nomes de quem fala que ficaram em coreano entre aspas: resolver os que importarem (só afeta o contexto,
  não o jogo).
- ⬜ TAP TO START já identificado como imagem (`czn_touch_to_start`). Textos fora do `text.db` e dos `story.db` (ver `AGENTS.md`): legendas `subtitle/en/*.srt`, `voice_text/en/`,
  `local/collapse_text/en/` e imagens com texto (`banner/lobby/en/`, `event/en/`, `disaster/en/`,
  `effect/en/`, TAP TO START). Avaliar formato e montar como os demais. **[médio]** para investigar.
- ⬜ Se o espaço do `text.db` apertar: medir com o QA e escolher entre encurtar textos e usar outro idioma como
  hospedeiro (ver a seção "Tamanho" do `AGENTS.md`).

## 13. Revisão por contexto da história principal — 🔄 parte 1 revisada, faltam as partes 2 a 6 [muito alto], um capítulo por sessão

Reler cada capítulo com a main, as subs que saem dela e os textos de apoio do mapa juntos, gravando um resumo por
capítulo e corrigindo gênero, falas trocadas, vozes e glossário. Passo a passo na seção 11 do guia; ferramenta
`extrator/revisar.py`. Prioridades: o gênero do Comandante (seção 8 do guia, item 7), falas trocadas ou incompletas
(vistas na revisão do PR 31) e a voz de cada personagem.

**13.1 Textos de apoio** (`tabelas/story.json`): nomes das partes e dos capítulos, título e sinopse de cada etapa do
mapa, condições das etapas e registros de aconselhamento. Traduzir antes de revisar o capítulo correspondente.
**[alto]** (1.601 textos diferentes, ~42 mil palavras).

<!-- etapa: tabelas/story.json -->**Progresso:** 98,1% (3.746 de 3.820 textos); 74 pendentes em 1 de 1 arquivo(s).<!-- /etapa -->

**13.2 Revisão, capítulo por capítulo**, na ordem (`python extrator/revisar.py capitulos` mostra o que já foi feito):

| Parte | Capítulos | Falas (main + subs) | Estado |
|---|---|---:|---|
| `part1new` | 01 a 05 | 5.017 | ✅ revisada (v0.8) |
| `part2` | 06 a 08 | 2.561 | ⬜ |
| `part3` | 01 a 03 | 3.627 | ⬜ |
| `part4` | 01 a 03 | 4.545 | ⬜ |
| `part5` | 01 a 03 | 5.167 | ⬜ |
| `part6` | 00 a 03 | 6.993 | ⬜ |

Atualize a coluna "Estado" a cada capítulo revisado (🔄 com os capítulos feitos, ✅ quando a parte terminar).

A `story_main_part1` (versão antiga da parte 1) fica de fora: o jogo usa a `part1new`. Depois da história
principal, as demais histórias (Trauma Codes, aconselhamento, eventos, amizade) podem seguir o mesmo modelo, por
arquivo.

---

<!-- mapa:inicio (gerado por lotes.py estado; não edite à mão) -->
# Mapa por arquivo

Gerado por `python extrator/lotes.py estado` em 2026-12-23; não edite à mão. Cada área com pendências lista os arquivos que faltam, os maiores primeiro: ✅ completo · 🔄 parcial (com a % traduzida) · ⬜ não iniciado. "Pendentes" conta textos sem PT. As áreas completas só aparecem na tabela de [Progresso](#progresso).

O legado (`textos/legado/`) fica de fora: o jogo não usa esses textos. Para traduzir um arquivo: `python extrator/lotes.py novo <qtd> <arquivo>`.

## cenas

92,7% traduzido · 1.229 pendentes · 10 arquivo(s) faltando (8 🔄, 2 ⬜) e 26 ✅ completo(s).

| | Arquivo | % | Pendentes | Total |
|---|---|---:|---:|---:|
| ⬜ | `cenas/405s01.json` | 0,0% | 1.017 | 1.017 |
| ⬜ | `cenas/e05s01.json` | 0,0% | 141 | 141 |
| 🔄 | `cenas/905s02.json` | 97,2% | 27 | 974 |
| 🔄 | `cenas/_outros.json` | 69,5% | 25 | 82 |
| 🔄 | `cenas/403s01.json` | 99,6% | 7 | 1.783 |
| 🔄 | `cenas/400s01.json` | 99,5% | 5 | 983 |
| 🔄 | `cenas/904s01.json` | 99,8% | 3 | 1.285 |
| 🔄 | `cenas/401s01.json` | 99,9% | 2 | 1.601 |
| 🔄 | `cenas/900s02.json` | 99,9% | 1 | 1.009 |
| 🔄 | `cenas/e03s01.json` | 99,7% | 1 | 387 |

## historia

97,1% traduzido · 2.292 pendentes · 16 arquivo(s) faltando (14 🔄, 2 ⬜) e 13 ✅ completo(s).

| | Arquivo | % | Pendentes | Total |
|---|---|---:|---:|---:|
| ⬜ | `historia/story_main_part7.json` | 0,0% | 1.323 | 1.323 |
| ⬜ | `historia/story_sub_part7.json` | 0,0% | 153 | 153 |
| 🔄 | `historia/story_counseling.json` | 98,3% | 235 | 14.039 |
| 🔄 | `historia/story_friendship.json` | 96,4% | 203 | 5.568 |
| 🔄 | `historia/story_etc.json` | 98,1% | 176 | 9.179 |
| 🔄 | `historia/story_visit.json` | 97,9% | 82 | 3.828 |
| 🔄 | `historia/story_char_messenger_chat.json` | 98,3% | 81 | 4.793 |
| 🔄 | `historia/story_main_part2.json` | 99,4% | 12 | 2.102 |
| 🔄 | `historia/story_live_event.json` | 98,0% | 9 | 445 |
| 🔄 | `historia/story_trauma_code_1004.json` | 99,5% | 6 | 1.172 |
| 🔄 | `historia/story_main_part3.json` | 99,9% | 4 | 3.179 |
| 🔄 | `historia/story_trauma_code_1052.json` | 99,7% | 4 | 1.309 |
| 🔄 | `historia/story_main_part1new.json` | 99,9% | 1 | 3.416 |
| 🔄 | `historia/story_main_part4.json` | 99,9% | 1 | 3.774 |
| 🔄 | `historia/story_sub_part3.json` | 99,8% | 1 | 448 |
| 🔄 | `historia/story_trauma_code_1062.json` | 99,9% | 1 | 800 |

## interface

96,3% traduzido · 487 pendentes · 43 arquivo(s) faltando (42 🔄, 1 ⬜) e 53 ✅ completo(s).

| | Arquivo | % | Pendentes | Total |
|---|---|---:|---:|---:|
| ⬜ | `interface/ui_s6.json` | 0,0% | 142 | 142 |
| 🔄 | `interface/_outros.json` | 97,6% | 70 | 2.932 |
| 🔄 | `interface/cc.json` | 92,2% | 39 | 501 |
| 🔄 | `interface/gacha.json` | 83,6% | 33 | 201 |
| 🔄 | `interface/ui_gacha.json` | 83,7% | 32 | 196 |
| 🔄 | `interface/ui_disaster.json` | 86,6% | 29 | 217 |
| 🔄 | `interface/disaster.json` | 68,1% | 22 | 69 |
| 🔄 | `interface/stat.json` | 85,7% | 14 | 98 |
| 🔄 | `interface/ui_card.json` | 86,1% | 14 | 101 |
| 🔄 | `interface/main.json` | 95,3% | 11 | 234 |
| 🔄 | `interface/general.json` | 72,7% | 9 | 33 |
| 🔄 | `interface/entity.json` | 97,6% | 7 | 286 |
| 🔄 | `interface/ui_stat.json` | 81,6% | 7 | 38 |
| 🔄 | `interface/cv.json` | 98,1% | 5 | 262 |
| 🔄 | `interface/popup.json` | 93,7% | 4 | 63 |
| 🔄 | `interface/ui_event.json` | 98,4% | 4 | 253 |
| 🔄 | `interface/card.json` | 96,9% | 3 | 98 |
| 🔄 | `interface/counseling.json` | 98,6% | 3 | 210 |
| 🔄 | `interface/friendship.json` | 97,6% | 3 | 127 |
| 🔄 | `interface/sub.json` | 97,8% | 3 | 135 |
| 🔄 | `interface/ui_assault.json` | 98,1% | 3 | 159 |
| 🔄 | `interface/ui_toast.json` | 94,5% | 3 | 55 |
| 🔄 | `interface/interrupt.json` | 97,3% | 2 | 74 |
| 🔄 | `interface/title.json` | 97,3% | 2 | 75 |
| 🔄 | `interface/toast.json` | 95,3% | 2 | 43 |
| 🔄 | `interface/ui_build.json` | 97,6% | 2 | 82 |
| 🔄 | `interface/ui_common.json` | 99,2% | 2 | 255 |
| 🔄 | `interface/ui_popup.json` | 98,8% | 2 | 172 |
| 🔄 | `interface/archive.json` | 99,1% | 1 | 107 |
| 🔄 | `interface/event.json` | 98,2% | 1 | 56 |
| 🔄 | `interface/faction.json` | 97,0% | 1 | 33 |
| 🔄 | `interface/policy.json` | 99,6% | 1 | 277 |
| 🔄 | `interface/shop.json` | 98,3% | 1 | 58 |
| 🔄 | `interface/talent.json` | 96,7% | 1 | 30 |
| 🔄 | `interface/ui_boss.json` | 97,0% | 1 | 33 |
| 🔄 | `interface/ui_chaos.json` | 97,7% | 1 | 43 |
| 🔄 | `interface/ui_remnants.json` | 97,5% | 1 | 40 |
| 🔄 | `interface/ui_season.json` | 97,1% | 1 | 34 |
| 🔄 | `interface/ui_shop.json` | 97,7% | 1 | 44 |
| 🔄 | `interface/ui_supporter.json` | 98,3% | 1 | 58 |
| 🔄 | `interface/ui_tower.json` | 97,1% | 1 | 35 |
| 🔄 | `interface/ui_txt.json` | 96,7% | 1 | 30 |
| 🔄 | `interface/ui_zero.json` | 99,4% | 1 | 157 |

## tabelas

26,8% traduzido · 53.304 pendentes · 72 arquivo(s) faltando (50 🔄, 22 ⬜) e 39 ✅ completo(s).

| | Arquivo | % | Pendentes | Total |
|---|---|---:|---:|---:|
| ⬜ | `tabelas/encounter.json` | 0,0% | 10.070 | 10.070 |
| ⬜ | `tabelas/card.json` | 0,0% | 5.573 | 5.573 |
| ⬜ | `tabelas/tooltip.json` | 0,0% | 4.453 | 4.453 |
| ⬜ | `tabelas/town.json` | 0,0% | 3.715 | 3.715 |
| ⬜ | `tabelas/char.json` | 0,0% | 3.338 | 3.338 |
| ⬜ | `tabelas/combatant.json` | 0,0% | 3.320 | 3.320 |
| ⬜ | `tabelas/item.json` | 0,0% | 2.730 | 2.730 |
| ⬜ | `tabelas/zero.json` | 0,0% | 2.610 | 2.610 |
| ⬜ | `tabelas/disaster.json` | 0,0% | 2.290 | 2.290 |
| ⬜ | `tabelas/event.json` | 0,0% | 1.803 | 1.803 |
| ⬜ | `tabelas/supporter.json` | 0,0% | 1.424 | 1.424 |
| ⬜ | `tabelas/quest.json` | 0,0% | 1.346 | 1.346 |
| ⬜ | `tabelas/fate.json` | 0,0% | 1.340 | 1.340 |
| ⬜ | `tabelas/achievement.json` | 0,0% | 1.214 | 1.214 |
| ⬜ | `tabelas/tutorial.json` | 0,0% | 1.047 | 1.047 |
| ⬜ | `tabelas/actor.json` | 0,0% | 971 | 971 |
| ⬜ | `tabelas/i.json` | 0,0% | 953 | 953 |
| ⬜ | `tabelas/monster.json` | 0,0% | 891 | 891 |
| ⬜ | `tabelas/speech.json` | 0,0% | 882 | 882 |
| ⬜ | `tabelas/partner.json` | 0,0% | 605 | 605 |
| ⬜ | `tabelas/workshop.json` | 0,0% | 220 | 220 |
| ⬜ | `tabelas/cooking.json` | 0,0% | 54 | 54 |
| 🔄 | `tabelas/relic.json` | 0,4% | 1.243 | 1.248 |
| 🔄 | `tabelas/chaos.json` | 35,6% | 428 | 665 |
| 🔄 | `tabelas/gacha.json` | 55,0% | 77 | 171 |
| 🔄 | `tabelas/story.json` | 98,1% | 74 | 3.820 |
| 🔄 | `tabelas/condition.json` | 96,4% | 51 | 1.413 |
| 🔄 | `tabelas/assault.json` | 83,8% | 50 | 308 |
| 🔄 | `tabelas/_outros.json` | 98,1% | 39 | 2.064 |
| 🔄 | `tabelas/narrative.json` | 73,3% | 39 | 146 |
| 🔄 | `tabelas/special.json` | 9,5% | 38 | 42 |
| 🔄 | `tabelas/evts0403b-1-1-1.json` | 49,3% | 37 | 73 |
| 🔄 | `tabelas/merge.json` | 76,2% | 35 | 147 |
| 🔄 | `tabelas/season.json` | 91,3% | 35 | 401 |
| 🔄 | `tabelas/tt.json` | 91,8% | 29 | 354 |
| 🔄 | `tabelas/ui.json` | 88,8% | 27 | 241 |
| 🔄 | `tabelas/keyword.json` | 91,1% | 22 | 248 |
| 🔄 | `tabelas/banner.json` | 33,3% | 20 | 30 |
| 🔄 | `tabelas/unlock.json` | 98,5% | 20 | 1.312 |
| 🔄 | `tabelas/penalty.json` | 82,1% | 17 | 95 |
| 🔄 | `tabelas/mission.json` | 86,0% | 15 | 107 |
| 🔄 | `tabelas/evts0403b.json` | 77,0% | 14 | 61 |
| 🔄 | `tabelas/evts0401.json` | 78,0% | 13 | 59 |
| 🔄 | `tabelas/hcs.json` | 63,6% | 12 | 33 |
| 🔄 | `tabelas/evts0404a.json` | 66,7% | 11 | 33 |
| 🔄 | `tabelas/mail.json` | 87,2% | 11 | 86 |
| 🔄 | `tabelas/assult.json` | 96,1% | 9 | 233 |
| 🔄 | `tabelas/chapter.json` | 96,7% | 9 | 274 |
| 🔄 | `tabelas/codex.json` | 97,6% | 8 | 328 |
| 🔄 | `tabelas/top.json` | 95,7% | 8 | 186 |
| 🔄 | `tabelas/shop.json` | 95,5% | 7 | 154 |
| 🔄 | `tabelas/evts0402a.json` | 88,7% | 6 | 53 |
| 🔄 | `tabelas/piece.json` | 98,0% | 5 | 248 |
| 🔄 | `tabelas/rank.json` | 96,0% | 5 | 125 |
| 🔄 | `tabelas/savedata.json` | 97,6% | 5 | 211 |
| 🔄 | `tabelas/archive.json` | 98,3% | 4 | 233 |
| 🔄 | `tabelas/live.json` | 97,7% | 4 | 175 |
| 🔄 | `tabelas/shortcut.json` | 98,7% | 4 | 302 |
| 🔄 | `tabelas/evts0403a.json` | 91,9% | 3 | 37 |
| 🔄 | `tabelas/potential.json` | 98,3% | 3 | 172 |
| 🔄 | `tabelas/desc.json` | 99,3% | 2 | 273 |
| 🔄 | `tabelas/name.json` | 99,2% | 2 | 259 |
| 🔄 | `tabelas/r.json` | 99,4% | 2 | 356 |
| 🔄 | `tabelas/settings.json` | 98,7% | 2 | 155 |
| 🔄 | `tabelas/stage.json` | 95,7% | 2 | 46 |
| 🔄 | `tabelas/stagecs.json` | 97,2% | 2 | 72 |
| 🔄 | `tabelas/battle.json` | 99,8% | 1 | 551 |
| 🔄 | `tabelas/ego.json` | 99,8% | 1 | 488 |
| 🔄 | `tabelas/evt.json` | 98,9% | 1 | 90 |
| 🔄 | `tabelas/help.json` | 98,9% | 1 | 91 |
| 🔄 | `tabelas/messenger.json` | 98,7% | 1 | 78 |
| 🔄 | `tabelas/sub.json` | 97,4% | 1 | 39 |
<!-- mapa:fim -->
