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

Atualizado em 2026-12-24 por `python extrator/lotes.py estado`. O que falta, arquivo por arquivo, no [mapa](#mapa-por-arquivo) no fim deste documento.

**100,0% traduzido**: 182.473 de 182.473 textos (0 pendentes). Arquivos: 272 de 272 completos; faltam 0 (0 🔄 parciais e 0 ⬜ não iniciados).

| Área | % | Textos traduzidos | Pendentes | Arquivos ✅ / 🔄 / ⬜ | Arquivos faltando |
|---|---:|---:|---:|---:|---:|
| cenas | 100,0% | 16.792 / 16.792 | 0 | 36 / 0 / 0 | 0 |
| historia | 100,0% | 79.865 / 79.865 | 0 | 29 / 0 / 0 | 0 |
| interface | 100,0% | 13.041 / 13.041 | 0 | 96 / 0 / 0 | 0 |
| tabelas | 100,0% | 72.775 / 72.775 | 0 | 111 / 0 / 0 | 0 |
<!-- estado:fim -->

## Consumo de tokens

| Etiqueta | O que significa | Referência |
|---|---|---|
| **[mínimo]** | Só scripts ou decisões do usuário; a IA quase não lê texto | menos de ~20 mil tokens |
| **[pouco]** | Scripts + conferência de poucos textos | até ~60 itens a ler ou traduzir |
| **[médio]** | Um bloco de leitura ou tradução de tamanho normal | ~60 a 200 itens com contexto, ou algumas centenas de textos curtos |
| **[alto]** | Vários arquivos ou milhares de textos curtos | ~200 a 500 itens com contexto, ou alguns milhares de textos |
| **[muito alto]** | Grupos inteiros ou dezenas de milhares de textos; dividir em vários agentes e sessões | mais de ~500 itens com contexto, ou mais de ~5 mil textos |

Volume total (build 230, sem o legado): **182.473 textos**, cerca de 1,8 milhão de palavras em inglês. A tradução está
completa; o consumo daqui para a frente é de revisão e do que cada atualização do jogo trouxer.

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

Última vez: ✅ build 230 (24/12/2026), um texto novo e 13 com o EN alterado. Antes: build 229 (23/12/2026), com a parte 7
da história e a temporada Evolução Semeada. Os dois já estão traduzidos em `textos/`, mas ainda não saíram num pacote
publicado (a v0.10 é do build 210).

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
- ✅ Pacote do build 229 no Mac, copiado à mão: textos em PT. O som sumiu depois do login e voltou ao
  reiniciar o jogo.
- 🔄 Interface conferida em parte: textos cortados, texto sob botão, "Concluído", "Pegar tudo" e "Éter" corrigidos
  na v0.5.1 e na v0.6 (seção 8 do guia).
- ⬜ Pacote do build 230 com as tabelas grandes: cartas, tooltips, itens, personagens e encontros. Procurar textos longos
  que não cabem.
- ⬜ Histórias de aconselhamento e dos eventos (v0.7) e a parte 7 da história principal.
- ⬜ Títulos dos episódios, mapa da história, condições de desbloqueio e "Ponto de Retorno" na Torre (v0.8).
- ⬜ Efeitos de status, loja, gacha, correio e configurações (v0.9).

Depois, restaurar se for só teste. Não testar sem o usuário: o jogo tem proteção própria (`ssr-stove-shield`).

## 4. Publicar cada versão — [mínimo]

- `python extrator/montar.py "<jogo>"` e `python ../launcher/release.py preparar czn --versao <nova>` (o launcher aceita o
  pacote pelo catálogo assinado, sem recompilar).
- `--jogo czn --verify` no jogo real (só leitura) e teste no jogo pelo usuário (etapa 3).
- Manter o `ChaosZeroNightmare/README.md` em dia (o release leva `manifest.json`, `payload/`,
  `traducao.json`, o README como LEIA-ME.md e, se houver, `icone.png`). Opcional: ícone em `icone.png` (senão, vem do exe do jogo).
- `python ../launcher/release.py pacote czn` e `publicar czn`; commitar `catalogo.json` e `catalogo.sig`.
- `Atualizacoes.VersaoAtual` só muda em release oficial.

Última vez: ✅ v0.10 (18/12/2026, build 210, mais 20 tabelas). Próxima: ⬜ a primeira com 100% dos textos, para o build
230. Com o launcher v1.5 ou mais novo, a versão nova se aplica por cima da anterior, sem restaurar antes.

---

# Tarefas completáveis

Têm fim. As concluídas ficam resumidas abaixo e saem da numeração; as etapas numeradas são só as que faltam.

## Já concluídas

**Tradução** (100% dos textos do build 230):

- ✅ Interface: menus, botões, popups, avisos, erros e tutoriais rápidos (v0.1).
- ✅ História principal: partes 1 a 6 (v0.3), a versão antiga da parte 1 (v0.6) e a parte 7 (build 229). A
  `story_main_part1` é a versão antiga; o jogo usa a `part1new`.
- ✅ Demais histórias: secundárias (v0.4), visitas e Trauma Codes (v0.5 e v0.7), amizade, mensagens e eventos ao vivo
  (v0.6), aconselhamento e eventos (v0.7).
- ✅ Cenas (v0.5) e encontros.
- ✅ Tabelas: as menores (v0.9 e v0.10) e as grandes, com cartas, combatentes, personagens, itens, tooltips e a Cidade Ark.
- ✅ Textos de apoio da história: títulos dos episódios, sinopses do mapa e condições (`tabelas/story.json`, v0.8).
- ✅ Decisões de estilo e glossário inteiro aprovado, com uma entrada por sentido (seções 2 e 12 do guia).

**Ferramentas e pacote:**

- ✅ Formato decifrado (`manifest.ssra`, volumes `.ssrc`, cifra XOR dos `.db`, XXH64 e etag), extrator com ida e volta exata
  e montador com gravação só dos trechos alterados.
- ✅ Testes A, B, C e D no jogo (resultados no `AGENTS.md`).
- ✅ Lotes, QA e glossário comuns em `../common/`, progresso por arquivo neste roadmap e verificação automática dos pull
  requests.
- ✅ Launcher: entrada do jogo, reaplicação depois de a STOVE trocar os arquivos (v1.2), data da última atualização (v1.3) e
  versão nova por cima da anterior (v1.5).

## 5. Revisão por contexto da história principal — 🔄 parte 1 revisada, faltam as partes 2 a 7 [muito alto], um capítulo por sessão

Reler cada capítulo com a main, as subs que saem dela e os textos de apoio do mapa juntos, gravando um resumo por
capítulo e corrigindo gênero, falas trocadas, vozes e glossário. Passo a passo na seção 11 do guia; ferramenta
`extrator/revisar.py`. Prioridades: o gênero do Comandante (seção 8 do guia, item 7), falas trocadas ou incompletas
(vistas na revisão do PR 31) e a voz de cada personagem.

Capítulo por capítulo, na ordem (`python extrator/revisar.py capitulos` mostra o que já foi feito):

| Parte | Capítulos | Falas (main + subs) | Estado |
|---|---|---:|---|
| `part1new` | 01 a 05 | 5.017 | ✅ revisada (v0.8) |
| `part2` | 06 a 08 | 2.561 | ⬜ |
| `part3` | 01 a 03 | 3.627 | ⬜ |
| `part4` | 01 a 03 | 4.545 | ⬜ |
| `part5` | 01 a 03 | 5.167 | ⬜ |
| `part6` | 00 a 03 | 6.993 | ⬜ |
| `part7` | 01 | 1.476 | ⬜ ainda não aparece em `revisar.py capitulos` |

Atualize a coluna "Estado" a cada capítulo revisado (🔄 com os capítulos feitos, ✅ quando a parte terminar).

Leia os resumos dos capítulos anteriores (`contexto/resumos/<parte>/`) antes de cada bloco. A `story_main_part1` (versão
antiga da parte 1) fica de fora.

## 6. Revisão por contexto das demais histórias — ⬜ não iniciada [muito alto]

Depois da história principal, no mesmo modelo, por arquivo de `historia/`: Trauma Codes, aconselhamento, eventos, amizade,
visitas e mensagens. As secundárias (`story_sub_*`) entram junto com a história principal, na etapa 5.

## 7. Pendências técnicas — 🔄 em andamento [pouco] cada

- ⬜ Textos fora do `text.db` e dos `story.db` (ver `AGENTS.md`): legendas `subtitle/en/*.srt`, `voice_text/en/`,
  `local/collapse_text/en/` e imagens com texto (`banner/lobby/en/`, `event/en/`, `disaster/en/`, `effect/en/`, e o TAP TO
  START, em `czn_touch_to_start`). Avaliar formato e montar como os demais. **[médio]** para investigar.
- ⬜ Confirmar em mais telas que o legado (`enact@`) nunca aparece: o pacote já usa o espaço dele para o PT caber (o teste D não
  mostrou "[L]" no que foi visto).
- ⬜ Incluir a parte 7 em `extrator/revisar.py`, para a etapa 5.
- ⬜ Nomes de quem fala que ficaram em coreano entre aspas: resolver os que importarem (só afeta o contexto,
  não o jogo).
- Espaço do `text.db`: 31,9% da folga usada com 100% dos textos. Se um dia apertar, encurtar textos ou usar outro idioma como
  hospedeiro (seção "Tamanho" do `AGENTS.md`).

---

<!-- mapa:inicio (gerado por lotes.py estado; não edite à mão) -->
# Mapa por arquivo

Gerado por `python extrator/lotes.py estado` em 2026-12-24; não edite à mão. Cada área com pendências lista os arquivos que faltam, os maiores primeiro: ✅ completo · 🔄 parcial (com a % traduzida) · ⬜ não iniciado. "Pendentes" conta textos sem PT. As áreas completas só aparecem na tabela de [Progresso](#progresso).

O legado (`textos/legado/`) fica de fora: o jogo não usa esses textos. Para traduzir um arquivo: `python extrator/lotes.py novo <qtd> <arquivo>`.

✅ Todos os 272 arquivos completos.
<!-- mapa:fim -->
