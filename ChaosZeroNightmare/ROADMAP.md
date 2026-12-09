# Roadmap — tradução PT-BR de Chaos Zero Nightmare

Etapas em ordem de prioridade. Formato, testes e scripts em `AGENTS.md`; regras de estilo, glossário e fluxo
dos lotes em `TRANSLATION_GUIDE.md`.

O roadmap tem duas partes:

- **Tarefas contínuas:** se repetem a cada atualização do jogo ou a cada lote e nunca "acabam".
- **Tarefas completáveis:** têm fim.

Etiquetas: ✅ feito · 🔄 em andamento · ⬜ não iniciado.

<!-- estado:inicio (gerado por lotes.py estado; não edite à mão) -->
## Progresso

Atualizado em 2026-12-09 por `python extrator/lotes.py estado`. Mapa por arquivo, com as etiquetas ✅ 🔄 ⬜, em [`STATUS.md`](STATUS.md).

**24,2% traduzido**: 42.549 de 175.742 textos (133.193 pendentes). Arquivos: 107 de 261 completos; faltam 154 (0 🔄 parciais e 154 ⬜ não iniciados).

| Área | % | Textos traduzidos | Pendentes | Arquivos ✅ / 🔄 / ⬜ | Arquivos faltando |
|---|---:|---:|---:|---:|---:|
| cenas | 0,0% | 0 / 15.609 | 15.609 | 0 / 0 / 34 | 34 |
| historia | 38,5% | 29.872 / 77.623 | 47.751 | 13 / 0 / 14 | 14 |
| interface | 100,0% | 12.677 / 12.677 | 0 | 94 / 0 / 0 | 0 |
| tabelas | 0,0% | 0 / 69.833 | 69.833 | 0 / 0 / 106 | 106 |
<!-- estado:fim -->

## Consumo de tokens

Mesma escala do roadmap do PGR:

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

## 0. Acompanhar o jogo (sempre que houver atualização) — [pouco]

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
5. Gerar o pacote (etapa 12).

Última vez: ✅ build 198 (dezembro de 2026). Um texto novo (`err:stove_iap_initialize_failed`), nenhum EN mudado; a STOVE trocou os arquivos traduzidos pelos originais novos, e o launcher v1.2 passou a refazer o backup sozinho ao aplicar.

## 1. QA a cada lote — [mínimo] por lote

- `qa.py --lote L####` antes de `lotes.py importar`, revisando o que for sinalizado.
- `qa.py` em todo `textos/` antes de cada pacote: corrigir pelo menos **marcas** (o montador recusa) e ficar de
  olho no **espaço do `text.db`** (acima de 100% da folga do legado, é preciso encurtar textos).
- Registrar na seção 4 do guia a voz de cada personagem na primeira cena importante dele.

## 2. Testar no jogo (usuário) — [mínimo]

A cada pacote novo, aplicar pelo launcher e conferir:

- abertura do jogo e lobby, sem chaves no lugar de textos nem novo download;
- as telas do que foi traduzido (menus, cartas, uma cena da história);
- textos longos que podem não caber (botões, títulos de carta, nomes de status);
- acentos e símbolos (já confirmados nos testes C e D, mas vale olhar fontes de outras telas).

- ✅ Testes C e D (lobby e história em PT, acentos, gravação por trechos).
- ⬜ Conferência da interface e da história principal traduzidas (v0.1 a v0.3) no jogo, ainda não relatada.

Depois, restaurar se for só teste. Não testar sem o usuário: o jogo tem proteção própria (`ssr-stove-shield`).

---

# Tarefas completáveis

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
- ✅ Etapas 3 e 4: toda a interface traduzida (12.677 textos).
- ✅ Primeiro pacote real publicado (v0.1, build 196) e adaptado ao build 198 (v0.2).
- ✅ História principal no pacote (v0.3, build 198).
- ✅ Launcher que reaplica e restaura mesmo depois de a STOVE trocar os arquivos (v1.2).
- ✅ QA de integridade comum (`../common/integridade.py`) e mapa do progresso (`STATUS.md`, `lotes.py estado`).
- ✅ Data da última atualização da tradução no launcher (v1.3).
- ✅ Motor comum dos lotes e do QA (`../common/lotes.py`, `../common/qa.py`), verificação automática dos pull requests e testes (`../tests/`).

## 3. Interface principal (`interface/ui_*`) — ✅ concluída

3.770 textos curtos, ~22 mil palavras. Menus, botões, títulos de tela. É o que aparece o tempo todo e serve de
base para a memória (os mesmos rótulos se repetem em tabelas e cenas).

- `lotes.py novo 300` (sem prefixo já começa por aqui), cerca de 13 lotes.
- Atenção ao tamanho: o QA sinaliza PT com mais de 1,6x os bytes do EN.
- ✅ Primeiro pacote real (etapa 12) publicado; ⬜ teste no jogo (etapa 2), para ver se os textos cabem.

