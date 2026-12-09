# Roadmap — tradução PT-BR de Punishing: Gray Raven

Etapas em ordem de prioridade. Comandos e detalhes em `AGENTS.md`; regras de estilo em `TRANSLATION_GUIDE.md`.

O roadmap tem duas partes, numeradas em sequência:

- **Tarefas contínuas (1 a 4):** se repetem a cada atualização do jogo ou a cada revisão e nunca "acabam".
- **Tarefas completáveis (5 a 9):** têm fim; as concluídas vêm primeiro.

Etiquetas: ✅ feito · 🔄 em andamento · ⬜ não iniciado.

<!-- estado:inicio (gerado por lotes.py estado; não edite à mão) -->
## Progresso

Atualizado em 2026-12-09 por `python extrator/lotes.py estado`. Mapa por arquivo, com as etiquetas ✅ 🔄 ⬜, em [`STATUS.md`](STATUS.md).

**86,8% traduzido**: 774.659 de 892.469 textos (117.810 pendentes). Arquivos: 1201 de 1307 completos; faltam 106 (62 🔄 parciais e 44 ⬜ não iniciados).

| Área | % | Textos traduzidos | Pendentes | Arquivos ✅ / 🔄 / ⬜ | Arquivos faltando |
|---|---:|---:|---:|---:|---:|
| arquivo | 66,8% | 9.049 / 13.552 | 4.503 | 0 / 1 / 0 | 1 |
| combate | 84,2% | 22.542 / 26.765 | 4.223 | 0 / 1 / 0 | 1 |
| historia/01 Historia principal | 100,0% | 147.231 / 147.231 | 0 | 45 / 0 / 0 | 0 |
| historia/02 Historia oculta | 100,0% | 6.395 / 6.395 | 0 | 17 / 0 / 0 | 0 |
| historia/03 Floating Record | 100,0% | 68.678 / 68.678 | 0 | 17 / 0 / 0 | 0 |
| historia/04 Arcade Anima | 100,0% | 5.878 / 5.878 | 0 | 6 / 0 / 0 | 0 |
| historia/05 Historia extra | 100,0% | 11.453 / 11.453 | 0 | 6 / 0 / 0 | 0 |
| historia/06 Extra oculta | 100,0% | 4.736 / 4.736 | 0 | 5 / 0 / 0 | 0 |
| historia/07 Interludios | 100,0% | 17.705 / 17.705 | 0 | 31 / 0 / 0 | 0 |
| historia/09 Golden Vortex | 100,0% | 1.441 / 1.441 | 0 | 4 / 0 / 0 | 0 |
| historia/10 Border Pact | 100,0% | 1.712 / 1.712 | 0 | 8 / 0 / 0 | 0 |
| historia/11 Eventos | 100,0% | 29.859 / 29.859 | 0 | 36 / 0 / 0 | 0 |
| historia/12 Eventos festivos | 100,0% | 34.528 / 34.528 | 0 | 34 / 0 / 0 | 0 |
| historia/13 Adaptation Fitting | 100,0% | 715 / 715 | 0 | 2 / 0 / 0 | 0 |
| historia/14 Colaboracoes | 100,0% | 7.232 / 7.232 | 0 | 4 / 0 / 0 | 0 |
| historia/15 Interpretacao alternativa | 100,0% | 3.949 / 3.949 | 0 | 4 / 0 / 0 | 0 |
| historia/16 Palette Clash | 100,0% | 1.885 / 1.885 | 0 | 5 / 0 / 0 | 0 |
| historia/17 Multiversal Chronicles | 100,0% | 16.191 / 16.191 | 0 | 2 / 0 / 0 | 0 |
| historia/Afinidade | 100,0% | 56.554 / 56.554 | 0 | 135 / 0 / 0 | 0 |
| historia/Outras | 100,0% | 4.072 / 4.072 | 0 | 16 / 0 / 0 | 0 |
| historia/Sem capitulo | 100,0% | 3.762 / 3.762 | 0 | 8 / 0 / 0 | 0 |
| historia/resumos.json | 70,0% | 4.541 / 6.487 | 1.946 | 0 / 1 / 0 | 1 |
| interface | 100,0% | 14.356 / 14.356 | 0 | 7 / 0 / 0 | 0 |
| interface/telas | 100,0% | 48.778 / 48.778 | 0 | 804 / 0 / 0 | 0 |
| itens | 90,8% | 27.207 / 29.959 | 2.752 | 0 / 11 / 0 | 11 |
| missoes | 78,9% | 80.764 / 102.406 | 21.642 | 1 / 7 / 0 | 7 |
| modos | 25,5% | 22.413 / 87.936 | 65.523 | 0 / 32 / 44 | 76 |
| personagens | 84,0% | 79.270 / 94.393 | 15.123 | 3 / 7 / 0 | 7 |
| tutoriais | 95,2% | 41.763 / 43.861 | 2.098 | 1 / 2 / 0 | 2 |
<!-- estado:fim -->

