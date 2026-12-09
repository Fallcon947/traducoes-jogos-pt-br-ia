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

Atualizado em 2026-12-09 por `python extrator/lotes.py estado`. O que falta, arquivo por arquivo, no [mapa](#mapa-por-arquivo) no fim deste documento.

**24,2% traduzido**: 42.549 de 175.742 textos (133.193 pendentes). Arquivos: 107 de 261 completos; faltam 154 (0 🔄 parciais e 154 ⬜ não iniciados).

| Área | % | Textos traduzidos | Pendentes | Arquivos ✅ / 🔄 / ⬜ | Arquivos faltando |
|---|---:|---:|---:|---:|---:|
| cenas | 0,0% | 0 / 15.609 | 15.609 | 0 / 0 / 34 | 34 |
| historia | 38,5% | 29.872 / 77.623 | 47.751 | 13 / 0 / 14 | 14 |
| interface | 100,0% | 12.677 / 12.677 | 0 | 94 / 0 / 0 | 0 |
| tabelas | 0,0% | 0 / 69.833 | 69.833 | 0 / 0 / 106 | 106 |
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

Última vez: ✅ build 198 (dezembro de 2026). Um texto novo (`err:stove_iap_initialize_failed`), nenhum EN mudado; a STOVE trocou os arquivos traduzidos pelos originais novos, e o launcher v1.2 passou a refazer o backup sozinho ao aplicar.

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
- ⬜ Conferência da interface e das histórias traduzidas (v0.1 a v0.4) no jogo, ainda não relatada.

Depois, restaurar se for só teste. Não testar sem o usuário: o jogo tem proteção própria (`ssr-stove-shield`).

## 4. Publicar cada versão — [mínimo]

- `python extrator/montar.py "<jogo>"` e `python ../launcher/release.py preparar czn --versao <nova>` (o launcher aceita o
  pacote pelo catálogo assinado, sem recompilar).
- `--jogo czn --verify` no jogo real (só leitura) e teste no jogo pelo usuário (etapa 3).
- Manter o `ChaosZeroNightmare/README.md` em dia (o release leva `manifest.json`, `payload/`,
  `traducao.json`, o README como LEIA-ME.md e, se houver, `icone.png`). Opcional: ícone em `icone.png` (senão, vem do exe do jogo).
- `python ../launcher/release.py pacote czn` e `publicar czn`; commitar `catalogo.json` e `catalogo.sig`.
- `Atualizacoes.VersaoAtual` só muda em release oficial.

Última vez: ✅ v0.4 (dezembro de 2026, build 198, histórias secundárias).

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

## 7. História principal (`historia/story_main_*`) — 🔄 só falta decidir o `part1`

<!-- etapa: historia/story_main -->**Progresso:** 89,2% (21.926 de 24.570 textos); 2.644 pendentes em 1 de 7 arquivo(s).<!-- /etapa -->

24.570 falas, ~224 mil palavras. Traduzir parte por parte, na ordem, com o contexto contínuo (quem fala, fala
anterior). Um agente ou sessão por bloco de ~1.000 falas.

| Parte | Falas | Estado |
|---|---:|---|
| `story_main_part1` | 2.644 | ⬜ |
| `story_main_part1new` | 3.416 | ✅ |
| `story_main_part2` | 2.102 | ✅ |
| `story_main_part3` | 3.179 | ✅ |
| `story_main_part4` | 3.774 | ✅ |
| `story_main_part5` | 4.098 | ✅ |
| `story_main_part6` | 5.357 | ✅ |

- ⬜ **Antes de começar:** descobrir se o jogo usa `part1`, `part1new` ou os dois (só 191 falas em comum; o
  `new` parece ser o prólogo refeito). Se só um for usado, o outro sai da fila. **[pouco]** + teste no jogo.
- Resumos por parte em `contexto/resumos/<parte>.md` (enredo, personagens com gênero e voz, notas de
  tradução), como no PGR; leia os anteriores antes de cada bloco.

## 8. Cartas, combatentes e combate (`tabelas/card`, `combatant`, `keyword`, `ego`, `relic`, `savedata`, `stat`, `class`) — ⬜ [muito alto]

<!-- etapa: tabelas/card.json tabelas/combatant.json tabelas/keyword.json tabelas/ego.json tabelas/relic.json tabelas/savedata.json tabelas/stat.json tabelas/class.json -->**Progresso:** 0,0% (0 de 10.876 textos); 10.876 pendentes em 8 de 8 arquivo(s).<!-- /etapa -->

~12 mil textos, ~95 mil palavras. Descrições com muitas marcações (`$Shield$`, `<color_orange>`, `{0}`):
o QA de marcas é essencial. Seguir o glossário à risca (palavras-chave de carta). Vem cedo porque aparece em
toda partida.

## 9. Cenas e encontros (`cenas/`, `tabelas/encounter`) — ⬜ [muito alto]

<!-- etapa: cenas/ tabelas/encounter.json -->**Progresso:** 0,0% (0 de 25.440 textos); 25.440 pendentes em 35 de 35 arquivo(s).<!-- /etapa -->

15.609 falas de cenas (~159 mil palavras) e 9.831 textos de encontros (~39 mil palavras). As cenas têm quem
fala; os encontros são escolhas e resultados de eventos durante a Incursão.

## 10. Histórias secundárias (`historia/` fora de `story_main`) — 🔄 [muito alto], dividir por arquivo

<!-- etapa: historia/ !historia/story_main -->**Progresso:** 15,0% (7.946 de 53.053 textos); 45.107 pendentes em 13 de 20 arquivo(s).<!-- /etapa -->

| Arquivo | Falas | Estado |
|---|---:|---|
| `story_sub_part*` (7) | 7.946 | ✅ (v0.4) |
| `story_trauma_code_*` (6) | 8.018 | ⬜ Código Trauma |
| `story_counseling*` (2) | 13.816 | ⬜ Aconselhamento |
| `story_friendship` | 5.369 | ⬜ afinidade |
| `story_char_messenger_chat` | 4.716 | ⬜ Unigram (mensagens) |
| `story_visit` | 3.747 | ⬜ visitas |
| `story_etc` | 9.005 | ⬜ diversos |
| `story_live_event` | 436 | ⬜ evento |

## 11. Demais tabelas (`tabelas/` restantes) — ⬜ [muito alto]

<!-- etapa: tabelas/ !tabelas/card.json !tabelas/combatant.json !tabelas/keyword.json !tabelas/ego.json !tabelas/relic.json !tabelas/savedata.json !tabelas/stat.json !tabelas/class.json !tabelas/encounter.json -->**Progresso:** 0,0% (0 de 49.126 textos); 49.126 pendentes em 97 de 97 arquivo(s).<!-- /etapa -->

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

## 13. Revisão por contexto — ⬜ [muito alto], depois da tradução

Como no PGR: reler parte por parte com as falas vizinhas, corrigindo gênero, vozes e glossário. Só depois que
a história principal estiver traduzida.

---

<!-- mapa:inicio (gerado por lotes.py estado; não edite à mão) -->
# Mapa por arquivo

Gerado por `python extrator/lotes.py estado` em 2026-12-09; não edite à mão. Cada área com pendências lista os arquivos que faltam, os maiores primeiro: ✅ completo · 🔄 parcial (com a % traduzida) · ⬜ não iniciado. "Pendentes" conta textos sem PT. As áreas completas só aparecem na tabela de [Progresso](#progresso).

O legado (`textos/legado/`) fica de fora: o jogo não usa esses textos. Para traduzir um arquivo: `python extrator/lotes.py novo <qtd> <arquivo>`.

## cenas

0,0% traduzido · 15.609 pendentes · 34 arquivo(s) faltando (0 🔄, 34 ⬜) e 0 ✅ completo(s).

| | Arquivo | % | Pendentes | Total |
|---|---|---:|---:|---:|
| ⬜ | `cenas/402s01.json` | 0,0% | 1.880 | 1.880 |
| ⬜ | `cenas/403s01.json` | 0,0% | 1.783 | 1.783 |
| ⬜ | `cenas/401s01.json` | 0,0% | 1.601 | 1.601 |
| ⬜ | `cenas/404s01.json` | 0,0% | 1.426 | 1.426 |
| ⬜ | `cenas/904s01.json` | 0,0% | 1.285 | 1.285 |
| ⬜ | `cenas/300s02.json` | 0,0% | 1.192 | 1.192 |
| ⬜ | `cenas/302s02.json` | 0,0% | 1.133 | 1.133 |
| ⬜ | `cenas/900s02.json` | 0,0% | 1.009 | 1.009 |
| ⬜ | `cenas/400s01.json` | 0,0% | 983 | 983 |
| ⬜ | `cenas/905s02.json` | 0,0% | 974 | 974 |
| ⬜ | `cenas/e03s01.json` | 0,0% | 387 | 387 |
| ⬜ | `cenas/e04s02.json` | 0,0% | 366 | 366 |
| ⬜ | `cenas/e01s01.json` | 0,0% | 216 | 216 |
| ⬜ | `cenas/e02s01.json` | 0,0% | 200 | 200 |
| ⬜ | `cenas/811s01.json` | 0,0% | 96 | 96 |
| ⬜ | `cenas/802s02.json` | 0,0% | 80 | 80 |
| ⬜ | `cenas/000s01.json` | 0,0% | 75 | 75 |
| ⬜ | `cenas/815s01.json` | 0,0% | 71 | 71 |
| ⬜ | `cenas/803s02.json` | 0,0% | 68 | 68 |
| ⬜ | `cenas/804s01.json` | 0,0% | 67 | 67 |
| ⬜ | `cenas/808s01.json` | 0,0% | 63 | 63 |
| ⬜ | `cenas/805s02.json` | 0,0% | 62 | 62 |
| ⬜ | `cenas/813s01.json` | 0,0% | 62 | 62 |
| ⬜ | `cenas/812s01.json` | 0,0% | 61 | 61 |
| ⬜ | `cenas/805s01.json` | 0,0% | 59 | 59 |
| ⬜ | `cenas/809s01.json` | 0,0% | 59 | 59 |
| ⬜ | `cenas/_outros.json` | 0,0% | 57 | 57 |
| ⬜ | `cenas/802s03.json` | 0,0% | 55 | 55 |
| ⬜ | `cenas/810s01.json` | 0,0% | 50 | 50 |
| ⬜ | `cenas/816s01.json` | 0,0% | 50 | 50 |
| ⬜ | `cenas/801s01.json` | 0,0% | 46 | 46 |
| ⬜ | `cenas/814s01.json` | 0,0% | 32 | 32 |
| ⬜ | `cenas/804s02.json` | 0,0% | 31 | 31 |
| ⬜ | `cenas/807s01.json` | 0,0% | 30 | 30 |

## historia

38,5% traduzido · 47.751 pendentes · 14 arquivo(s) faltando (0 🔄, 14 ⬜) e 13 ✅ completo(s).

| | Arquivo | % | Pendentes | Total |
|---|---|---:|---:|---:|
| ⬜ | `historia/story_counseling.json` | 0,0% | 13.813 | 13.813 |
| ⬜ | `historia/story_etc.json` | 0,0% | 9.005 | 9.005 |
| ⬜ | `historia/story_friendship.json` | 0,0% | 5.369 | 5.369 |
| ⬜ | `historia/story_char_messenger_chat.json` | 0,0% | 4.716 | 4.716 |
| ⬜ | `historia/story_visit.json` | 0,0% | 3.747 | 3.747 |
| ⬜ | `historia/story_main_part1.json` | 0,0% | 2.644 | 2.644 |
| ⬜ | `historia/story_trauma_code_1041.json` | 0,0% | 1.801 | 1.801 |
| ⬜ | `historia/story_trauma_code_30134.json` | 0,0% | 1.580 | 1.580 |
| ⬜ | `historia/story_trauma_code_30048.json` | 0,0% | 1.356 | 1.356 |
| ⬜ | `historia/story_trauma_code_1052.json` | 0,0% | 1.309 | 1.309 |
| ⬜ | `historia/story_trauma_code_1004.json` | 0,0% | 1.172 | 1.172 |
| ⬜ | `historia/story_trauma_code_1062.json` | 0,0% | 800 | 800 |
| ⬜ | `historia/story_live_event.json` | 0,0% | 436 | 436 |
| ⬜ | `historia/story_counseling_memoryerase.json` | 0,0% | 3 | 3 |

## tabelas

0,0% traduzido · 69.833 pendentes · 106 arquivo(s) faltando (0 🔄, 106 ⬜) e 0 ✅ completo(s).

| | Arquivo | % | Pendentes | Total |
|---|---|---:|---:|---:|
| ⬜ | `tabelas/encounter.json` | 0,0% | 9.831 | 9.831 |
| ⬜ | `tabelas/card.json` | 0,0% | 5.329 | 5.329 |
| ⬜ | `tabelas/tooltip.json` | 0,0% | 4.261 | 4.261 |
| ⬜ | `tabelas/story.json` | 0,0% | 3.747 | 3.747 |
| ⬜ | `tabelas/town.json` | 0,0% | 3.708 | 3.708 |
| ⬜ | `tabelas/char.json` | 0,0% | 3.333 | 3.333 |
| ⬜ | `tabelas/combatant.json` | 0,0% | 3.291 | 3.291 |
| ⬜ | `tabelas/item.json` | 0,0% | 2.580 | 2.580 |
| ⬜ | `tabelas/zero.json` | 0,0% | 2.528 | 2.528 |
| ⬜ | `tabelas/_outros.json` | 0,0% | 2.088 | 2.088 |
| ⬜ | `tabelas/disaster.json` | 0,0% | 1.850 | 1.850 |
| ⬜ | `tabelas/event.json` | 0,0% | 1.774 | 1.774 |
| ⬜ | `tabelas/supporter.json` | 0,0% | 1.400 | 1.400 |
| ⬜ | `tabelas/condition.json` | 0,0% | 1.371 | 1.371 |
| ⬜ | `tabelas/quest.json` | 0,0% | 1.345 | 1.345 |
| ⬜ | `tabelas/unlock.json` | 0,0% | 1.304 | 1.304 |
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
| ⬜ | `tabelas/desc.json` | 0,0% | 272 | 272 |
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
| ⬜ | `tabelas/trc.json` | 0,0% | 146 | 146 |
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
| ⬜ | `tabelas/sub.json` | 0,0% | 38 | 38 |
| ⬜ | `tabelas/exploration.json` | 0,0% | 37 | 37 |
| ⬜ | `tabelas/evts0403b-1-1-1.json` | 0,0% | 36 | 36 |
| ⬜ | `tabelas/evts0403a.json` | 0,0% | 34 | 34 |
| ⬜ | `tabelas/evts0901a.json` | 0,0% | 33 | 33 |
| ⬜ | `tabelas/trcs0405a-1.json` | 0,0% | 31 | 31 |
| ⬜ | `tabelas/banner.json` | 0,0% | 30 | 30 |
| ⬜ | `tabelas/evts0602a.json` | 0,0% | 30 | 30 |
| ⬜ | `tabelas/trauma.json` | 0,0% | 30 | 30 |
<!-- mapa:fim -->