## 4. Demais textos de interface (`interface/` fora de `ui_*`) — ✅ concluída

8.906 textos, ~104 mil palavras: popups, toasts, erros, tutoriais rápidos, títulos, SNS, Unigram (mensagens),
aconselhamento, cidade. Dividir por arquivo (`lotes.py resumo --arquivos`). Os de jogabilidade (popup, toast,
erros, battle, card) antes dos de conteúdo (sns, talk, counseling).

## 5. História principal (`historia/story_main_*`) — 🔄 só falta decidir o `part1`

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

## 6. Cartas, combatentes e combate (`tabelas/card`, `combatant`, `keyword`, `ego`, `relic`, `savedata`, `stat`, `class`) — ⬜ [muito alto]

~12 mil textos, ~95 mil palavras. Descrições com muitas marcações (`$Shield$`, `<color_orange>`, `{0}`):
o QA de marcas é essencial. Seguir o glossário à risca (palavras-chave de carta). Vem cedo porque aparece em
toda partida.

## 7. Cenas e encontros (`cenas/`, `tabelas/encounter`) — ⬜ [muito alto]

15.609 falas de cenas (~159 mil palavras) e 9.831 textos de encontros (~39 mil palavras). As cenas têm quem
fala; os encontros são escolhas e resultados de eventos durante a Incursão.

## 8. Histórias secundárias (`historia/` fora de `main`) — ⬜ [muito alto], dividir por arquivo

| Arquivo | Falas | Observação |
|---|---:|---|
| `story_sub_part*` (7) | 7.946 | histórias secundárias |
| `story_trauma_code_*` (6) | 8.018 | Código Trauma |
| `story_counseling*` (2) | 13.816 | Aconselhamento |
| `story_friendship` | 5.369 | afinidade |
| `story_char_messenger_chat` | 4.716 | Unigram (mensagens) |
| `story_visit` | 3.747 | visitas |
| `story_etc` | 9.005 | diversos |
| `story_live_event` | 436 | evento |

## 9. Demais tabelas (`tabelas/` restantes) — ⬜ [muito alto]

~45 mil textos, ~400 mil palavras: itens, conquistas, missões, cidade, tutoriais, tooltips, codex, arquivo,
eventos, monstros, parceiros e as 86 tabelas menores de `_outros`/eventos. Priorizar o que aparece em menus
(item, tooltip, tutorial, quest, achievement) antes de lore (archive, codex, event).

## 10. Pendências técnicas — 🔄 [pouco] cada

- ⬜ Confirmar em mais telas que o legado (`enact@`) nunca aparece, antes de depender dos ~917 KB (o teste D não
  mostrou "[L]" no que foi visto).
- ⬜ Nomes de quem fala que ficaram em coreano entre aspas: resolver os que importarem (só afeta o contexto,
  não o jogo).
- ⬜ TAP TO START já identificado como imagem (`czn_touch_to_start`). Textos fora do `text.db` e dos `story.db` (ver `AGENTS.md`): legendas `subtitle/en/*.srt`, `voice_text/en/`,
  `local/collapse_text/en/` e imagens com texto (`banner/lobby/en/`, `event/en/`, `disaster/en/`,
  `effect/en/`, TAP TO START). Avaliar formato e montar como os demais. **[médio]** para investigar.
- ⬜ Se o espaço do `text.db` apertar: medir com o QA e escolher entre encurtar textos e usar outro idioma como
  hospedeiro (ver a seção "Tamanho" do `AGENTS.md`).

## 11. Revisão por contexto — ⬜ [muito alto], depois da tradução

Como no PGR: reler parte por parte com as falas vizinhas, corrigindo gênero, vozes e glossário. Só depois que
a história principal estiver traduzida.

## 12. Publicar cada versão — [mínimo]

- `python extrator/montar.py "<jogo>"` e `python ../launcher/release.py preparar czn --versao <nova>` (o launcher aceita o
  pacote pelo catálogo assinado, sem recompilar).
- `--jogo czn --verify` no jogo real (só leitura) e teste no jogo pelo usuário (etapa 2).
- Manter o `ChaosZeroNightmare/README.md` em dia (o release leva `manifest.json`, `payload/`,
  `traducao.json`, o README como LEIA-ME.md e, se houver, `icone.png`). Opcional: ícone em `icone.png` (senão, vem do exe do jogo).
- `python ../launcher/release.py pacote czn` e `publicar czn`; commitar `catalogo.json` e `catalogo.sig`.
- `Atualizacoes.VersaoAtual` só muda em release oficial.

Última vez: ✅ v0.3 (dezembro de 2026, build 198, história principal), com o launcher v1.3.