## Consumo de tokens

Cada etapa tem uma etiqueta com o consumo estimado de tokens de IA:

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

## 1. Acompanhar o jogo (sempre que houver atualização) — [pouco]

O PGR recebe atualizações de recursos sem mudar a versão (4.9.1). Quando o launcher acusar "Índice de recursos diferente":

1. `extrair_textos.py "<jogo>/PGR_Data/StreamingAssets" extracao --todos` (lê os originais do backup do launcher onde o jogo está traduzido). **[mínimo]**
2. `atualizar.py "<jogo>"` (diagnóstico) e depois `--gravar`. O script renova o EN, marca como pendente o que mudou, acrescenta textos novos e move para o arquivo certo as cenas cujo capítulo mudou de número ou de nome. **[mínimo]**
3. Traduzir o que ficou pendente (`lotes.py resumo`). Costuma ser **[pouco]**; um evento grande novo pode chegar a **[médio]**.
4. Publicar (etapa 4).

Última vez: ✅ dezembro de 2026 (Time Trace). Foram 3 cenas novas, 1 capítulo renumerado (044 → 045) e 1 evento renomeado.

## 2. QA contínuo — [mínimo] por etapa

O QA não é uma etapa separada: ele acompanha cada etapa que mexe em `textos/`.

- **Tradução por lotes (etapas 1 e 9):** `qa.py --lote L####` antes de `lotes.py importar`. Isso já faz parte do fluxo da seção 10 do `TRANSLATION_GUIDE.md`.
- **Revisão por contexto (etapa 8):** depois de importar cada bloco, rode `qa.py "historia/<grupo>/"` (prefixo em `textos/`) e corrija o que o QA apontar nas falas alteradas. A revisão também corrige o glossário, as variantes e o Comandante com gênero nas falas que lê.
- **Correções em massa (como as da etapa 5):** `qa.py` nos arquivos alterados.
- **Antes de cada teste no jogo (etapa 3):** `qa.py` em todo `textos/`, corrigindo pelo menos **tags e placeholders**, que podem quebrar a exibição ou travar uma tela. **[pouco]**
- Falso positivo conhecido: falas narradas entre `< >` (ex.: cap. 28 Polaris Bond) aparecem como "tags", mas são texto.

Última vez: ✅ dezembro de 2026, antes da v1.2 (textos de combate e itens). Desde então, o QA dos PT novos ou alterados também roda na verificação automática de cada pull request (`../common/verificar_pr.py`).

## 3. Testar no jogo (usuário) — [mínimo]

- Aplicar com o launcher e conferir:
  - ⬜ login sem travar;
  - ⬜ uma cena da história principal e uma de afinidade;
  - ⬜ menus e telas (equipamento, missões);
  - ⬜ descrição de item;
  - ⬜ um vídeo com legenda.
