# Roadmap — tradução PT-BR de Punishing: Gray Raven

Este documento junta as etapas da tradução, em ordem de prioridade, e o progresso de cada uma. Formato, testes e
scripts estão em `AGENTS.md`; regras de estilo, glossário e o fluxo dos lotes, em `TRANSLATION_GUIDE.md`.

**Como usar.** Veja a % por área em [Progresso](#progresso) e escolha uma etapa com ⬜ ou 🔄. Para traduzir, pegue no
[Mapa por arquivo](#mapa-por-arquivo) os arquivos (e, no PGR, as tabelas) da área da etapa: o caminho de cada um é o
prefixo de `python extrator/lotes.py novo <qtd> <prefixo>`. Para pedir a um agente, use os modelos do
`CONTRIBUTING.md`, seção 5, com a etapa e os arquivos daqui.

**Partes geradas.** `python extrator/lotes.py estado` regrava o bloco "Progresso", a linha "Progresso" de cada etapa
e o "Mapa por arquivo"; não as edite à mão. O resto é escrito à mão. A linha de cada etapa diz, num comentário
HTML, quais caminhos de `textos/` ela cobre.

Etiquetas: ✅ feito · 🔄 em andamento · ⬜ não iniciado. O consumo estimado de tokens de cada etapa segue a tabela
"Consumo de tokens".

<!-- estado:inicio (gerado por lotes.py estado; não edite à mão) -->
## Progresso

Atualizado em 2026-12-24 por `python extrator/lotes.py estado`. O que falta, arquivo por arquivo, no [mapa](#mapa-por-arquivo) no fim deste documento.

**100,0% traduzido**: 905.508 de 905.508 textos (0 pendentes). Arquivos: 1310 de 1310 completos; faltam 0 (0 🔄 parciais e 0 ⬜ não iniciados).

| Área | % | Textos traduzidos | Pendentes | Arquivos ✅ / 🔄 / ⬜ | Arquivos faltando |
|---|---:|---:|---:|---:|---:|
| arquivo | 100,0% | 13.643 / 13.643 | 0 | 1 / 0 / 0 | 0 |
| combate | 100,0% | 26.835 / 26.835 | 0 | 1 / 0 / 0 | 0 |
| historia/01 Historia principal | 100,0% | 155.099 / 155.099 | 0 | 46 / 0 / 0 | 0 |
| historia/02 Historia oculta | 100,0% | 6.395 / 6.395 | 0 | 17 / 0 / 0 | 0 |
| historia/03 Floating Record | 100,0% | 68.678 / 68.678 | 0 | 17 / 0 / 0 | 0 |
| historia/04 Arcade Anima | 100,0% | 5.878 / 5.878 | 0 | 6 / 0 / 0 | 0 |
| historia/05 Historia extra | 100,0% | 11.453 / 11.453 | 0 | 6 / 0 / 0 | 0 |
| historia/06 Extra oculta | 100,0% | 4.736 / 4.736 | 0 | 5 / 0 / 0 | 0 |
| historia/07 Interludios | 100,0% | 17.705 / 17.705 | 0 | 31 / 0 / 0 | 0 |
| historia/09 Golden Vortex | 100,0% | 1.441 / 1.441 | 0 | 4 / 0 / 0 | 0 |
| historia/10 Border Pact | 100,0% | 1.712 / 1.712 | 0 | 8 / 0 / 0 | 0 |
| historia/11 Eventos | 100,0% | 29.859 / 29.859 | 0 | 36 / 0 / 0 | 0 |
| historia/12 Eventos festivos | 100,0% | 35.817 / 35.817 | 0 | 35 / 0 / 0 | 0 |
| historia/13 Adaptation Fitting | 100,0% | 715 / 715 | 0 | 2 / 0 / 0 | 0 |
| historia/14 Colaboracoes | 100,0% | 7.232 / 7.232 | 0 | 4 / 0 / 0 | 0 |
| historia/15 Interpretacao alternativa | 100,0% | 3.949 / 3.949 | 0 | 4 / 0 / 0 | 0 |
| historia/16 Palette Clash | 100,0% | 1.885 / 1.885 | 0 | 5 / 0 / 0 | 0 |
| historia/17 Multiversal Chronicles | 100,0% | 16.191 / 16.191 | 0 | 2 / 0 / 0 | 0 |
| historia/Afinidade | 100,0% | 56.554 / 56.554 | 0 | 135 / 0 / 0 | 0 |
| historia/Outras | 100,0% | 4.072 / 4.072 | 0 | 16 / 0 / 0 | 0 |
| historia/Sem capitulo | 100,0% | 5.594 / 5.594 | 0 | 8 / 0 / 0 | 0 |
| historia/resumos.json | 100,0% | 6.549 / 6.549 | 0 | 1 / 0 / 0 | 0 |
| interface | 100,0% | 14.680 / 14.680 | 0 | 7 / 0 / 0 | 0 |
| interface/telas | 100,0% | 46.584 / 46.584 | 0 | 803 / 0 / 0 | 0 |
| itens | 100,0% | 30.278 / 30.278 | 0 | 11 / 0 / 0 | 0 |
| missoes | 100,0% | 103.120 / 103.120 | 0 | 8 / 0 / 0 | 0 |
| modos | 100,0% | 88.894 / 88.894 | 0 | 76 / 0 / 0 | 0 |
| personagens | 100,0% | 95.552 / 95.552 | 0 | 10 / 0 / 0 | 0 |
| tutoriais | 100,0% | 44.057 / 44.057 | 0 | 3 / 0 / 0 | 0 |
| videos | 100,0% | 351 / 351 | 0 | 2 / 0 / 0 | 0 |
<!-- estado:fim -->

## Consumo de tokens

| Etiqueta | O que significa | Referência |
|---|---|---|
| **[mínimo]** | Só scripts ou decisões do usuário; a IA quase não lê texto | menos de ~20 mil tokens |
| **[pouco]** | Scripts + conferência de poucos textos | até ~60 itens a ler ou traduzir |
| **[médio]** | Um bloco de leitura ou tradução de tamanho normal | ~60 a 200 itens com contexto, ou algumas centenas de textos curtos |
| **[alto]** | Vários capítulos ou milhares de textos curtos | ~200 a 500 itens com contexto, ou alguns milhares de textos |
| **[muito alto]** | Grupos inteiros ou dezenas de milhares de textos; dividir em vários agentes e sessões | mais de ~500 itens com contexto, ou mais de ~5 mil textos |

A revisão por contexto custa mais por item que a tradução, porque cada item vem com as falas vizinhas. Os sinalizados e as sugestões caem em boa parte nas mesmas falas, então o total de itens a ler fica abaixo da soma das duas colunas.

---

# Tarefas contínuas

Se repetem a cada atualização do jogo, a cada revisão ou a cada versão, e nunca "acabam".

## 1. Acompanhar o jogo (sempre que houver atualização) — [pouco]

O PGR recebe atualizações de recursos sem mudar a versão e, às vezes, versões novas (a 7.0.0 veio depois da 4.9.1). Quando o launcher acusar "Índice de recursos diferente" ou a versão mudar:

1. `extrair_textos.py "<jogo>/PGR_Data/StreamingAssets" extracao --todos` (lê os originais do backup do launcher onde o jogo está traduzido). **[mínimo]**
2. `atualizar.py "<jogo>"` (diagnóstico) e depois `--gravar`. O script renova o EN, marca como pendente o que mudou, acrescenta textos novos e move para o arquivo certo as cenas cujo capítulo mudou de número ou de nome. **[mínimo]**
3. Traduzir o que ficou pendente (`lotes.py resumo`). Costuma ser **[pouco]**; um evento grande novo pode chegar a **[médio]**.
4. Publicar (etapa 4).

Última vez: ✅ patch de recursos de 20/12/2026 (v1.9.2): 2 textos novos e o `matrixmanifest` novo, com o CRC dos bundles de combate zerado de novo. Antes: dezembro de 2026 (jogo 7.0.0). Cerca de 8 mil textos novos e 1.486 com EN alterado, todos traduzidos (`lotes.py novo --desde <commit anterior ao extrator>`); 53 prefabs religados aos bundles novos e 218 bundles de telas antigas removidos pelo jogo.

## 2. QA contínuo — [mínimo] por etapa

O QA não é uma etapa separada: ele acompanha cada etapa que mexe em `textos/`.

- **Tradução por lotes (etapa 1):** `qa.py --lote L####` antes de `lotes.py importar`. Isso já faz parte do fluxo da seção 10 do `TRANSLATION_GUIDE.md`.
- **Revisão por contexto (etapa 5):** depois de importar cada bloco, rode `qa.py "historia/<grupo>/"` (prefixo em `textos/`) e corrija o que o QA apontar nas falas alteradas. A revisão também corrige o glossário, as variantes e o Comandante com gênero nas falas que lê.
- **Correções em massa (um termo ou nome em muitos textos):** `qa.py` nos arquivos alterados.
- **Antes de cada teste no jogo (etapa 3):** `qa.py` em todo `textos/`, corrigindo pelo menos **tags e placeholders**, que podem quebrar a exibição ou travar uma tela. **[pouco]**
- Falso positivo conhecido: falas narradas entre `< >` (ex.: cap. 28 Polaris Bond) aparecem como "tags", mas são texto.

Última vez: ✅ dezembro de 2026, antes da v1.2 (textos de combate e itens). Desde então, o QA dos PT novos ou alterados também roda na verificação automática de cada pull request (`../common/verificar_pr.py`).

## 3. Testar no jogo (usuário) — [mínimo]

- Aplicar com o launcher e conferir:
  - ⬜ login sem travar;
  - ⬜ uma cena da história principal e uma de afinidade;
  - ⬜ menus e telas (equipamento, missões);
  - ⬜ descrição de item;
  - ⬜ um vídeo com legenda e um com a legenda gravada na imagem;
  - ⬜ uma cena no formato novo da 7.0.0 (capítulo 45, "Let There Be Tomorrow");
  - ⬜ os painéis de vídeo do mundo aberto;
  - ⬜ textos das colunas achadas depois da v1.2 (missões, modos e personagens), que podem ser de eventos antigos.
- Se travar, ver o log em `%USERPROFILE%\AppData\LocalLow\kurogame\PGR\log\`.

Já testado: ✅ aplicar e restaurar pelo launcher (dezembro de 2026). A conferência dentro do jogo ainda não foi relatada.

## 4. Publicar cada versão — [mínimo]

- `aplicar.py --gravar` e registrar a mudança no `README.md`.
- `python ../launcher/release.py preparar pgr --versao <nova>`, `pacote pgr` e `publicar pgr`; commitar `catalogo.json` e `catalogo.sig` (`../AGENTS.md`, seção Release).
- Teste no jogo pelo usuário antes de publicar. `Atualizacoes.VersaoAtual` só muda em release oficial.

Última vez: ✅ v1.9.2 (20/12/2026, jogo 7.0.0, compatível com o patch de recursos de 20/12). Próxima: ⬜ a primeira com 100% dos
textos, com o que entrou em `modos/`, `missoes/`, `personagens/` e `combate/` depois da v1.9.2.

---

# Tarefas completáveis

Têm fim. As concluídas ficam resumidas abaixo e saem da numeração; as etapas numeradas são só as que faltam.

## Já concluídas

**Tradução** (100% dos textos do jogo 7.0.0):

- ✅ História, interface e telas; tutoriais (v1.1), combate e itens (v1.2), Arquivo (v1.6) e resumos das cenas (v1.7).
- ✅ Os cerca de 109 mil textos das colunas achadas depois da v1.2 (`alvos.json`): modos, missões e personagens.
- ✅ As 45 cenas no formato novo da 7.0.0 (v1.9) e as legendas que o jogo já traz nos vídeos (v1.8.4).
- ✅ Correções em massa: nomes próprios e rótulos traduzidos por engano, verbo com "o Vírus Punishing", Yui (F), acentos
  corrompidos e marcas de enchimento.
- ✅ Decisões de estilo: "o Escolhido" fica como está; "The Merciful One" é sempre "o Misericordioso".
- ✅ Revisão por contexto do bloco 1 da história principal (capítulos 00 a 12) e das ocultas 01 a 12, menos as falas de
  batalha dos capítulos 09 a 11 (etapa 5).

**Ferramentas e pacote:**

- ✅ `atualizar.py` com a mudança de capítulo das cenas (`mover_cenas`), gravação das cenas novas e extração das legendas dos
  vídeos (`legendas_video.py`, `legendas_desenhadas.py`).
- ✅ Lotes, QA e glossário comuns em `../common/`, progresso por arquivo e por tabela neste roadmap e verificação automática dos
  pull requests.
- ✅ Launcher: detecção da pasta do jogo, pacote pelo catálogo assinado (v1.0), restauração que não trava (v1.1), reaplicação
  (v1.2) e data da última atualização (v1.3).

## 5. Revisão por contexto da história, por capítulo — 🔄 em andamento, [muito alto] no total

Revisar capítulo por capítulo, na ordem da história, para ter o contexto contínuo: quem fala, quem é o Comandante na cena, a quem se refere cada frase. **Revisar um capítulo é revisar tudo o que ele mostra**: as cenas e as falas de batalha das fases dele (balões durante o combate, `textos/combate/fight.json`), que o `revisar.py capitulo` lista no fim.

- `revisar.py capitulos [prefixo]`: lista os capítulos com itens e marca `[x]` nos já revisados e `[~]` nos que só tiveram as cenas revisadas (faltam as falas de batalha).
- `revisar.py capitulo "<arquivo>"`: mostra os itens do capítulo com as falas vizinhas e as sugestões. A correção vai para `contexto/por_linha/<arquivo>` e entra com `lotes.py importar-por-linha`.
- **Resumos da história:** a cada capítulo revisado, grave um resumo em `contexto/resumos/<grupo>/<capítulo>.md`. O resumo tem:
  - o enredo por fase;
  - uma tabela de personagens com gênero, papel e voz;
  - notas de tradução.

  Leia os resumos dos capítulos anteriores antes de começar um bloco.
- ⬜ Falas de batalha dos capítulos já revisados no bloco 1: 09 Fallen Star (103), 10 Eternal Engine (152) e 11 Nona Ouroboros (39), marcados `[~]`. São traduções antigas, com espaços dentro das marcas e frases palavra por palavra. **[médio]**
- ⬜ Falas de batalha sem capítulo (cerca de 4,6 mil, `revisar.py batalha-sem-capitulo`): testes do editor, minijogos, tutoriais e modos; revisar por tabela depois dos capítulos. **[alto]**
- ⬜ Revisar as 3.275 correções de agentes em `contexto/por_linha_parcial/` (a–f) e importá-las com `lotes.py importar-por-linha`. **[alto]**
- Ordem sugerida (um agente por bloco de capítulos):

| Bloco | Sinalizados | Sugestões | Consumo | Estado |
|---|---:|---:|---|---|
| 01 História principal e 02 História oculta (divididas abaixo) | 843 | 919 | muito alto | 🔄 bloco 1 de 12 feito |
| Afinidade | 544 | 718 | muito alto | ⬜ |
| 12 Eventos festivos | 448 | 492 | muito alto | ⬜ |
| 03 Floating Record | 429 | 427 | muito alto | ⬜ |
| 11 Eventos | 347 | 425 | muito alto | ⬜ |
| 07 Interlúdios | 105 | 0 | médio | ⬜ |
| 17 Multiversal Chronicles | 83 | 40 | médio | ⬜ |
| Demais grupos (extras e extras ocultas, colaborações, outros) | 221 | 251 | muito alto | ⬜ |

As histórias ocultas acompanham a história a que pertencem: as da `02 Historia oculta` entram na tabela 5.1, logo depois do capítulo principal de mesmo nome, e as da `06 Extra oculta` (EX01 a EX05) se revisam logo depois da história extra de mesmo código, na `05 Historia extra`.

Os grupos **muito alto** devem ser divididos em blocos de capítulos, como a história principal abaixo.

### 5.1 História principal e histórias ocultas, por capítulo

Arquivos em `textos/historia/01 Historia principal/` e `textos/historia/02 Historia oculta/`. Os blocos seguem a ordem da história; um agente por bloco, um capítulo por vez. Cada capítulo principal que tem história oculta é seguido dela: revise o capítulo principal, depois a oculta de mesmo nome (ex.: `01 Graffiti Art` e, em seguida, a oculta `01 Graffiti Art`), com o resumo do capítulo principal já escrito. As ocultas 17 e 18 pertencem aos capítulos principais 42 e 43; o capítulo 13 não tem oculta.

| Bloco | Capítulos principais | Histórias ocultas | Sinalizados (principal + oculta) | Sugestões (principal + oculta) | Consumo | Estado |
|---|---|---|---:|---:|---|---|
| 1 | 00 Prologue a 12 Kowloong Metropolis | 01 a 12 (1.502 textos) | 23 + 10 | 12 + 19 | pouco + médio | ✅ principal: 24 falas corrigidas, resumos em `contexto/resumos/01 Historia principal/`; ✅ ocultas: 817 textos corrigidos (falas, narração e rótulos), resumos em `contexto/resumos/02 Historia oculta/`; ⬜ falas de batalha dos capítulos 09 a 11 (294) |
| 2 | 13 Fake Ascension a 16 Evernight Beat | 14 a 16 (3.572 textos) | 58 + 16 | 105 + 23 | médio + alto | ⬜ |
| 3 | 17 The Surviving Lucem a 21 Spiral of Chronos | — | 40 | 23 | pouco | ⬜ |
| 4 | 22 Renaissance du Fantastique a 24 Chaos Unsnarled | — | 80 | 90 | médio | ⬜ |
| 5 | 25 Everglowing Justice a 28 Polaris Bond | — | 93 | 16 | médio | ⬜ |
| 6 | 29 Source Beacon a 31 Shaper's Ripples | — | 86 | 56 | médio | ⬜ |
| 7 | 32 To the Galaxies a 34 Dream till the Timeless End | — | 88 | 84 | médio | ⬜ |
| 8 | 35 Echoes Adrift a 38 Sightline Breach | — | 84 | 70 | médio | ⬜ |
| 9 | 39 Withering Crown a 41 Homecoming Voyage | — | 113 | 100 | alto | ⬜ |
| 10 | 42 Steering By Light | 17 Steering By Light (786 textos) | 48 + 6 | 87 + 13 | médio | ⬜ |
| 11 | 43 Anchored in Faith | 18 Anchored in Faith (535 textos) | 49 + 3 | 125 + 8 | médio | ⬜ |
| 12 | 44 A Comet's Afterglow | — | 46 | 88 | médio | ⬜ |

- Comando de cada capítulo: `python extrator/revisar.py capitulo "historia/01 Historia principal/<arquivo>"` e, para a oculta, `python extrator/revisar.py capitulo "historia/02 Historia oculta/<arquivo>"`. Andamento: `revisar.py capitulos "historia/01"` e `revisar.py capitulos "historia/02"`.
- As ocultas sem nenhum item sinalizado (01, 03 a 06, 08, 09 e 11) também se leem inteiras: a varredura não pega tudo.
- Resumo de cada oculta em `contexto/resumos/02 Historia oculta/<capítulo>.md`, no mesmo formato, citando o capítulo principal a que ela pertence.
- Leia o capítulo inteiro (não só os itens sinalizados), escreva o resumo e só então corrija. No bloco 1, isso achou erros que a varredura não pegou: Comandante com gênero na narração, "corrupto" por Corrompido, "estrutura" por frame, "força tarefa".
- Os capítulos com mais itens (13, 22, 31, 40 a 44) concentram as sugestões dos agentes: confira-as com cuidado antes de aceitar.
- Importe ao fim de cada bloco, para que a varredura do bloco seguinte já parta do texto corrigido.
- Bloco 5: a narração em 2ª pessoa do cap. 28 (Polaris Bond, cenas `moviezx04230*`) trata o Comandante no masculino ("o deixa", "encostado", "muito bom"). Reescreva na forma neutra.

### 5.2 Instruções

- Instruções para os agentes: seção 11 do `TRANSLATION_GUIDE.md`.
- Ao fim de cada bloco:
  - importe as correções;
  - rode `varredura.py` de novo;
  - confira se os padrões repetidos pedem uma correção em massa. **[pouco]**

## 6. Legendas dos vídeos (`textos/legendas/`) — 🔄 em andamento, [alto]

97 dos 485 vídeos da `VideoConfig` têm legenda transcrita em PT (83 desde a v1.0; 14 vindas do PGR Localizer, do colaborador DridTy, na issue #18). As legendas que o jogo já traz em inglês, gravadas no vídeo ou desenhadas na imagem, também estão traduzidas (351 falas em `textos/videos/`, v1.8.4). As legendas ficam fora dos lotes e da % do progresso; o formato e o `Id` certo estão em "Vídeos e legendas" no `AGENTS.md`.

O jogo não tem o texto das falas dos vídeos: uma legenda nova exige **transcrever o áudio** (ou o inglês gravado na imagem) com os tempos, traduzir e conferir no jogo. Por isso é trabalho de quem joga, não dos lotes. A auditoria de dezembro de 2026 (títulos da `VideoConfig`, sem assistir aos vídeos) separou os 388 vídeos sem legenda: a maioria é de habilidades, finalizações, telas de login e abertura de fases, em geral sem fala. Os candidatos com mais chance de ter fala, para conferir primeiro:

- História e CGs de versão: `10071` (Lee: Hyperreal), `10072` (3º aniversário, Ayla), `10076` (Alpha: Crimson Weave, batalha entre as Lucias), `10082` (No. 21: Feral), `10104` (BLACK★ROCK SHOOTER), `10135` e `10136` (Hanying, fases 4 e 5), `10191` (Bianca: Light and Shadow), `10195` e `10196` (Liv divina, transições do chefe), `1017301` (Lilith, entrada do chefe).
- PVs e telas: `10153` e `1015301` (CG do banner da Alpha), `31000` (Relink), `10020` (fase da Vera no evento de verão).
- Mundo aberto (`bigworldvideoconfig`, 14 vídeos, 9 já com legenda) e concerto (`concertvideoconfig`, 1).

Para cada vídeo com fala: gravar `textos/legendas/<Id>.tsv`, pôr no `traducao/indice.json`, rodar `qa.py legendas`, testar no jogo e, com o vídeo conferido, tirar o `Id` da lista acima.

Antes de transcrever um vídeo, veja se ele já está em `textos/videos/` (`legendas.json` ou `desenhadas.json`): ali o jogo já traz a fala em inglês com os tempos.

## 7. Decisões de estilo pendentes (usuário) — ⬜ [mínimo]

- ⬜ "Iron Maiden" está traduzido como "Donzela de Ferro" nas falas e no rótulo; falta decidir se fica em inglês, como os
  outros nomes próprios.
- ⬜ Títulos compostos com nome ("Capitão Gunnar") foram mantidos traduzidos; falta confirmar.

---

<!-- mapa:inicio (gerado por lotes.py estado; não edite à mão) -->
# Mapa por arquivo

Gerado por `python extrator/lotes.py estado` em 2026-12-24; não edite à mão. Cada área com pendências lista os arquivos que faltam, os maiores primeiro: ✅ completo · 🔄 parcial (com a % traduzida) · ⬜ não iniciado. "Pendentes" conta textos sem PT. As áreas completas só aparecem na tabela de [Progresso](#progresso).

Pendentes incluem marcadores e nomes que talvez fiquem em inglês; a memória dos lotes marca esses como "manter". Para traduzir um arquivo ou tabela: `python extrator/lotes.py novo <qtd> <arquivo>`.

✅ Todos os 1310 arquivos completos.
<!-- mapa:fim -->
