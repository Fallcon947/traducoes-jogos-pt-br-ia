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

Atualizado em 2026-12-15 por `python extrator/lotes.py estado`. O que falta, arquivo por arquivo, no [mapa](#mapa-por-arquivo) no fim deste documento.

**62,8% traduzido**: 110.323 de 175.742 textos (65.419 pendentes). Arquivos: 159 de 261 completos; faltam 102 (4 🔄 parciais e 98 ⬜ não iniciados).

| Área | % | Textos traduzidos | Pendentes | Arquivos ✅ / 🔄 / ⬜ | Arquivos faltando |
|---|---:|---:|---:|---:|---:|
| cenas | 100,0% | 15.609 / 15.609 | 0 | 34 / 0 / 0 | 0 |
| historia | 100,0% | 77.623 / 77.623 | 0 | 27 / 0 / 0 | 0 |
| interface | 100,0% | 12.677 / 12.677 | 0 | 94 / 0 / 0 | 0 |
| tabelas | 6,3% | 4.414 / 69.833 | 65.419 | 4 / 4 / 98 | 102 |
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

Depois, restaurar se for só teste. Não testar sem o usuário: o jogo tem proteção própria (`ssr-stove-shield`).

## 4. Publicar cada versão — [mínimo]

- `python extrator/montar.py "<jogo>"` e `python ../launcher/release.py preparar czn --versao <nova>` (o launcher aceita o
  pacote pelo catálogo assinado, sem recompilar).
- `--jogo czn --verify` no jogo real (só leitura) e teste no jogo pelo usuário (etapa 3).
- Manter o `ChaosZeroNightmare/README.md` em dia (o release leva `manifest.json`, `payload/`,
  `traducao.json`, o README como LEIA-ME.md e, se houver, `icone.png`). Opcional: ícone em `icone.png` (senão, vem do exe do jogo).
- `python ../launcher/release.py pacote czn` e `publicar czn`; commitar `catalogo.json` e `catalogo.sig`.
- `Atualizacoes.VersaoAtual` só muda em release oficial.

Última vez: ✅ v0.8 (dezembro de 2026, build 210, revisão por contexto da parte 1 e textos de apoio da história). Com o launcher v1.5, a versão nova se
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

<!-- etapa: interface/ui_ -->**Progresso:** ✅ 100% (3.770 textos em 47 arquivo(s)).<!-- /etapa -->

3.770 textos curtos, ~22 mil palavras. Menus, botões, títulos de tela. É o que aparece o tempo todo e serve de
base para a memória (os mesmos rótulos se repetem em tabelas e cenas).

- Atenção ao tamanho: o QA sinaliza PT com mais de 1,6x os bytes do EN.
- ⬜ Teste no jogo (etapa 3), para ver se os textos cabem.

## 6. Demais textos de interface (`interface/` fora de `ui_*`) — ✅ concluída

<!-- etapa: interface/ !interface/ui_ -->**Progresso:** ✅ 100% (8.907 textos em 47 arquivo(s)).<!-- /etapa -->

8.906 textos, ~104 mil palavras: popups, toasts, erros, tutoriais rápidos, títulos, SNS, Unigram (mensagens),
aconselhamento, cidade.

## 7. História principal (`historia/story_main_*`) — ✅ concluída

<!-- etapa: historia/story_main -->**Progresso:** ✅ 100% (24.570 textos em 7 arquivo(s)).<!-- /etapa -->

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

<!-- etapa: tabelas/card.json tabelas/combatant.json tabelas/keyword.json tabelas/ego.json tabelas/relic.json tabelas/savedata.json tabelas/stat.json tabelas/class.json -->**Progresso:** 0,0% (0 de 10.876 textos); 10.876 pendentes em 8 de 8 arquivo(s).<!-- /etapa -->

~12 mil textos, ~95 mil palavras. Descrições com muitas marcações (`$Shield$`, `<color_orange>`, `{0}`):
o QA de marcas é essencial. Seguir o glossário à risca (palavras-chave de carta). Vem cedo porque aparece em
toda partida.

## 9. Cenas e encontros (`cenas/`, `tabelas/encounter`) — 🔄 cenas prontas, faltam os encontros [muito alto]

<!-- etapa: cenas/ tabelas/encounter.json -->**Progresso:** 61,4% (15.609 de 25.440 textos); 9.831 pendentes em 1 de 35 arquivo(s).<!-- /etapa -->

15.609 falas de cenas (~159 mil palavras) e 9.831 textos de encontros (~39 mil palavras). As cenas têm quem
fala; os encontros são escolhas e resultados de eventos durante a Incursão.

## 10. Histórias secundárias (`historia/` fora de `story_main`) — ✅ concluída

<!-- etapa: historia/ !historia/story_main -->**Progresso:** ✅ 100% (53.053 textos em 20 arquivo(s)).<!-- /etapa -->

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

<!-- etapa: tabelas/ !tabelas/card.json !tabelas/combatant.json !tabelas/keyword.json !tabelas/ego.json !tabelas/relic.json !tabelas/savedata.json !tabelas/stat.json !tabelas/class.json !tabelas/encounter.json !tabelas/story.json -->**Progresso:** 1,5% (667 de 45.379 textos); 44.712 pendentes em 93 de 96 arquivo(s).<!-- /etapa -->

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

<!-- etapa: tabelas/story.json -->**Progresso:** ✅ 100% (3.747 textos em 1 arquivo(s)).<!-- /etapa -->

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

Gerado por `python extrator/lotes.py estado` em 2026-12-15; não edite à mão. Cada área com pendências lista os arquivos que faltam, os maiores primeiro: ✅ completo · 🔄 parcial (com a % traduzida) · ⬜ não iniciado. "Pendentes" conta textos sem PT. As áreas completas só aparecem na tabela de [Progresso](#progresso).

O legado (`textos/legado/`) fica de fora: o jogo não usa esses textos. Para traduzir um arquivo: `python extrator/lotes.py novo <qtd> <arquivo>`.

## tabelas

6,3% traduzido · 65.419 pendentes · 102 arquivo(s) faltando (4 🔄, 98 ⬜) e 4 ✅ completo(s).

| | Arquivo | % | Pendentes | Total |
|---|---|---:|---:|---:|
| ⬜ | `tabelas/encounter.json` | 0,0% | 9.831 | 9.831 |
| ⬜ | `tabelas/card.json` | 0,0% | 5.329 | 5.329 |
| ⬜ | `tabelas/tooltip.json` | 0,0% | 4.261 | 4.261 |
| ⬜ | `tabelas/town.json` | 0,0% | 3.708 | 3.708 |
| ⬜ | `tabelas/char.json` | 0,0% | 3.333 | 3.333 |
| ⬜ | `tabelas/combatant.json` | 0,0% | 3.291 | 3.291 |
| ⬜ | `tabelas/item.json` | 0,0% | 2.580 | 2.580 |
| ⬜ | `tabelas/zero.json` | 0,0% | 2.528 | 2.528 |
| ⬜ | `tabelas/disaster.json` | 0,0% | 1.850 | 1.850 |
| ⬜ | `tabelas/event.json` | 0,0% | 1.774 | 1.774 |
| ⬜ | `tabelas/supporter.json` | 0,0% | 1.400 | 1.400 |
| ⬜ | `tabelas/quest.json` | 0,0% | 1.345 | 1.345 |
| ⬜ | `tabelas/achievement.json` | 0,0% | 1.207 | 1.207 |
| ⬜ | `tabelas/relic.json` | 0,0% | 1.169 | 1.169 |
| ⬜ | `tabelas/fate.json` | 0,0% | 1.015 | 1.015 |
| ⬜ | `tabelas/tutorial.json` | 0,0% | 1.006 | 1.006 |
| ⬜ | `tabelas/monster.json` | 0,0% | 979 | 979 |
| ⬜ | `tabelas/actor.json` | 0,0% | 954 | 954 |
| ⬜ | `tabelas/speech.json` | 0,0% | 858 | 858 |
| ⬜ | `tabelas/i.json` | 0,0% | 810 | 810 |
| ⬜ | `tabelas/partner.json` | 0,0% | 594 | 594 |
| ⬜ | `tabelas/chaos.json` | 0,0% | 590 | 590 |
| ⬜ | `tabelas/battle.json` | 0,0% | 550 | 550 |
| ⬜ | `tabelas/ego.json` | 0,0% | 488 | 488 |
| ⬜ | `tabelas/season.json` | 0,0% | 377 | 377 |
| ⬜ | `tabelas/r.json` | 0,0% | 355 | 355 |
| ⬜ | `tabelas/tt.json` | 0,0% | 330 | 330 |
| ⬜ | `tabelas/codex.json` | 0,0% | 320 | 320 |
| ⬜ | `tabelas/hidden.json` | 0,0% | 304 | 304 |
| ⬜ | `tabelas/shortcut.json` | 0,0% | 299 | 299 |
| ⬜ | `tabelas/chapter.json` | 0,0% | 267 | 267 |
| ⬜ | `tabelas/assault.json` | 0,0% | 258 | 258 |
| ⬜ | `tabelas/name.json` | 0,0% | 258 | 258 |
| ⬜ | `tabelas/piece.json` | 0,0% | 244 | 244 |
| ⬜ | `tabelas/archive.json` | 0,0% | 234 | 234 |
| ⬜ | `tabelas/keyword.json` | 0,0% | 233 | 233 |
| ⬜ | `tabelas/assult.json` | 0,0% | 231 | 231 |
| ⬜ | `tabelas/medal.json` | 0,0% | 230 | 230 |
| ⬜ | `tabelas/obtain.json` | 0,0% | 216 | 216 |
| ⬜ | `tabelas/ui.json` | 0,0% | 214 | 214 |
| ⬜ | `tabelas/marble.json` | 0,0% | 211 | 211 |
| ⬜ | `tabelas/savedata.json` | 0,0% | 211 | 211 |
| ⬜ | `tabelas/twon.json` | 0,0% | 194 | 194 |
| ⬜ | `tabelas/cash.json` | 0,0% | 183 | 183 |
| ⬜ | `tabelas/top.json` | 0,0% | 180 | 180 |
| ⬜ | `tabelas/live.json` | 0,0% | 171 | 171 |
| ⬜ | `tabelas/potential.json` | 0,0% | 169 | 169 |
| ⬜ | `tabelas/gacha.json` | 0,0% | 167 | 167 |
| ⬜ | `tabelas/settings.json` | 0,0% | 153 | 153 |
| ⬜ | `tabelas/shop.json` | 0,0% | 148 | 148 |
| ⬜ | `tabelas/multiplay.json` | 0,0% | 123 | 123 |
| ⬜ | `tabelas/rank.json` | 0,0% | 122 | 122 |
| ⬜ | `tabelas/class.json` | 0,0% | 115 | 115 |
| ⬜ | `tabelas/merge.json` | 0,0% | 112 | 112 |
| ⬜ | `tabelas/narrative.json` | 0,0% | 108 | 108 |
| ⬜ | `tabelas/influence.json` | 0,0% | 102 | 102 |
| ⬜ | `tabelas/mission.json` | 0,0% | 93 | 93 |
| ⬜ | `tabelas/keyboard.json` | 0,0% | 92 | 92 |
| ⬜ | `tabelas/evt.json` | 0,0% | 90 | 90 |
| ⬜ | `tabelas/help.json` | 0,0% | 90 | 90 |
| ⬜ | `tabelas/new.json` | 0,0% | 89 | 89 |
| ⬜ | `tabelas/psychosis.json` | 0,0% | 87 | 87 |
| ⬜ | `tabelas/hyperspace.json` | 0,0% | 86 | 86 |
| ⬜ | `tabelas/idle.json` | 0,0% | 86 | 86 |
| ⬜ | `tabelas/none.json` | 0,0% | 82 | 82 |
| ⬜ | `tabelas/penalty.json` | 0,0% | 82 | 82 |
| ⬜ | `tabelas/uncheater.json` | 0,0% | 79 | 79 |
| ⬜ | `tabelas/messenger.json` | 0,0% | 77 | 77 |
| ⬜ | `tabelas/evts0301b.json` | 0,0% | 76 | 76 |
| ⬜ | `tabelas/mail.json` | 0,0% | 76 | 76 |
| ⬜ | `tabelas/stagecs.json` | 0,0% | 70 | 70 |
| ⬜ | `tabelas/syss0201a.json` | 0,0% | 69 | 69 |
| ⬜ | `tabelas/syss0201b.json` | 0,0% | 69 | 69 |
| ⬜ | `tabelas/syss0201c.json` | 0,0% | 69 | 69 |
| ⬜ | `tabelas/syss0201d.json` | 0,0% | 69 | 69 |
| ⬜ | `tabelas/evts0301i.json` | 0,0% | 66 | 66 |
| ⬜ | `tabelas/evts0301h.json` | 0,0% | 64 | 64 |
| ⬜ | `tabelas/evts0301.json` | 0,0% | 63 | 63 |
| ⬜ | `tabelas/evts0301g.json` | 0,0% | 54 | 54 |
| ⬜ | `tabelas/evts0301e.json` | 0,0% | 52 | 52 |
| ⬜ | `tabelas/evts0301f.json` | 0,0% | 52 | 52 |
| ⬜ | `tabelas/eidolon.json` | 0,0% | 48 | 48 |
| ⬜ | `tabelas/evts0402a.json` | 0,0% | 47 | 47 |
| ⬜ | `tabelas/evts0403b.json` | 0,0% | 47 | 47 |
| ⬜ | `tabelas/evts0401.json` | 0,0% | 46 | 46 |
| ⬜ | `tabelas/stage.json` | 0,0% | 44 | 44 |
| ⬜ | `tabelas/map.json` | 0,0% | 42 | 42 |
| ⬜ | `tabelas/evts0301d.json` | 0,0% | 41 | 41 |
| ⬜ | `tabelas/evts0301c.json` | 0,0% | 40 | 40 |
| ⬜ | `tabelas/galaxy.json` | 0,0% | 40 | 40 |
| ⬜ | `tabelas/stat.json` | 0,0% | 40 | 40 |
| ⬜ | `tabelas/exploration.json` | 0,0% | 37 | 37 |
| ⬜ | `tabelas/evts0403b-1-1-1.json` | 0,0% | 36 | 36 |
| ⬜ | `tabelas/evts0403a.json` | 0,0% | 34 | 34 |
| ⬜ | `tabelas/evts0901a.json` | 0,0% | 33 | 33 |
| ⬜ | `tabelas/trcs0405a-1.json` | 0,0% | 31 | 31 |
| ⬜ | `tabelas/banner.json` | 0,0% | 30 | 30 |
| ⬜ | `tabelas/evts0602a.json` | 0,0% | 30 | 30 |
| 🔄 | `tabelas/_outros.json` | 1,7% | 2.053 | 2.088 |
| 🔄 | `tabelas/condition.json` | 0,4% | 1.366 | 1.371 |
| 🔄 | `tabelas/unlock.json` | 30,7% | 904 | 1.304 |
| 🔄 | `tabelas/desc.json` | 4,8% | 259 | 272 |
<!-- mapa:fim -->