- Se travar, ver o log em `%USERPROFILE%\AppData\LocalLow\kurogame\PGR\log\`.

Já testado: ✅ aplicar e restaurar pelo launcher (dezembro de 2026). A conferência dentro do jogo ainda não foi relatada.

## 4. Publicar cada revisão — [mínimo]

- `aplicar.py --gravar` e registrar a mudança no `README.md`.
- `python ../launcher/release.py preparar pgr --versao <nova>`, `pacote pgr` e `publicar pgr`; commitar `catalogo.json` e `catalogo.sig` (`../AGENTS.md`, seção Release).
- Teste no jogo pelo usuário antes de publicar. `Atualizacoes.VersaoAtual` só muda em release oficial.

Última vez: ✅ v1.2 (dezembro de 2026, 98,8% dos textos), com o launcher v1.3.

---

# Tarefas completáveis

## Já concluídas

- ✅ Etapa 5 (correções em massa).
- ✅ Etapa 6 (decisões de estilo), menos as pendências anotadas nela.
- ✅ Etapa 7 (pendências pequenas): história, interface e telas sem pendências.
- ✅ Etapa 8, bloco 1 da história principal (capítulos 00 a 12), com resumos.
- ✅ Etapa 9.1 (tutoriais) e parte das habilidades e guias de personagem (v1.1).
- ✅ Etapas 9.2 e 9.3: combate e itens (v1.2).
- ✅ Adaptação do pacote à atualização de dezembro de 2026 (etapa 1) e `mover_cenas` em `atualizar.py`.
- ✅ Launcher multijogo com detecção automática da pasta do jogo (Steam e `libraryfolders.vdf`, registro de desinstalação, MuiCache e firewall, pastas comuns).
- ✅ Pacote baixado pelo launcher a partir de um catálogo assinado no GitHub (launcher v1.0).
- ✅ Restauração que não trava quando o jogo atualiza um arquivo (launcher v1.1) e reaplicação por cima de arquivos atualizados (launcher v1.2).
- ✅ QA de integridade em `../common/integridade.py` (acento corrompido, inglês misturado, marcas duplicadas e de enchimento) e sugestão automática de acentos (`lotes.py revisar --sugerir`).
- ✅ Mapa do progresso (`STATUS.md`, `lotes.py estado`).
- ✅ Data da última atualização da tradução na tela inicial e na do jogo (launcher v1.3).
- ✅ Motor comum dos lotes e do QA (`../common/lotes.py`, `../common/qa.py`), verificação automática dos pull requests e testes (`../tests/`).

## 5. Correções em massa já conhecidas — ✅ concluída

Feitas por script, com a IA conferindo só uma amostra:

- ✅ Rótulos de quem fala traduzidos por engano ("Célica", "Ana", "Rolando" etc.) voltaram ao nome original. Rótulos genéricos ("Criança C", "Soldado", "Guarda") continuam traduzidos. A lista revisada também corrigiu traduções quebradas ("Constructo UMA", "Leste Geral", "Porta Deus").
- ✅ Nomes próprios traduzidos na narração (Troiano, Berço, Discórdia, Ofélia e outros) voltaram ao original; "Sapo" (Froggie) e "José" (Jos) corrigidos em `modos/statussyncfight.json`.
- ✅ Verbo no singular com "o Vírus Punishing" (exceto quando há outro sujeito coordenado com "e").
- ✅ Yui (F) na tabela `FIXOS` de `varredura.py`; varredura refeita.
- ✅ Acentos corrompidos ("??", "?-lo", " ? " no lugar de "à"/"—") e marcas de cor de enchimento nos textos novos (dezembro de 2026).

## 6. Decisões de estilo (usuário) — ✅ concluída

- ✅ "o Escolhido" (título do Comandante no evento Begin Anew) fica como está.
- ✅ "The Merciful One" é sempre "o Misericordioso" (título no masculino; o pronome de Ishmael continua "ela"). Aplicado em todas as ocorrências.
- Pendentes (anotados nos resumos):
  - ⬜ "Iron Maiden" está traduzido como "Donzela de Ferro" nas falas e no rótulo; falta decidir se fica em inglês, como os outros nomes próprios. **[mínimo]**
  - ⬜ Títulos compostos com nome ("Capitão Gunnar") foram mantidos traduzidos; falta confirmar.

## 7. Pendências pequenas — ✅ concluída

História, interface e telas sem pendências (dezembro de 2026). Novas pendências dessas áreas, depois de uma atualização do jogo, entram pela etapa 1.

## 8. Revisão por contexto da história, por capítulo — 🔄 em andamento, [muito alto] no total

Revisar capítulo por capítulo, na ordem da história, para ter o contexto contínuo: quem fala, quem é o Comandante na cena, a quem se refere cada frase.

- `revisar.py capitulos [prefixo]`: lista os capítulos com itens e marca `[x]` nos já revisados.
- `revisar.py capitulo "<arquivo>"`: mostra os itens do capítulo com as falas vizinhas e as sugestões. A correção vai para `contexto/por_linha/<arquivo>` e entra com `lotes.py importar-por-linha`.
- **Resumos da história:** a cada capítulo revisado, grave um resumo em `contexto/resumos/<grupo>/<capítulo>.md`. O resumo tem:
  - o enredo por fase;
  - uma tabela de personagens com gênero, papel e voz;
  - notas de tradução.

  Leia os resumos dos capítulos anteriores antes de começar um bloco.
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

As histórias ocultas acompanham a história a que pertencem: as da `02 Historia oculta` entram na tabela 8.1, logo depois do capítulo principal de mesmo nome, e as da `06 Extra oculta` (EX01 a EX05) se revisam logo depois da história extra de mesmo código, na `05 Historia extra`.

Os grupos **muito alto** devem ser divididos em blocos de capítulos, como a história principal abaixo.

### 8.1 História principal e histórias ocultas, por capítulo

Arquivos em `textos/historia/01 Historia principal/` e `textos/historia/02 Historia oculta/`. Os blocos seguem a ordem da história; um agente por bloco, um capítulo por vez. Cada capítulo principal que tem história oculta é seguido dela: revise o capítulo principal, depois a oculta de mesmo nome (ex.: `01 Graffiti Art` e, em seguida, a oculta `01 Graffiti Art`), com o resumo do capítulo principal já escrito. As ocultas 17 e 18 pertencem aos capítulos principais 42 e 43; o capítulo 13 não tem oculta.

| Bloco | Capítulos principais | Histórias ocultas | Sinalizados (principal + oculta) | Sugestões (principal + oculta) | Consumo | Estado |
|---|---|---|---:|---:|---|---|
| 1 | 00 Prologue a 12 Kowloong Metropolis | 01 a 12 (1.502 textos) | 23 + 10 | 12 + 19 | pouco + médio | ✅ principal: 24 falas corrigidas, resumos em `contexto/resumos/01 Historia principal/`; ✅ ocultas: 818 textos corrigidos (falas, narração e rótulos), resumos em `contexto/resumos/02 Historia oculta/` |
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

### 8.2 Instruções

- Instruções para os agentes: seção 11 do `TRANSLATION_GUIDE.md`.
- Ao fim de cada bloco:
  - importe as correções;
  - rode `varredura.py` de novo;
  - confira se os padrões repetidos pedem uma correção em massa. **[pouco]**

## 9. Textos ainda em inglês — 🔄 em andamento, [muito alto]

Traduzir por lotes, com QA a cada lote (seção 10 do `TRANSLATION_GUIDE.md`), do mais visível ao menos visível. Divida em muitos lotes e sessões e use um modelo menor para os textos curtos e repetitivos. O que falta, por arquivo e por tabela, está em [`STATUS.md`](STATUS.md) (`lotes.py estado` atualiza; rode depois de cada importação).

Em dezembro de 2026, depois da v1.2, uma varredura da extração achou colunas com texto exibido que não estavam em `traducao/alvos.json`: descrições, lore, eventos e mensagens de tabelas que só tinham o nome extraído, e tabelas inteiras de modos de jogo. Elas entraram em `alvos.json` (1.885 tabelas, 2.651 colunas; ficaram de fora as colunas internas, como anotações, parâmetros e chaves, e as tabelas de comportamento e mapas do combate) e o `atualizar.py` acrescentou **109.135 textos** a `textos/`, com PT `null`. Parte pode ser de eventos antigos que não aparecem mais; o teste no jogo confirma.

1. ✅ Tutoriais, dicas de combate e itens (v1.1 e v1.2), menos os textos novos abaixo.
2. 🔄 Modos de jogo (`modos/`: 65.523 pendentes): roguelikes (`theatre3` a `theatre6`, `roguesim`, `biancatheatre`), minieventos (`miniactivity`), mundo aberto (`statussyncfight`, `bigworld`, `dlcworld`), dormitório e outros. **[muito alto]**
3. 🔄 Missões e fases (`missoes/`: 21.642 pendentes, quase todas em `fuben.json`: habilidades de chefes, descrições de fases e modos). **[muito alto]**
4. 🔄 Personagens (`personagens/`: 15.123 pendentes): habilidades (`characterskillupgradedetail`, `enhanceskillupgradedes`, `characterskillteach`), arquivos (`characterstrangenews`, `characterinformation`) e habilidades dos CUBs (`partnerskillinfo`). **[muito alto]**: textos longos e cheios de tags.
5. 🔄 Arquivo (`arquivo/archive.json`: 4.503 pendentes: lore de memórias, armas, CUBs, CGs e cartas). **[alto]**
6. 🔄 Combate (`combate/fight.json`: 4.223 pendentes, frases exibidas em combate e diálogos de fase). **[alto]**
7. 🔄 Itens (`itens/`: 2.752 pendentes, como o conteúdo das cartas favoritas em `mailcollectionbox`), tutoriais (2.098), resumos da história (1.946) e interface (648). **[alto]**
