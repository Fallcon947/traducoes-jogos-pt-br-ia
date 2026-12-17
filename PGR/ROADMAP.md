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

Atualizado em 2026-12-17 por `python extrator/lotes.py estado`. O que falta, arquivo por arquivo, no [mapa](#mapa-por-arquivo) no fim deste documento.

**87,5% traduzido**: 784.228 de 896.175 textos (111.947 pendentes). Arquivos: 1130 de 1306 completos; faltam 176 (131 🔄 parciais e 45 ⬜ não iniciados).

| Área | % | Textos traduzidos | Pendentes | Arquivos ✅ / 🔄 / ⬜ | Arquivos faltando |
|---|---:|---:|---:|---:|---:|
| arquivo | 99,3% | 13.552 / 13.643 | 91 | 0 / 1 / 0 | 1 |
| combate | 84,0% | 22.540 / 26.835 | 4.295 | 0 / 1 / 0 | 1 |
| historia/01 Historia principal | 99,9% | 147.227 / 147.231 | 4 | 44 / 1 / 0 | 1 |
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
| historia/14 Colaboracoes | 99,9% | 7.231 / 7.232 | 1 | 3 / 1 / 0 | 1 |
| historia/15 Interpretacao alternativa | 100,0% | 3.949 / 3.949 | 0 | 4 / 0 / 0 | 0 |
| historia/16 Palette Clash | 100,0% | 1.885 / 1.885 | 0 | 5 / 0 / 0 | 0 |
| historia/17 Multiversal Chronicles | 100,0% | 16.191 / 16.191 | 0 | 2 / 0 / 0 | 0 |
| historia/Afinidade | 100,0% | 56.554 / 56.554 | 0 | 135 / 0 / 0 | 0 |
| historia/Outras | 100,0% | 4.072 / 4.072 | 0 | 16 / 0 / 0 | 0 |
| historia/Sem capitulo | 100,0% | 3.762 / 3.762 | 0 | 8 / 0 / 0 | 0 |
| historia/resumos.json | 99,0% | 6.483 / 6.549 | 66 | 0 / 1 / 0 | 1 |
| interface | 96,8% | 14.209 / 14.680 | 471 | 2 / 5 / 0 | 5 |
| interface/telas | 98,5% | 47.886 / 48.593 | 707 | 741 / 61 / 1 | 62 |
| itens | 98,5% | 29.824 / 30.278 | 454 | 1 / 10 / 0 | 10 |
| missoes | 78,1% | 80.585 / 103.119 | 22.534 | 0 / 8 / 0 | 8 |
| modos | 25,0% | 22.246 / 88.894 | 66.648 | 0 / 32 / 44 | 76 |
| personagens | 82,8% | 79.160 / 95.551 | 16.391 | 3 / 7 / 0 | 7 |
| tutoriais | 99,4% | 43.772 / 44.057 | 285 | 0 / 3 / 0 | 3 |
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

## 4. Publicar cada versão — [mínimo]

- `aplicar.py --gravar` e registrar a mudança no `README.md`.
- `python ../launcher/release.py preparar pgr --versao <nova>`, `pacote pgr` e `publicar pgr`; commitar `catalogo.json` e `catalogo.sig` (`../AGENTS.md`, seção Release).
- Teste no jogo pelo usuário antes de publicar. `Atualizacoes.VersaoAtual` só muda em release oficial.

Última vez: ✅ v1.7 (dezembro de 2026: resumos das cenas, termos e créditos dos vídeos; `historia/resumos.json` concluído).

---

# Tarefas completáveis

Têm fim; as concluídas vêm primeiro.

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
- ✅ Progresso por arquivo e por tabela neste roadmap (`lotes.py estado`).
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

<!-- etapa: historia/ interface/ !historia/resumos.json -->**Progresso:** 99,8% (486.066 de 487.249 textos); 1.183 pendentes em 69 de 1195 arquivo(s).<!-- /etapa -->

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
| 1 | 00 Prologue a 12 Kowloong Metropolis | 01 a 12 (1.502 textos) | 23 + 10 | 12 + 19 | pouco + médio | ✅ principal: 24 falas corrigidas, resumos em `contexto/resumos/01 Historia principal/`; ✅ ocultas: 817 textos corrigidos (falas, narração e rótulos), resumos em `contexto/resumos/02 Historia oculta/` |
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

<!-- etapa: arquivo/ combate/ historia/resumos.json itens/ missoes/ modos/ personagens/ tutoriais/ -->**Progresso:** 72,9% (298.162 de 408.926 textos); 110.764 pendentes em 107 de 111 arquivo(s).<!-- /etapa -->

Traduzir por lotes, com QA a cada lote (seção 10 do `TRANSLATION_GUIDE.md`), do mais visível ao menos visível. Divida em muitos lotes e sessões e use um modelo menor para os textos curtos e repetitivos. O que falta, por arquivo e por tabela, está no [Mapa por arquivo](#mapa-por-arquivo), no fim deste documento (`lotes.py estado` atualiza; rode depois de cada importação).

Em dezembro de 2026, depois da v1.2, uma varredura da extração achou colunas com texto exibido que não estavam em `traducao/alvos.json`: descrições, lore, eventos e mensagens de tabelas que só tinham o nome extraído, e tabelas inteiras de modos de jogo. Elas entraram em `alvos.json` (1.885 tabelas, 2.651 colunas; ficaram de fora as colunas internas, como anotações, parâmetros e chaves, e as tabelas de comportamento e mapas do combate) e o `atualizar.py` acrescentou **109.135 textos** a `textos/`, com PT `null`. Parte pode ser de eventos antigos que não aparecem mais; o teste no jogo confirma.

1. ✅ Tutoriais, dicas de combate e itens (v1.1 e v1.2), menos os textos novos abaixo.
2. 🔄 Modos de jogo (`modos/`): roguelikes (`theatre3` a `theatre6`, `roguesim`, `biancatheatre`), minieventos (`miniactivity`), mundo aberto (`statussyncfight`, `bigworld`, `dlcworld`), dormitório e outros. **[muito alto]**
   <!-- etapa: modos/ -->**Progresso:** 25,0% (22.246 de 88.894 textos); 66.648 pendentes em 76 de 76 arquivo(s).<!-- /etapa -->
3. 🔄 Missões e fases (`missoes/`, quase todas em `fuben.json`: habilidades de chefes, descrições de fases e modos). **[muito alto]**
   <!-- etapa: missoes/ -->**Progresso:** 78,1% (80.585 de 103.119 textos); 22.534 pendentes em 8 de 8 arquivo(s).<!-- /etapa -->
4. 🔄 Personagens (`personagens/`): habilidades (`characterskillupgradedetail`, `enhanceskillupgradedes`, `characterskillteach`), arquivos (`characterstrangenews`, `characterinformation`) e habilidades dos CUBs (`partnerskillinfo`). **[muito alto]**: textos longos e cheios de tags.
   <!-- etapa: personagens/ -->**Progresso:** 82,8% (79.160 de 95.551 textos); 16.391 pendentes em 7 de 10 arquivo(s).<!-- /etapa -->
5. 🔄 Arquivo (`arquivo/archive.json`: lore de memórias, armas, CUBs, CGs e cartas). **[alto]**
   <!-- etapa: arquivo/ -->**Progresso:** 99,3% (13.552 de 13.643 textos); 91 pendentes em 1 de 1 arquivo(s).<!-- /etapa -->
6. 🔄 Combate (`combate/fight.json`: frases exibidas em combate e diálogos de fase). **[alto]**
   <!-- etapa: combate/ -->**Progresso:** 84,0% (22.540 de 26.835 textos); 4.295 pendentes em 1 de 1 arquivo(s).<!-- /etapa -->
7. 🔄 Itens (`itens/`, como o conteúdo das cartas favoritas em `mailcollectionbox`), tutoriais e resumos da história. **[alto]**
   - `itens/`: <!-- etapa: itens/ -->**Progresso:** 98,5% (29.824 de 30.278 textos); 454 pendentes em 10 de 11 arquivo(s).<!-- /etapa -->
   - `tutoriais/`: <!-- etapa: tutoriais/ -->**Progresso:** 99,4% (43.772 de 44.057 textos); 285 pendentes em 3 de 3 arquivo(s).<!-- /etapa -->
   - `historia/resumos.json`: <!-- etapa: historia/resumos.json -->**Progresso:** 99,0% (6.483 de 6.549 textos); 66 pendentes em 1 de 1 arquivo(s).<!-- /etapa -->

## 10. Legendas dos vídeos (`textos/legendas/`) — 🔄 em andamento, [alto]

97 dos 485 vídeos da `VideoConfig` têm legenda em PT (83 desde a v1.0; 14 vindas do PGR Localizer, do colaborador DridTy, na issue #18). As legendas ficam fora dos lotes e da % do progresso; o formato e o `Id` certo estão em "Vídeos e legendas" no `AGENTS.md`.

O jogo não tem o texto das falas dos vídeos: uma legenda nova exige **transcrever o áudio** (ou o inglês gravado na imagem) com os tempos, traduzir e conferir no jogo. Por isso é trabalho de quem joga, não dos lotes. A auditoria de dezembro de 2026 (títulos da `VideoConfig`, sem assistir aos vídeos) separou os 388 vídeos sem legenda: a maioria é de habilidades, finalizações, telas de login e abertura de fases, em geral sem fala. Os candidatos com mais chance de ter fala, para conferir primeiro:

- História e CGs de versão: `10065` e `10066` (Bambinata), `10071` (Lee: Hyperreal), `10072` (3º aniversário, Ayla), `10076` (Alpha: Crimson Weave, batalha entre as Lucias), `10082` (No. 21: Feral), `10104` (BLACK★ROCK SHOOTER), `10117` (Qu), `10128` (Luna), `10135` e `10136` (Hanying, fases 4 e 5), `10191` (Bianca: Light and Shadow), `10195` e `10196` (Liv divina, transições do chefe), `1017301` (Lilith, entrada do chefe).
- PVs e telas: `20004` (PV do roguelike 5), `20009` (PV da Árvore da Vida, v4.5), `20011` (PV do roguelike 6), `10153` e `1015301` (CG do banner da Alpha), `31000` (Relink), `10020` (fase da Vera no evento de verão).
- Mundo aberto (`bigworldvideoconfig`, 14 vídeos) e concerto (`concertvideoconfig`, 1).

Para cada vídeo com fala: gravar `textos/legendas/<Id>.tsv`, pôr no `traducao/indice.json`, rodar `qa.py legendas`, testar no jogo e, com o vídeo conferido, tirar o `Id` da lista acima.

---

<!-- mapa:inicio (gerado por lotes.py estado; não edite à mão) -->
# Mapa por arquivo

Gerado por `python extrator/lotes.py estado` em 2026-12-17; não edite à mão. Cada área com pendências lista os arquivos que faltam, os maiores primeiro: ✅ completo · 🔄 parcial (com a % traduzida) · ⬜ não iniciado. "Pendentes" conta textos sem PT. As áreas completas só aparecem na tabela de [Progresso](#progresso).

Pendentes incluem marcadores e nomes que talvez fiquem em inglês; a memória dos lotes marca esses como "manter". Para traduzir um arquivo ou tabela: `python extrator/lotes.py novo <qtd> <arquivo>`.

## arquivo

99,3% traduzido · 91 pendentes · 1 arquivo(s) faltando (1 🔄, 0 ⬜) e 0 ✅ completo(s).

| | Arquivo | % | Pendentes | Total |
|---|---|---:|---:|---:|
| 🔄 | `arquivo/archive.json` | 99,3% | 91 | 13.643 |

<details><summary><code>arquivo/archive.json</code>: 10 tabela(s) com pendências</summary>

| | Tabela | % | Pendentes | Total |
|---|---|---:|---:|---:|
| 🔄 | `cgdetail.tab.bytes` | 97,6% | 46 | 1.953 |
| 🔄 | `tag.tab.bytes` | 95,9% | 15 | 368 |
| 🔄 | `weaponsetting.tab.bytes` | 99,4% | 6 | 1.004 |
| 🔄 | `archivemonsterinner.tab.bytes` | 97,7% | 5 | 219 |
| 🔄 | `partnersetting.tab.bytes` | 98,2% | 5 | 285 |
| 🔄 | `archivecomicchapter.tab.bytes` | 92,0% | 4 | 50 |
| 🔄 | `awarenesssetting.tab.bytes` | 99,1% | 4 | 442 |
| 🔄 | `archivecomicgroup.tab.bytes` | 88,5% | 3 | 26 |
| 🔄 | `archiveweapongroup.tab.bytes` | 98,9% | 2 | 187 |
| 🔄 | `archiveawarenessgroup.tab.bytes` | 92,9% | 1 | 14 |

</details>

## combate

84,0% traduzido · 4.295 pendentes · 1 arquivo(s) faltando (1 🔄, 0 ⬜) e 0 ✅ completo(s).

| | Arquivo | % | Pendentes | Total |
|---|---|---:|---:|---:|
| 🔄 | `combate/fight.json` | 84,0% | 4.295 | 26.835 |

<details><summary><code>combate/fight.json</code>: 26 tabela(s) com pendências</summary>

| | Tabela | % | Pendentes | Total |
|---|---|---:|---:|---:|
| ⬜ | `words.tab.bytes` | 0,0% | 1.417 | 1.417 |
| 🔄 | `npcaffix.tab.bytes` | 4,6% | 1.092 | 1.145 |
| ⬜ | `fightmovietalkactor.tab.bytes` | 0,0% | 1.080 | 1.080 |
| ⬜ | `npccv.tab.bytes` | 0,0% | 193 | 193 |
| ⬜ | `mappintemplate.tab.bytes` | 0,0% | 64 | 64 |
| 🔄 | `movietalk000024.tab.bytes` | 49,2% | 63 | 124 |
| ⬜ | `capturev217npcaction.tab.bytes` | 0,0% | 50 | 50 |
| ⬜ | `staticmappin.tab.bytes` | 0,0% | 43 | 43 |
| 🔄 | `movietalk000009.tab.bytes` | 43,2% | 42 | 74 |
| 🔄 | `fightrollchar.tab.bytes` | 11,1% | 40 | 45 |
| ⬜ | `mainlineeventboardclue.tab.bytes` | 0,0% | 40 | 40 |
| ⬜ | `customuisize.tab.bytes` | 0,0% | 35 | 35 |
| 🔄 | `fighttips.tab.bytes` | 99,6% | 35 | 9.819 |
| ⬜ | `capturev217sticker.tab.bytes` | 0,0% | 25 | 25 |
| ⬜ | `metafolderfilesystem.tab.bytes` | 0,0% | 15 | 15 |
| ⬜ | `bufftips.tab.bytes` | 0,0% | 12 | 12 |
| ⬜ | `fightconfig.tab.bytes` | 0,0% | 12 | 12 |
| ⬜ | `metafoldergametext.tab.bytes` | 0,0% | 9 | 9 |
| ⬜ | `customui.tab.bytes` | 0,0% | 6 | 6 |
| ⬜ | `mainlineeventboardconnect.tab.bytes` | 0,0% | 6 | 6 |
| ⬜ | `metafoldergameinstance.tab.bytes` | 0,0% | 6 | 6 |
| ⬜ | `strongpointdata.tab.bytes` | 0,0% | 4 | 4 |
| ⬜ | `mainlineeventboard.tab.bytes` | 0,0% | 2 | 2 |
| 🔄 | `movietalk000022.tab.bytes` | 98,6% | 2 | 147 |
| ⬜ | `ctscene05301track0.tab.bytes` | 0,0% | 1 | 1 |
| ⬜ | `ctscene05301track1.tab.bytes` | 0,0% | 1 | 1 |

</details>

## historia/01 Historia principal

99,9% traduzido · 4 pendentes · 1 arquivo(s) faltando (1 🔄, 0 ⬜) e 44 ✅ completo(s).

| | Arquivo | % | Pendentes | Total |
|---|---|---:|---:|---:|
| 🔄 | `historia/01 Historia principal/002 01 Graffiti Art.json` | 99,2% | 4 | 482 |

<details><summary><code>historia/01 Historia principal/002 01 Graffiti Art.json</code>: 1 tabela(s) com pendências</summary>

| | Tabela | % | Pendentes | Total |
|---|---|---:|---:|---:|
| 🔄 | `moviezx00101ba.tab.bytes` | 93,9% | 4 | 66 |

</details>

## historia/14 Colaboracoes

99,9% traduzido · 1 pendentes · 1 arquivo(s) faltando (1 🔄, 0 ⬜) e 3 ✅ completo(s).

| | Arquivo | % | Pendentes | Total |
|---|---|---:|---:|---:|
| 🔄 | `historia/14 Colaboracoes/004 Dream of Stagnant Cycle.json` | 99,9% | 1 | 1.365 |

<details><summary><code>historia/14 Colaboracoes/004 Dream of Stagnant Cycle.json</code>: 1 tabela(s) com pendências</summary>

| | Tabela | % | Pendentes | Total |
|---|---|---:|---:|---:|
| 🔄 | `moviezx07002ba.tab.bytes` | 99,5% | 1 | 186 |

</details>

## historia/resumos.json

99,0% traduzido · 66 pendentes · 1 arquivo(s) faltando (1 🔄, 0 ⬜) e 0 ✅ completo(s).

| | Arquivo | % | Pendentes | Total |
|---|---|---:|---:|---:|
| 🔄 | `historia/resumos.json` | 99,0% | 66 | 6.549 |

<details><summary><code>historia/resumos.json</code>: 3 tabela(s) com pendências</summary>

| | Tabela | % | Pendentes | Total |
|---|---|---:|---:|---:|
| 🔄 | `movieskipsummary.tab.bytes` | 93,9% | 62 | 1.022 |
| 🔄 | `movieactor.tab.bytes` | 99,9% | 2 | 4.629 |
| 🔄 | `moviekeyword.tab.bytes` | 97,7% | 2 | 88 |

</details>

## interface

96,8% traduzido · 471 pendentes · 5 arquivo(s) faltando (5 🔄, 0 ⬜) e 2 ✅ completo(s).

| | Arquivo | % | Pendentes | Total |
|---|---|---:|---:|---:|
| 🔄 | `interface/text.json` | 96,7% | 430 | 12.855 |
| 🔄 | `interface/chat.json` | 98,7% | 13 | 993 |
| 🔄 | `interface/keyset.json` | 96,9% | 12 | 390 |
| 🔄 | `interface/photomode.json` | 88,4% | 10 | 86 |
| 🔄 | `interface/subpackage.json` | 92,8% | 6 | 83 |

<details><summary><code>interface/text.json</code>: 3 tabela(s) com pendências</summary>

| | Tabela | % | Pendentes | Total |
|---|---|---:|---:|---:|
| 🔄 | `codetext.tab.bytes` | 96,3% | 242 | 6.627 |
| 🔄 | `text.tab.bytes` | 97,0% | 187 | 6.174 |
| 🔄 | `luatext.tab.bytes` | 97,6% | 1 | 41 |

</details>

<details><summary><code>interface/chat.json</code>: 2 tabela(s) com pendências</summary>

| | Tabela | % | Pendentes | Total |
|---|---|---:|---:|---:|
| 🔄 | `emoji.tab.bytes` | 99,0% | 9 | 887 |
| 🔄 | `chatboard.tab.bytes` | 92,3% | 4 | 52 |

</details>

<details><summary><code>interface/keyset.json</code>: 1 tabela(s) com pendências</summary>

| | Tabela | % | Pendentes | Total |
|---|---|---:|---:|---:|
| 🔄 | `controllermap.tab.bytes` | 94,9% | 12 | 234 |

</details>

<details><summary><code>interface/photomode.json</code>: 1 tabela(s) com pendências</summary>

| | Tabela | % | Pendentes | Total |
|---|---|---:|---:|---:|
| 🔄 | `background.tab.bytes` | 88,0% | 10 | 83 |

</details>

<details><summary><code>interface/subpackage.json</code>: 2 tabela(s) com pendências</summary>

| | Tabela | % | Pendentes | Total |
|---|---|---:|---:|---:|
| 🔄 | `subpackage.tab.bytes` | 77,8% | 4 | 18 |
| 🔄 | `uidownloadpreviewcontrol.tab.bytes` | 75,0% | 2 | 8 |

</details>

## interface/telas

98,5% traduzido · 707 pendentes · 62 arquivo(s) faltando (61 🔄, 1 ⬜) e 741 ✅ completo(s).

| | Arquivo | % | Pendentes | Total |
|---|---|---:|---:|---:|
| ⬜ | `interface/telas/uisigncard.json` | 0,0% | 18 | 18 |
| 🔄 | `interface/telas/uirace.json` | 69,4% | 120 | 392 |
| 🔄 | `interface/telas/fxui.json` | 98,8% | 73 | 5.933 |
| 🔄 | `interface/telas/uiplayerpersonalizedsetting.json` | 74,5% | 39 | 153 |
| 🔄 | `interface/telas/sign.json` | 83,6% | 35 | 213 |
| 🔄 | `interface/telas/uiwheelchairmanual.json` | 79,1% | 34 | 163 |
| 🔄 | `interface/telas/uishop.json` | 92,4% | 31 | 409 |
| 🔄 | `interface/telas/uitask.json` | 84,7% | 31 | 202 |
| 🔄 | `interface/telas/uifashionsuit.json` | 92,4% | 27 | 354 |
| 🔄 | `interface/telas/uiskytower.json` | 95,0% | 25 | 505 |
| 🔄 | `interface/telas/uiscenesettingmain.json` | 81,0% | 22 | 116 |
| 🔄 | `interface/telas/drawshow.json` | 54,3% | 21 | 46 |
| 🔄 | `interface/telas/uirestaurant.json` | 92,0% | 20 | 251 |
| 🔄 | `interface/telas/uipurchaseprefab.json` | 94,7% | 17 | 323 |
| 🔄 | `interface/telas/bigworld.json` | 99,4% | 14 | 2.276 |
| 🔄 | `interface/telas/uiscenesettingobtain.json` | 74,5% | 13 | 51 |
| 🔄 | `interface/telas/uistagememory.json` | 83,1% | 12 | 71 |
| 🔄 | `interface/telas/set.json` | 98,1% | 11 | 572 |
| 🔄 | `interface/telas/uibountychallenge.json` | 86,7% | 11 | 83 |
| 🔄 | `interface/telas/uifightdlc.json` | 93,2% | 9 | 133 |
| 🔄 | `interface/telas/uipacman2.json` | 90,4% | 9 | 94 |
| 🔄 | `interface/telas/uimainline2chapter.json` | 81,8% | 6 | 33 |
| 🔄 | `interface/telas/uipurchase.json` | 98,6% | 6 | 440 |
| 🔄 | `interface/telas/uiregression4activity.json` | 92,7% | 6 | 82 |
| 🔄 | `interface/telas/uitheatre5.json` | 99,3% | 6 | 918 |
| 🔄 | `interface/telas/uicharacterattributedetail.json` | 93,7% | 5 | 79 |
| 🔄 | `interface/telas/uichatservemain.json` | 95,8% | 5 | 120 |
| 🔄 | `interface/telas/uiregression4autowindow.json` | 84,4% | 5 | 32 |
| 🔄 | `interface/telas/uiassigndeploy.json` | 94,5% | 4 | 73 |
| 🔄 | `interface/telas/uiassignroomcharacter.json` | 96,9% | 4 | 130 |
| 🔄 | `interface/telas/uiexhibition.json` | 93,4% | 4 | 61 |
| 🔄 | `interface/telas/uifavorabilitylineroomcharactermainselect.json` | 76,5% | 4 | 17 |
| 🔄 | `interface/telas/uimainline2detailbattle.json` | 84,0% | 4 | 25 |
| 🔄 | `interface/telas/uiplotexhibition.json` | 94,2% | 4 | 69 |
| 🔄 | `interface/telas/uisocial.json` | 96,9% | 4 | 128 |
| 🔄 | `interface/telas/uiwelfare.json` | 97,8% | 4 | 183 |
| 🔄 | `interface/telas/uicharacterfile.json` | 99,6% | 3 | 807 |
| 🔄 | `interface/telas/uidownload.json` | 98,4% | 3 | 190 |
| 🔄 | `interface/telas/uiregression.json` | 98,5% | 3 | 198 |
| 🔄 | `interface/telas/character.json` | 99,6% | 2 | 453 |
| 🔄 | `interface/telas/drawcollaboration.json` | 99,8% | 2 | 891 |
| 🔄 | `interface/telas/uibfrtdeploy.json` | 97,6% | 2 | 84 |
| 🔄 | `interface/telas/uiequip.json` | 99,9% | 2 | 2.267 |
| 🔄 | `interface/telas/uifurniture.json` | 99,6% | 2 | 518 |
| 🔄 | `interface/telas/uigachacanliver.json` | 98,8% | 2 | 164 |
| 🔄 | `interface/telas/uiguildrongyu.json` | 98,6% | 2 | 139 |
| 🔄 | `interface/telas/uiobtain.json` | 80,0% | 2 | 10 |
| 🔄 | `interface/telas/uiphotograph.json` | 97,2% | 2 | 71 |
| 🔄 | `interface/telas/uiphotograph2.json` | 98,4% | 2 | 123 |
| 🔄 | `interface/telas/uireform.json` | 99,5% | 2 | 432 |
| 🔄 | `interface/telas/uistrongholddeploy.json` | 96,9% | 2 | 65 |
| 🔄 | `interface/telas/uianniversarypreheating.json` | 95,2% | 1 | 21 |
| 🔄 | `interface/telas/uicdplayer.json` | 96,7% | 1 | 30 |
| 🔄 | `interface/telas/uidrawoptionalnew.json` | 99,1% | 1 | 116 |
| 🔄 | `interface/telas/uifighttips.json` | 99,0% | 1 | 102 |
| 🔄 | `interface/telas/uifubendialog.json` | 96,4% | 1 | 28 |
| 🔄 | `interface/telas/uigachalifu405.json` | 99,6% | 1 | 234 |
| 🔄 | `interface/telas/uiguildbossskill.json` | 90,9% | 1 | 11 |
| 🔄 | `interface/telas/uipassport.json` | 98,2% | 1 | 57 |
| 🔄 | `interface/telas/uiplayer.json` | 98,7% | 1 | 79 |
| 🔄 | `interface/telas/uiplayerinfoprefab.json` | 99,6% | 1 | 272 |
| 🔄 | `interface/telas/uiteamprefab.json` | 99,8% | 1 | 517 |

<details><summary><code>interface/telas/uirace.json</code>: 9 tabela(s) com pendências</summary>

| | Tabela | % | Pendentes | Total |
|---|---|---:|---:|---:|
| 🔄 | `73a74c9059eeb275.uab` | 24,4% | 34 | 45 |
| 🔄 | `956e1b374c9d229c.uab` | 63,9% | 30 | 83 |
| 🔄 | `68f1fdf367a8242a.uab` | 64,9% | 20 | 57 |
| 🔄 | `25d3034decd9ac48.uab` | 71,8% | 11 | 39 |
| 🔄 | `98814a3dc22e363a.uab` | 80,5% | 8 | 41 |
| 🔄 | `2c2ac201693da316.uab` | 81,1% | 7 | 37 |
| 🔄 | `de0b0cdc18039957.uab` | 80,0% | 5 | 25 |
| 🔄 | `6507eeebbb1c6d5f.uab` | 90,2% | 4 | 41 |
| 🔄 | `2e308c74a0bccc2a.uab` | 66,7% | 1 | 3 |

</details>

<details><summary><code>interface/telas/fxui.json</code>: 10 tabela(s) com pendências</summary>

| | Tabela | % | Pendentes | Total |
|---|---|---:|---:|---:|
| 🔄 | `22b876dd048f2165.uab` | 93,7% | 20 | 315 |
| 🔄 | `4b19af2298591b5f.uab` | 71,4% | 20 | 70 |
| 🔄 | `a11483741113c4cc.uab` | 85,3% | 10 | 68 |
| 🔄 | `b157afc35f2715e7.uab` | 96,6% | 9 | 264 |
| 🔄 | `36561764d97b8b4a.uab` | 98,0% | 4 | 201 |
| 🔄 | `d5679275422816f7.uab` | 94,2% | 4 | 69 |
| 🔄 | `834851f40479c2da.uab` | 97,8% | 2 | 89 |
| 🔄 | `d3486deeee2e3ea5.uab` | 94,1% | 2 | 34 |
| 🔄 | `262221faabf85655.uab` | 98,5% | 1 | 65 |
| 🔄 | `7df014590269684b.uab` | 94,7% | 1 | 19 |

</details>

<details><summary><code>interface/telas/sign.json</code>: 3 tabela(s) com pendências</summary>

| | Tabela | % | Pendentes | Total |
|---|---|---:|---:|---:|
| ⬜ | `2777fdfd5ee8feb8.uab` | 0,0% | 18 | 18 |
| ⬜ | `dc6aaf65e18f21e7.uab` | 0,0% | 9 | 9 |
| ⬜ | `2a719f43aac692f4.uab` | 0,0% | 8 | 8 |

</details>

<details><summary><code>interface/telas/uiwheelchairmanual.json</code>: 6 tabela(s) com pendências</summary>

| | Tabela | % | Pendentes | Total |
|---|---|---:|---:|---:|
| 🔄 | `3f47ec3583f5c95e.uab` | 63,6% | 20 | 55 |
| 🔄 | `bc85a58c4aa91437.uab` | 89,7% | 4 | 39 |
| 🔄 | `c7beccfef12b3332.uab` | 63,6% | 4 | 11 |
| 🔄 | `1f012bed557c00cd.uab` | 90,5% | 2 | 21 |
| 🔄 | `a7946df4264e0e2d.uab` | 77,8% | 2 | 9 |
| 🔄 | `d03d155d7a8cd6e7.uab` | 88,9% | 2 | 18 |

</details>

<details><summary><code>interface/telas/uishop.json</code>: 1 tabela(s) com pendências</summary>

| | Tabela | % | Pendentes | Total |
|---|---|---:|---:|---:|
| 🔄 | `54db5263605566c3.uab` | 89,7% | 31 | 301 |

</details>

<details><summary><code>interface/telas/uifashionsuit.json</code>: 1 tabela(s) com pendências</summary>

| | Tabela | % | Pendentes | Total |
|---|---|---:|---:|---:|
| 🔄 | `030754b9715e2d38.uab` | 89,1% | 27 | 247 |

</details>

<details><summary><code>interface/telas/uiskytower.json</code>: 5 tabela(s) com pendências</summary>

| | Tabela | % | Pendentes | Total |
|---|---|---:|---:|---:|
| 🔄 | `9a62e524ac2e2861.uab` | 92,3% | 16 | 208 |
| 🔄 | `88afb4e0be170f7e.uab` | 96,6% | 4 | 116 |
| 🔄 | `684846adb8336f85.uab` | 97,6% | 2 | 82 |
| 🔄 | `e5a2fd2a4ad5cc98.uab` | 90,0% | 2 | 20 |
| 🔄 | `80597f420662d84b.uab` | 98,2% | 1 | 56 |

</details>

<details><summary><code>interface/telas/uirestaurant.json</code>: 2 tabela(s) com pendências</summary>

| | Tabela | % | Pendentes | Total |
|---|---|---:|---:|---:|
| 🔄 | `4fef3bd7ba3545b0.uab` | 92,0% | 19 | 237 |
| 🔄 | `25703561c8526f13.uab` | 92,9% | 1 | 14 |

</details>

<details><summary><code>interface/telas/uipurchaseprefab.json</code>: 1 tabela(s) com pendências</summary>

| | Tabela | % | Pendentes | Total |
|---|---|---:|---:|---:|
| 🔄 | `ce71a86a844a1873.uab` | 94,5% | 17 | 311 |

</details>

<details><summary><code>interface/telas/bigworld.json</code>: 7 tabela(s) com pendências</summary>

| | Tabela | % | Pendentes | Total |
|---|---|---:|---:|---:|
| 🔄 | `e6a6db5819d94824.uab` | 85,0% | 6 | 40 |
| 🔄 | `701fb4e5154b5eaa.uab` | 94,6% | 3 | 56 |
| 🔄 | `451d82a01b818f7b.uab` | 96,4% | 1 | 28 |
| 🔄 | `6355db60b09aa424.uab` | 87,5% | 1 | 8 |
| 🔄 | `9a1f5455bf0ab719.uab` | 97,7% | 1 | 44 |
| 🔄 | `dc2d1bf2c566a5c0.uab` | 88,9% | 1 | 9 |
| 🔄 | `fb84cd3ac6724687.uab` | 98,5% | 1 | 68 |

</details>

<details><summary><code>interface/telas/uistagememory.json</code>: 1 tabela(s) com pendências</summary>

| | Tabela | % | Pendentes | Total |
|---|---|---:|---:|---:|
| 🔄 | `4ab6a5c6270dcc13.uab` | 81,8% | 12 | 66 |

</details>

<details><summary><code>interface/telas/set.json</code>: 1 tabela(s) com pendências</summary>

| | Tabela | % | Pendentes | Total |
|---|---|---:|---:|---:|
| 🔄 | `df0132e787996c04.uab` | 95,7% | 11 | 257 |

</details>

<details><summary><code>interface/telas/uibountychallenge.json</code>: 3 tabela(s) com pendências</summary>

| | Tabela | % | Pendentes | Total |
|---|---|---:|---:|---:|
| 🔄 | `07e76d26227e9ef2.uab` | 87,8% | 5 | 41 |
| 🔄 | `91ce1d1c9c057715.uab` | 50,0% | 3 | 6 |
| 🔄 | `9c6911dd29cab7f8.uab` | 91,7% | 3 | 36 |

</details>

<details><summary><code>interface/telas/uifightdlc.json</code>: 3 tabela(s) com pendências</summary>

| | Tabela | % | Pendentes | Total |
|---|---|---:|---:|---:|
| 🔄 | `cd57edbf60441399.uab` | 60,0% | 4 | 10 |
| 🔄 | `1ee5539486cb7ec9.uab` | 83,3% | 3 | 18 |
| 🔄 | `262fb11bf8101636.uab` | 33,3% | 2 | 3 |

</details>

<details><summary><code>interface/telas/uipacman2.json</code>: 2 tabela(s) com pendências</summary>

| | Tabela | % | Pendentes | Total |
|---|---|---:|---:|---:|
| 🔄 | `caf7e93625fef6c3.uab` | 85,4% | 7 | 48 |
| 🔄 | `db66124aaf0300ed.uab` | 95,7% | 2 | 46 |

</details>

<details><summary><code>interface/telas/uipurchase.json</code>: 1 tabela(s) com pendências</summary>

| | Tabela | % | Pendentes | Total |
|---|---|---:|---:|---:|
| 🔄 | `3de425e424848253.uab` | 83,8% | 6 | 37 |

</details>

<details><summary><code>interface/telas/uitheatre5.json</code>: 2 tabela(s) com pendências</summary>

| | Tabela | % | Pendentes | Total |
|---|---|---:|---:|---:|
| 🔄 | `a3921792e8af8b0b.uab` | 88,1% | 5 | 42 |
| 🔄 | `6dd068bfdde7f28c.uab` | 92,9% | 1 | 14 |

</details>

<details><summary><code>interface/telas/uiplotexhibition.json</code>: 1 tabela(s) com pendências</summary>

| | Tabela | % | Pendentes | Total |
|---|---|---:|---:|---:|
| 🔄 | `d3db00470ec313eb.uab` | 92,9% | 4 | 56 |

</details>

<details><summary><code>interface/telas/uicharacterfile.json</code>: 2 tabela(s) com pendências</summary>

| | Tabela | % | Pendentes | Total |
|---|---|---:|---:|---:|
| 🔄 | `b04053f2934a4b74.uab` | 94,3% | 2 | 35 |
| 🔄 | `9e6acc585133fd79.uab` | 50,0% | 1 | 2 |

</details>

<details><summary><code>interface/telas/uidownload.json</code>: 2 tabela(s) com pendências</summary>

| | Tabela | % | Pendentes | Total |
|---|---|---:|---:|---:|
| 🔄 | `4d2499d3fc391ae6.uab` | 95,9% | 2 | 49 |
| 🔄 | `052fab421fd8ddc4.uab` | 97,6% | 1 | 41 |

</details>

<details><summary><code>interface/telas/uiregression.json</code>: 2 tabela(s) com pendências</summary>

| | Tabela | % | Pendentes | Total |
|---|---|---:|---:|---:|
| 🔄 | `9a93c0a5521a4f96.uab` | 91,7% | 2 | 24 |
| 🔄 | `ac5994befe284beb.uab` | 96,2% | 1 | 26 |

</details>

<details><summary><code>interface/telas/character.json</code>: 2 tabela(s) com pendências</summary>

| | Tabela | % | Pendentes | Total |
|---|---|---:|---:|---:|
| 🔄 | `3ec6b2be42a2408b.uab` | 96,3% | 1 | 27 |
| 🔄 | `e14a624456dff8d0.uab` | 98,3% | 1 | 60 |

</details>

<details><summary><code>interface/telas/drawcollaboration.json</code>: 2 tabela(s) com pendências</summary>

| | Tabela | % | Pendentes | Total |
|---|---|---:|---:|---:|
| 🔄 | `b255b49836a4f35a.uab` | 96,8% | 1 | 31 |
| 🔄 | `ea8f6044a95fb2c7.uab` | 99,2% | 1 | 122 |

</details>

<details><summary><code>interface/telas/uiequip.json</code>: 1 tabela(s) com pendências</summary>

| | Tabela | % | Pendentes | Total |
|---|---|---:|---:|---:|
| 🔄 | `3fe5cd74657119b9.uab` | 99,2% | 2 | 252 |

</details>

<details><summary><code>interface/telas/uifurniture.json</code>: 1 tabela(s) com pendências</summary>

| | Tabela | % | Pendentes | Total |
|---|---|---:|---:|---:|
| 🔄 | `4309e9cb2d390ccb.uab` | 97,5% | 2 | 79 |

</details>

<details><summary><code>interface/telas/uigachacanliver.json</code>: 1 tabela(s) com pendências</summary>

| | Tabela | % | Pendentes | Total |
|---|---|---:|---:|---:|
| 🔄 | `f9244ceb28f8e24d.uab` | 93,8% | 2 | 32 |

</details>

<details><summary><code>interface/telas/uireform.json</code>: 2 tabela(s) com pendências</summary>

| | Tabela | % | Pendentes | Total |
|---|---|---:|---:|---:|
| 🔄 | `2eb1daedb0a19cfd.uab` | 99,5% | 1 | 206 |
| 🔄 | `f1c1e0847d9e7d24.uab` | 98,3% | 1 | 58 |

</details>

<details><summary><code>interface/telas/uicdplayer.json</code>: 1 tabela(s) com pendências</summary>

| | Tabela | % | Pendentes | Total |
|---|---|---:|---:|---:|
| 🔄 | `4a0dce10addd62a7.uab` | 96,6% | 1 | 29 |

</details>

<details><summary><code>interface/telas/uifighttips.json</code>: 1 tabela(s) com pendências</summary>

| | Tabela | % | Pendentes | Total |
|---|---|---:|---:|---:|
| 🔄 | `5d525abfdbd9aea7.uab` | 83,3% | 1 | 6 |

</details>

<details><summary><code>interface/telas/uigachalifu405.json</code>: 1 tabela(s) com pendências</summary>

| | Tabela | % | Pendentes | Total |
|---|---|---:|---:|---:|
| 🔄 | `94eab88f7d8a4ee3.uab` | 99,0% | 1 | 98 |

</details>

<details><summary><code>interface/telas/uipassport.json</code>: 1 tabela(s) com pendências</summary>

| | Tabela | % | Pendentes | Total |
|---|---|---:|---:|---:|
| 🔄 | `63b462c8c9953d96.uab` | 98,2% | 1 | 56 |

</details>

<details><summary><code>interface/telas/uiplayerinfoprefab.json</code>: 1 tabela(s) com pendências</summary>

| | Tabela | % | Pendentes | Total |
|---|---|---:|---:|---:|
| 🔄 | `2214ae8637f5462f.uab` | 98,4% | 1 | 62 |

</details>

<details><summary><code>interface/telas/uiteamprefab.json</code>: 1 tabela(s) com pendências</summary>

| | Tabela | % | Pendentes | Total |
|---|---|---:|---:|---:|
| 🔄 | `a22f36e95058d8f2.uab` | 99,2% | 1 | 126 |

</details>

## itens

98,5% traduzido · 454 pendentes · 10 arquivo(s) faltando (10 🔄, 0 ⬜) e 1 ✅ completo(s).

| | Arquivo | % | Pendentes | Total |
|---|---|---:|---:|---:|
| 🔄 | `itens/item.json` | 98,3% | 150 | 8.813 |
| 🔄 | `itens/draw.json` | 99,2% | 99 | 12.745 |
| 🔄 | `itens/equip.json` | 99,0% | 51 | 5.082 |
| 🔄 | `itens/drawticket.json` | 80,3% | 50 | 254 |
| 🔄 | `itens/gacha.json` | 95,0% | 48 | 959 |
| 🔄 | `itens/lotto.json` | 94,0% | 23 | 383 |
| 🔄 | `itens/mailcollectionbox.json` | 98,3% | 14 | 808 |
| 🔄 | `itens/scoretitle.json` | 98,2% | 14 | 793 |
| 🔄 | `itens/passport.json` | 98,7% | 4 | 297 |
| 🔄 | `itens/shop.json` | 98,4% | 1 | 63 |

<details><summary><code>itens/item.json</code>: 1 tabela(s) com pendências</summary>

| | Tabela | % | Pendentes | Total |
|---|---|---:|---:|---:|
| 🔄 | `item.tab.bytes` | 98,3% | 150 | 8.806 |

</details>

<details><summary><code>itens/draw.json</code>: 7 tabela(s) com pendências</summary>

| | Tabela | % | Pendentes | Total |
|---|---|---:|---:|---:|
| 🔄 | `drawgrouprule.tab.bytes` | 78,1% | 70 | 320 |
| 🔄 | `drawactivitytargetshow.tab.bytes` | 56,2% | 14 | 32 |
| 🔄 | `drawextrataggroup.tab.bytes` | 50,0% | 6 | 12 |
| 🔄 | `drawnewplayerassigntag.tab.bytes` | 14,3% | 6 | 7 |
| 🔄 | `drawaimprobability.tab.bytes` | 99,9% | 1 | 2.688 |
| 🔄 | `drawroleperformanceexport.tab.bytes` | 98,2% | 1 | 57 |
| 🔄 | `drawtabs.tab.bytes` | 94,1% | 1 | 17 |

</details>

<details><summary><code>itens/equip.json</code>: 5 tabela(s) com pendências</summary>

| | Tabela | % | Pendentes | Total |
|---|---|---:|---:|---:|
| 🔄 | `equipawake.tab.bytes` | 98,5% | 30 | 2.010 |
| 🔄 | `equipsuit.tab.bytes` | 98,0% | 9 | 459 |
| 🔄 | `weaponskill.tab.bytes` | 98,8% | 8 | 693 |
| 🔄 | `equip.tab.bytes` | 99,8% | 3 | 1.282 |
| 🔄 | `weaponoverrun.tab.bytes` | 99,2% | 1 | 127 |

</details>

<details><summary><code>itens/gacha.json</code>: 4 tabela(s) com pendências</summary>

| | Tabela | % | Pendentes | Total |
|---|---|---:|---:|---:|
| 🔄 | `gachashow.tab.bytes` | 86,7% | 28 | 211 |
| 🔄 | `gacharule.tab.bytes` | 97,9% | 10 | 474 |
| 🔄 | `gachaclientconfig.tab.bytes` | 69,6% | 7 | 23 |
| 🔄 | `gachacoursereward.tab.bytes` | 88,9% | 3 | 27 |

</details>

<details><summary><code>itens/lotto.json</code>: 2 tabela(s) com pendências</summary>

| | Tabela | % | Pendentes | Total |
|---|---|---:|---:|---:|
| 🔄 | `lottogrouprule.tab.bytes` | 93,0% | 19 | 271 |
| 🔄 | `lottoprimary.tab.bytes` | 88,6% | 4 | 35 |

</details>

<details><summary><code>itens/mailcollectionbox.json</code>: 1 tabela(s) com pendências</summary>

| | Tabela | % | Pendentes | Total |
|---|---|---:|---:|---:|
| 🔄 | `mailcollectionboxfavoritemail.tab.bytes` | 98,3% | 14 | 804 |

</details>

<details><summary><code>itens/scoretitle.json</code>: 1 tabela(s) com pendências</summary>

| | Tabela | % | Pendentes | Total |
|---|---|---:|---:|---:|
| 🔄 | `scoretitle.tab.bytes` | 98,2% | 14 | 776 |

</details>

<details><summary><code>itens/passport.json</code>: 2 tabela(s) com pendências</summary>

| | Tabela | % | Pendentes | Total |
|---|---|---:|---:|---:|
| 🔄 | `passporttypeinfo.tab.bytes` | 98,9% | 3 | 279 |
| 🔄 | `passportactivity.tab.bytes` | 94,4% | 1 | 18 |

</details>

<details><summary><code>itens/shop.json</code>: 1 tabela(s) com pendências</summary>

| | Tabela | % | Pendentes | Total |
|---|---|---:|---:|---:|
| 🔄 | `goodsbuyprioritydesc.tab.bytes` | 50,0% | 1 | 2 |

</details>

## missoes

78,1% traduzido · 22.534 pendentes · 8 arquivo(s) faltando (8 🔄, 0 ⬜) e 0 ✅ completo(s).

| | Arquivo | % | Pendentes | Total |
|---|---|---:|---:|---:|
| 🔄 | `missoes/fuben.json` | 66,0% | 20.860 | 61.276 |
| 🔄 | `missoes/task.json` | 98,1% | 543 | 27.917 |
| 🔄 | `missoes/signin.json` | 32,4% | 438 | 648 |
| 🔄 | `missoes/scoretower.json` | 0,3% | 332 | 333 |
| 🔄 | `missoes/condition.json` | 98,3% | 168 | 9.918 |
| 🔄 | `missoes/skytower.json` | 96,2% | 108 | 2.836 |
| 🔄 | `missoes/newactivitycalendar.json` | 18,8% | 52 | 64 |
| 🔄 | `missoes/activity.json` | 74,0% | 33 | 127 |

<details><summary><code>missoes/fuben.json</code>: 309 tabela(s) com pendências</summary>

| | Tabela | % | Pendentes | Total |
|---|---|---:|---:|---:|
| ⬜ | `riftplugin.tab.bytes` | 0,0% | 1.634 | 1.634 |
| 🔄 | `bosssinglestage.tab.bytes` | 58,2% | 1.584 | 3.793 |
| 🔄 | `reformaffixsource.tab.bytes` | 1,9% | 1.551 | 1.581 |
| ⬜ | `babeltowerbuffgroupdetails.tab.bytes` | 0,0% | 768 | 768 |
| ⬜ | `reformenemytarget.tab.bytes` | 0,0% | 550 | 550 |
| 🔄 | `transfinitestage.tab.bytes` | 15,0% | 542 | 638 |
| 🔄 | `supertowerplugin.tab.bytes` | 1,5% | 536 | 544 |
| ⬜ | `twosidetowerfeature.tab.bytes` | 0,0% | 495 | 495 |
| 🔄 | `supertowerenhancer.tab.bytes` | 1,6% | 492 | 500 |
| ⬜ | `simulatedcombataddition.tab.bytes` | 0,0% | 430 | 430 |
| 🔄 | `battleexperiment.tab.bytes` | 44,3% | 416 | 747 |
| ⬜ | `roguelikebuffdetails.tab.bytes` | 0,0% | 411 | 411 |
| ⬜ | `reformenemybuffdetail.tab.bytes` | 0,0% | 362 | 362 |
| ⬜ | `couplecombatstage.tab.bytes` | 0,0% | 331 | 331 |
| ⬜ | `reformaffixgroup.tab.bytes` | 0,0% | 327 | 327 |
| ⬜ | `reformenv.tab.bytes` | 0,0% | 281 | 281 |
| ⬜ | `transfinitestrengthen.tab.bytes` | 0,0% | 280 | 280 |
| 🔄 | `strongholdbuff.tab.bytes` | 1,4% | 272 | 276 |
| ⬜ | `exploreeventpool.tab.bytes` | 0,0% | 263 | 263 |
| ⬜ | `reformbuff.tab.bytes` | 0,0% | 262 | 262 |
| 🔄 | `areastage.tab.bytes` | 74,2% | 259 | 1.003 |
| ⬜ | `expeditioncombo.tab.bytes` | 0,0% | 240 | 240 |
| ⬜ | `couplecombatcharacter.tab.bytes` | 0,0% | 232 | 232 |
| 🔄 | `teachingtreasure.tab.bytes` | 45,8% | 224 | 413 |
| ⬜ | `experimentlevel.tab.bytes` | 0,0% | 209 | 209 |
| ⬜ | `reformbalanceaffix.tab.bytes` | 0,0% | 204 | 204 |
| ⬜ | `rpgtalent.tab.bytes` | 0,0% | 196 | 196 |
| ⬜ | `explorenode.tab.bytes` | 0,0% | 194 | 194 |
| ⬜ | `bosssinglechallengefeature.tab.bytes` | 0,0% | 176 | 176 |
| ⬜ | `hackstage.tab.bytes` | 0,0% | 174 | 174 |
| ⬜ | `exploreeventpoolres.tab.bytes` | 0,0% | 172 | 172 |
| 🔄 | `roguelikespecialeventgroupitem.tab.bytes` | 68,6% | 172 | 548 |
| ⬜ | `twosidetowerstage.tab.bytes` | 0,0% | 166 | 166 |
| ⬜ | `unionkilleventdetails.tab.bytes` | 0,0% | 160 | 160 |
| ⬜ | `rpgmonsters.tab.bytes` | 0,0% | 147 | 147 |
| ⬜ | `coreleveleffect.tab.bytes` | 0,0% | 139 | 139 |
| ⬜ | `doubletowerinformation.tab.bytes` | 0,0% | 132 | 132 |
| ⬜ | `multidimtalent.tab.bytes` | 0,0% | 132 | 132 |
| 🔄 | `bossonlinesection.tab.bytes` | 4,4% | 130 | 136 |
| ⬜ | `worldbossbuff.tab.bytes` | 0,0% | 130 | 130 |
| 🔄 | `stage.tab.bytes` | 99,5% | 128 | 26.773 |
| ⬜ | `supersmashbrosmonsterinfo.tab.bytes` | 0,0% | 122 | 122 |
| ⬜ | `maverick2talentgroup.tab.bytes` | 0,0% | 110 | 110 |
| ⬜ | `transfinitetowercharacter.tab.bytes` | 0,0% | 110 | 110 |
| ⬜ | `arenaareabuffdetails.tab.bytes` | 0,0% | 108 | 108 |
| ⬜ | `bosschallenge.tab.bytes` | 0,0% | 104 | 104 |
| 🔄 | `multidimbuffdetails.tab.bytes` | 1,0% | 103 | 104 |
| ⬜ | `supersmashbroscorelevel.tab.bytes` | 0,0% | 100 | 100 |
| ⬜ | `escapestage.tab.bytes` | 0,0% | 94 | 94 |
| ⬜ | `practicegroupdetail.tab.bytes` | 0,0% | 90 | 90 |
| 🔄 | `maverick2stage.tab.bytes` | 1,1% | 88 | 89 |
| ⬜ | `pivotcombatstagelib.tab.bytes` | 0,0% | 88 | 88 |
| ⬜ | `escapetacticsnode.tab.bytes` | 0,0% | 87 | 87 |
| ⬜ | `doubletowerpluginlevel.tab.bytes` | 0,0% | 84 | 84 |
| ⬜ | `brilliantwalkbuildplugin.tab.bytes` | 0,0% | 82 | 82 |
| ⬜ | `outpostdespool.tab.bytes` | 0,0% | 81 | 81 |
| 🔄 | `bfrtchapter.tab.bytes` | 22,0% | 78 | 100 |
| 🔄 | `babeltowerbuffdetails.tab.bytes` | 56,2% | 77 | 176 |
| 🔄 | `rpgstage.tab.bytes` | 20,2% | 75 | 94 |
| ⬜ | `killzonebuff.tab.bytes` | 0,0% | 74 | 74 |
| ⬜ | `charactertowerrelationdetail.tab.bytes` | 0,0% | 72 | 72 |
| 🔄 | `doubletowerstage.tab.bytes` | 28,0% | 72 | 100 |
| ⬜ | `supertowercharacterexclusive.tab.bytes` | 0,0% | 72 | 72 |
| ⬜ | `escapetactics.tab.bytes` | 0,0% | 66 | 66 |
| ⬜ | `riftlayer.tab.bytes` | 0,0% | 62 | 62 |
| ⬜ | `coursereward.tab.bytes` | 0,0% | 60 | 60 |
| 🔄 | `supersmashbrosmaplibrary.tab.bytes` | 35,9% | 59 | 92 |
| ⬜ | `reformstage.tab.bytes` | 0,0% | 55 | 55 |
| 🔄 | `bossinshotskill.tab.bytes` | 63,8% | 54 | 149 |
| ⬜ | `extranextchapter.tab.bytes` | 0,0% | 50 | 50 |
| ⬜ | `mechanismcharacter.tab.bytes` | 0,0% | 50 | 50 |
| ⬜ | `bossactivity.tab.bytes` | 0,0% | 48 | 48 |
| ⬜ | `core.tab.bytes` | 0,0% | 48 | 48 |
| ⬜ | `escapechapter.tab.bytes` | 0,0% | 48 | 48 |
| ⬜ | `explorebuffitem.tab.bytes` | 0,0% | 48 | 48 |
| ⬜ | `killzonepluginlevel.tab.bytes` | 0,0% | 48 | 48 |
| ⬜ | `trialchallenge.tab.bytes` | 0,0% | 48 | 48 |
| ⬜ | `twosidetowerpoint.tab.bytes` | 0,0% | 46 | 46 |
| 🔄 | `bossinshottalent.tab.bytes` | 2,2% | 45 | 46 |
| ⬜ | `niereasteregginitmessage.tab.bytes` | 0,0% | 44 | 44 |
| ⬜ | `hackbuff.tab.bytes` | 0,0% | 42 | 42 |
| ⬜ | `simulatedcombatchallenge.tab.bytes` | 0,0% | 42 | 42 |
| ⬜ | `strongholdgroup.tab.bytes` | 0,0% | 42 | 42 |
| ⬜ | `fpsgameweapon.tab.bytes` | 0,0% | 40 | 40 |
| ⬜ | `maverick2skilldesc.tab.bytes` | 0,0% | 40 | 40 |
| 🔄 | `monstercombatmonsterdetail.tab.bytes` | 16,7% | 40 | 48 |
| 🔄 | `partnerteachingchapter.tab.bytes` | 45,9% | 40 | 74 |
| ⬜ | `expeditionchildcombo.tab.bytes` | 0,0% | 39 | 39 |
| ⬜ | `niereastereggclient.tab.bytes` | 0,0% | 39 | 39 |
| 🔄 | `maintaineractionevent.tab.bytes` | 37,7% | 38 | 61 |
| ⬜ | `niersupportskillclient.tab.bytes` | 0,0% | 36 | 36 |
| ⬜ | `soloreformstage.tab.bytes` | 0,0% | 36 | 36 |
| ⬜ | `expeditionstage.tab.bytes` | 0,0% | 35 | 35 |
| ⬜ | `riftstory.tab.bytes` | 0,0% | 34 | 34 |
| ⬜ | `transfinitetowerstage.tab.bytes` | 0,0% | 34 | 34 |
| 🔄 | `babeltowerstagedetails.tab.bytes` | 69,7% | 33 | 109 |
| ⬜ | `maverickstage.tab.bytes` | 0,0% | 33 | 33 |
| ⬜ | `explorestorytext.tab.bytes` | 0,0% | 32 | 32 |
| ⬜ | `kotodamaword.tab.bytes` | 0,0% | 32 | 32 |
| ⬜ | `mavericktalent.tab.bytes` | 0,0% | 32 | 32 |
| ⬜ | `supersmashbrosenvlibrary.tab.bytes` | 0,0% | 32 | 32 |
| ⬜ | `ranktier.tab.bytes` | 0,0% | 30 | 30 |
| ⬜ | `multidimsinglefuben.tab.bytes` | 0,0% | 27 | 27 |
| ⬜ | `niereastereggmessage.tab.bytes` | 0,0% | 27 | 27 |
| ⬜ | `succeedbossfighteventshow.tab.bytes` | 0,0% | 27 | 27 |
| 🔄 | `fpsgamescore.tab.bytes` | 45,8% | 26 | 48 |
| 🔄 | `fpsgamestage.tab.bytes` | 23,5% | 26 | 34 |
| ⬜ | `roguelikepurgatoryscoredesdetail.tab.bytes` | 0,0% | 26 | 26 |
| ⬜ | `areadistributetype.tab.bytes` | 0,0% | 24 | 24 |
| ⬜ | `assigngroup.tab.bytes` | 0,0% | 24 | 24 |
| ⬜ | `babeltoweractivitydetails.tab.bytes` | 0,0% | 24 | 24 |
| ⬜ | `fubenchallengebanner.tab.bytes` | 0,0% | 24 | 24 |
| 🔄 | `mechanismstage.tab.bytes` | 41,5% | 24 | 41 |
| ⬜ | `riftteamattributeeffecttype.tab.bytes` | 0,0% | 24 | 24 |
| ⬜ | `simulatetrainskill.tab.bytes` | 0,0% | 24 | 24 |
| ⬜ | `soloreformunlockfightevent.tab.bytes` | 0,0% | 24 | 24 |
| ⬜ | `strongholdsubrune.tab.bytes` | 0,0% | 24 | 24 |
| ⬜ | `eventtype.tab.bytes` | 0,0% | 23 | 23 |
| ⬜ | `supersmashbrosassistance.tab.bytes` | 0,0% | 23 | 23 |
| ⬜ | `babeltowerbuff.tab.bytes` | 0,0% | 22 | 22 |
| ⬜ | `bountychallengestage.tab.bytes` | 0,0% | 22 | 22 |
| ⬜ | `monstercombatstagedetail.tab.bytes` | 0,0% | 22 | 22 |
| ⬜ | `coursechapter.tab.bytes` | 0,0% | 20 | 20 |
| ⬜ | `reformmembergroup.tab.bytes` | 0,0% | 20 | 20 |
| ⬜ | `supersmashbroscore.tab.bytes` | 0,0% | 20 | 20 |
| ⬜ | `twosidetowerchapter.tab.bytes` | 0,0% | 20 | 20 |
| ⬜ | `unionkillsectiondetails.tab.bytes` | 0,0% | 20 | 20 |
| 🔄 | `couplecombatfeature.tab.bytes` | 17,4% | 19 | 23 |
| ⬜ | `expeditioncharactertype.tab.bytes` | 0,0% | 19 | 19 |
| 🔄 | `killzonestage.tab.bytes` | 77,9% | 19 | 86 |
| ⬜ | `riftchapter.tab.bytes` | 0,0% | 19 | 19 |
| ⬜ | `rpgtalenttype.tab.bytes` | 0,0% | 19 | 19 |
| ⬜ | `experimentskillexplainid.tab.bytes` | 0,0% | 18 | 18 |
| ⬜ | `nierabilitygroup.tab.bytes` | 0,0% | 18 | 18 |
| ⬜ | `reformtimeenvsource.tab.bytes` | 0,0% | 18 | 18 |
| ⬜ | `courseclientconfig.tab.bytes` | 0,0% | 17 | 17 |
| ⬜ | `dailydungeondata.tab.bytes` | 0,0% | 16 | 16 |
| ⬜ | `maverick3story.tab.bytes` | 0,0% | 16 | 16 |
| ⬜ | `maverickskilldesc.tab.bytes` | 0,0% | 16 | 16 |
| ⬜ | `monstercombatbuff.tab.bytes` | 0,0% | 16 | 16 |
| ⬜ | `nierrepeatablestageclient.tab.bytes` | 0,0% | 16 | 16 |
| ⬜ | `pivotcombatregion.tab.bytes` | 0,0% | 16 | 16 |
| 🔄 | `specialtrainalbumconfig.tab.bytes` | 30,4% | 16 | 23 |
| 🔄 | `cerberusgamechallenge.tab.bytes` | 40,0% | 15 | 25 |
| ⬜ | `multidimdifficultydetail.tab.bytes` | 0,0% | 15 | 15 |
| 🔄 | `chapter.tab.bytes` | 89,6% | 14 | 135 |
| ⬜ | `explorechapter.tab.bytes` | 0,0% | 14 | 14 |
| ⬜ | `fubensecondtag.tab.bytes` | 0,0% | 14 | 14 |
| ⬜ | `shortstorynextchapter.tab.bytes` | 0,0% | 14 | 14 |
| 🔄 | `stagegameplaydescsheet.tab.bytes` | 68,3% | 13 | 41 |
| ⬜ | `activity.tab.bytes` | 0,0% | 12 | 12 |
| 🔄 | `cerberusgamecharacterinfo.tab.bytes` | 50,0% | 12 | 24 |
| 🔄 | `cerberusgamecharacterinfov2p9.tab.bytes` | 50,0% | 12 | 24 |
| ⬜ | `charactertowerchapter.tab.bytes` | 0,0% | 12 | 12 |
| ⬜ | `doubletowerplugin.tab.bytes` | 0,0% | 12 | 12 |
| ⬜ | `extraexploreitem.tab.bytes` | 0,0% | 12 | 12 |
| ⬜ | `killzoneplugin.tab.bytes` | 0,0% | 12 | 12 |
| ⬜ | `riftactivity.tab.bytes` | 0,0% | 12 | 12 |
| ⬜ | `succeedbossmonster.tab.bytes` | 0,0% | 12 | 12 |
| ⬜ | `supersmashbrosmode.tab.bytes` | 0,0% | 12 | 12 |
| ⬜ | `buffs.tab.bytes` | 0,0% | 10 | 10 |
| ⬜ | `cerberusgameboss.tab.bytes` | 0,0% | 10 | 10 |
| ⬜ | `expeditiondefaultteam.tab.bytes` | 0,0% | 10 | 10 |
| ⬜ | `mainlineluosaitaconfig.tab.bytes` | 0,0% | 10 | 10 |
| ⬜ | `maverick2chapter.tab.bytes` | 0,0% | 10 | 10 |
| ⬜ | `rankscoregoods.tab.bytes` | 0,0% | 10 | 10 |
| ⬜ | `specialtrainrhythmrankskill.tab.bytes` | 0,0% | 10 | 10 |
| ⬜ | `supertowermap.tab.bytes` | 0,0% | 10 | 10 |
| ⬜ | `unionkillweatherdetails.tab.bytes` | 0,0% | 10 | 10 |
| ⬜ | `worldbossattributearea.tab.bytes` | 0,0% | 10 | 10 |
| ⬜ | `doubletowerstagegroup.tab.bytes` | 0,0% | 9 | 9 |
| 🔄 | `niercharacterinformation.tab.bytes` | 50,0% | 9 | 18 |
| ⬜ | `niereasteregglabel.tab.bytes` | 0,0% | 9 | 9 |
| ⬜ | `pivotcombateffectlib.tab.bytes` | 0,0% | 9 | 9 |
| ⬜ | `rungamestage.tab.bytes` | 0,0% | 9 | 9 |
| 🔄 | `supersmasheggrobot.tab.bytes` | 18,2% | 9 | 11 |
| ⬜ | `assignchapter.tab.bytes` | 0,0% | 8 | 8 |
| ⬜ | `maverick2robot.tab.bytes` | 0,0% | 8 | 8 |
| ⬜ | `monstercombatmonster.tab.bytes` | 0,0% | 8 | 8 |
| ⬜ | `practicechapter.tab.bytes` | 0,0% | 8 | 8 |
| ⬜ | `roguelikesupportstationdetails.tab.bytes` | 0,0% | 8 | 8 |
| ⬜ | `simulatetraingroup.tab.bytes` | 0,0% | 8 | 8 |
| 🔄 | `strongholdrune.tab.bytes` | 11,1% | 8 | 9 |
| ⬜ | `bossinshotboss.tab.bytes` | 0,0% | 7 | 7 |
| ⬜ | `damagetypetip.tab.bytes` | 0,0% | 7 | 7 |
| ⬜ | `escapeclientconfig.tab.bytes` | 0,0% | 7 | 7 |
| ⬜ | `fashionstorystage.tab.bytes` | 0,0% | 7 | 7 |
| ⬜ | `rpgconfig.tab.bytes` | 0,0% | 7 | 7 |
| ⬜ | `transfinitetowerconfig.tab.bytes` | 0,0% | 7 | 7 |
| ⬜ | `awarenesschapter.tab.bytes` | 0,0% | 6 | 6 |
| ⬜ | `charactivemsg.tab.bytes` | 0,0% | 6 | 6 |
| ⬜ | `couplecombatcharactercareerskill.tab.bytes` | 0,0% | 6 | 6 |
| ⬜ | `couplecombatcharactercareerskillgroup.tab.bytes` | 0,0% | 6 | 6 |
| ⬜ | `coursestageshowtype.tab.bytes` | 0,0% | 6 | 6 |
| ⬜ | `expeditioncharacterelements.tab.bytes` | 0,0% | 6 | 6 |
| ⬜ | `experimentgroup.tab.bytes` | 0,0% | 6 | 6 |
| ⬜ | `fubenfeatures.tab.bytes` | 0,0% | 6 | 6 |
| 🔄 | `fubentabconfig.tab.bytes` | 50,0% | 6 | 12 |
| ⬜ | `maverick2stagetype.tab.bytes` | 0,0% | 6 | 6 |
| 🔄 | `maverick2talent.tab.bytes` | 92,7% | 6 | 82 |
| ⬜ | `niertask.tab.bytes` | 0,0% | 6 | 6 |
| ⬜ | `reformchapter.tab.bytes` | 0,0% | 6 | 6 |
| ⬜ | `riftfiltertag.tab.bytes` | 0,0% | 6 | 6 |
| ⬜ | `rungamegroup.tab.bytes` | 0,0% | 6 | 6 |
| ⬜ | `shortstorychapter.tab.bytes` | 0,0% | 6 | 6 |
| ⬜ | `shortstorydetails.tab.bytes` | 0,0% | 6 | 6 |
| ⬜ | `strongholdchapter.tab.bytes` | 0,0% | 6 | 6 |
| ⬜ | `brilliantwalkchapter.tab.bytes` | 0,0% | 5 | 5 |
| 🔄 | `cerberusgamecommunication.tab.bytes` | 50,0% | 5 | 10 |
| ⬜ | `couplecombatchapter.tab.bytes` | 0,0% | 5 | 5 |
| ⬜ | `fubencollegebanner.tab.bytes` | 0,0% | 5 | 5 |
| ⬜ | `pivotcombatsettledesc.tab.bytes` | 0,0% | 5 | 5 |
| ⬜ | `practicechapterlocal.tab.bytes` | 0,0% | 5 | 5 |
| ⬜ | `reformcfg.tab.bytes` | 0,0% | 5 | 5 |
| ⬜ | `riftfuncunlock.tab.bytes` | 0,0% | 5 | 5 |
| ⬜ | `rpgtag.tab.bytes` | 0,0% | 5 | 5 |
| ⬜ | `arenaonlinesection.tab.bytes` | 0,0% | 4 | 4 |
| ⬜ | `bountychallengeconfig.tab.bytes` | 0,0% | 4 | 4 |
| ⬜ | `bountychallengemonster.tab.bytes` | 0,0% | 4 | 4 |
| ⬜ | `brilliantwalktrench.tab.bytes` | 0,0% | 4 | 4 |
| ⬜ | `cerberusgamechapter.tab.bytes` | 0,0% | 4 | 4 |
| ⬜ | `cerberusgamestoryline.tab.bytes` | 0,0% | 4 | 4 |
| ⬜ | `couplecombatactivity.tab.bytes` | 0,0% | 4 | 4 |
| ⬜ | `dailyspecialcondition.tab.bytes` | 0,0% | 4 | 4 |
| ⬜ | `expeditioncombotypename.tab.bytes` | 0,0% | 4 | 4 |
| ⬜ | `killzonechapter.tab.bytes` | 0,0% | 4 | 4 |
| ⬜ | `killzoneplugingroup.tab.bytes` | 0,0% | 4 | 4 |
| ⬜ | `maverick2attribute.tab.bytes` | 0,0% | 4 | 4 |
| ⬜ | `mechanismchapter.tab.bytes` | 0,0% | 4 | 4 |
| ⬜ | `mechanismclientconfig.tab.bytes` | 0,0% | 4 | 4 |
| ⬜ | `monstercombatchapter.tab.bytes` | 0,0% | 4 | 4 |
| ⬜ | `monstercombatchapterdetail.tab.bytes` | 0,0% | 4 | 4 |
| ⬜ | `multidimactivitydetail.tab.bytes` | 0,0% | 4 | 4 |
| ⬜ | `nierchapter.tab.bytes` | 0,0% | 4 | 4 |
| ⬜ | `pivotcombatactivity.tab.bytes` | 0,0% | 4 | 4 |
| ⬜ | `roguelikeactivitydetails.tab.bytes` | 0,0% | 4 | 4 |
| ⬜ | `soloreformchapter.tab.bytes` | 0,0% | 4 | 4 |
| ⬜ | `strongholdplugin.tab.bytes` | 0,0% | 4 | 4 |
| ⬜ | `supersmashbrosbalancetips.tab.bytes` | 0,0% | 4 | 4 |
| ⬜ | `supertowerindultcharacter.tab.bytes` | 0,0% | 4 | 4 |
| ⬜ | `supplyreward.tab.bytes` | 0,0% | 4 | 4 |
| ⬜ | `transfinitetowerchapter.tab.bytes` | 0,0% | 4 | 4 |
| ⬜ | `bosssection.tab.bytes` | 0,0% | 3 | 3 |
| ⬜ | `fubenactivitytimetips.tab.bytes` | 0,0% | 3 | 3 |
| ⬜ | `maverickmember.tab.bytes` | 0,0% | 3 | 3 |
| ⬜ | `multidimcareer.tab.bytes` | 0,0% | 3 | 3 |
| ⬜ | `multidimtheme.tab.bytes` | 0,0% | 3 | 3 |
| ⬜ | `rifttask.tab.bytes` | 0,0% | 3 | 3 |
| ⬜ | `rpgitemconfig.tab.bytes` | 0,0% | 3 | 3 |
| ⬜ | `simulatetrainactivity.tab.bytes` | 0,0% | 3 | 3 |
| ⬜ | `strongholdrewardgroup.tab.bytes` | 0,0% | 3 | 3 |
| ⬜ | `supersmashbrosactivity.tab.bytes` | 0,0% | 3 | 3 |
| 🔄 | `transfinitemedal.tab.bytes` | 66,7% | 3 | 9 |
| ⬜ | `twosidetoweractivity.tab.bytes` | 0,0% | 3 | 3 |
| ⬜ | `arenaonlineactivebuff.tab.bytes` | 0,0% | 2 | 2 |
| 🔄 | `arenaonlinechapter.tab.bytes` | 50,0% | 2 | 4 |
| ⬜ | `babeltowerstagelevelglobalunlock.tab.bytes` | 0,0% | 2 | 2 |
| ⬜ | `bosssingletrialgrade.tab.bytes` | 0,0% | 2 | 2 |
| ⬜ | `bountychallengedifficultygroup.tab.bytes` | 0,0% | 2 | 2 |
| ⬜ | `cerberusgameclientconfig.tab.bytes` | 0,0% | 2 | 2 |
| ⬜ | `escapetask.tab.bytes` | 0,0% | 2 | 2 |
| ⬜ | `fpsgamechapter.tab.bytes` | 0,0% | 2 | 2 |
| ⬜ | `fubenbranchactivity.tab.bytes` | 0,0% | 2 | 2 |
| ⬜ | `memorysaveactivity.tab.bytes` | 0,0% | 2 | 2 |
| ⬜ | `pivotcombatdifficult.tab.bytes` | 0,0% | 2 | 2 |
| 🔄 | `practicechapterdetail.tab.bytes` | 91,7% | 2 | 24 |
| 🔄 | `practiceskilldetails.tab.bytes` | 98,7% | 2 | 151 |
| ⬜ | `repeatchallengeactivity.tab.bytes` | 0,0% | 2 | 2 |
| ⬜ | `riftclientconfig.tab.bytes` | 0,0% | 2 | 2 |
| ⬜ | `riftsystemattributeeffecttype.tab.bytes` | 0,0% | 2 | 2 |
| ⬜ | `riftteamattribute.tab.bytes` | 0,0% | 2 | 2 |
| ⬜ | `stageteambuff.tab.bytes` | 0,0% | 2 | 2 |
| ⬜ | `strongholdlevel.tab.bytes` | 0,0% | 2 | 2 |
| ⬜ | `taikomasteractivity.tab.bytes` | 0,0% | 2 | 2 |
| ⬜ | `transfiniteregion.tab.bytes` | 0,0% | 2 | 2 |
| ⬜ | `worldbossbossarea.tab.bytes` | 0,0% | 2 | 2 |
| ⬜ | `babeltowerclientconfig.tab.bytes` | 0,0% | 1 | 1 |
| ⬜ | `bosssinglechallengegrade.tab.bytes` | 0,0% | 1 | 1 |
| ⬜ | `brilliantwalkactivity.tab.bytes` | 0,0% | 1 | 1 |
| 🔄 | `dailydungeonrules.tab.bytes` | 50,0% | 1 | 2 |
| ⬜ | `doubletoweractivity.tab.bytes` | 0,0% | 1 | 1 |
| ⬜ | `escapeactivity.tab.bytes` | 0,0% | 1 | 1 |
| ⬜ | `escapetacticseffect.tab.bytes` | 0,0% | 1 | 1 |
| ⬜ | `expeditionconfig.tab.bytes` | 0,0% | 1 | 1 |
| ⬜ | `fpsgameactivity.tab.bytes` | 0,0% | 1 | 1 |
| 🔄 | `fubenactivity.tab.bytes` | 99,3% | 1 | 139 |
| ⬜ | `fubenclientconfig.tab.bytes` | 0,0% | 1 | 1 |
| ⬜ | `hackactivity.tab.bytes` | 0,0% | 1 | 1 |
| ⬜ | `killzoneactivity.tab.bytes` | 0,0% | 1 | 1 |
| ⬜ | `kotodamaactivity.tab.bytes` | 0,0% | 1 | 1 |
| ⬜ | `kotodamaclientconfig.tab.bytes` | 0,0% | 1 | 1 |
| ⬜ | `maintaineractionconfig.tab.bytes` | 0,0% | 1 | 1 |
| ⬜ | `maverick2activity.tab.bytes` | 0,0% | 1 | 1 |
| ⬜ | `maverick3talent.tab.bytes` | 0,0% | 1 | 1 |
| ⬜ | `maverickactivity.tab.bytes` | 0,0% | 1 | 1 |
| ⬜ | `mazeactivity.tab.bytes` | 0,0% | 1 | 1 |
| ⬜ | `mechanismactivity.tab.bytes` | 0,0% | 1 | 1 |
| ⬜ | `monstercombatactivity.tab.bytes` | 0,0% | 1 | 1 |
| ⬜ | `multidimactivity.tab.bytes` | 0,0% | 1 | 1 |
| ⬜ | `nieractivity.tab.bytes` | 0,0% | 1 | 1 |
| ⬜ | `niereastereggcommunication.tab.bytes` | 0,0% | 1 | 1 |
| ⬜ | `niersupportclient.tab.bytes` | 0,0% | 1 | 1 |
| ⬜ | `repeatchallengechapter.tab.bytes` | 0,0% | 1 | 1 |
| ⬜ | `rungameactivity.tab.bytes` | 0,0% | 1 | 1 |
| ⬜ | `simulatedcombatactivity.tab.bytes` | 0,0% | 1 | 1 |
| 🔄 | `specialtrainrandomstage.tab.bytes` | 66,7% | 1 | 3 |
| ⬜ | `supertoweractivity.tab.bytes` | 0,0% | 1 | 1 |
| ⬜ | `transfinitetoweractivity.tab.bytes` | 0,0% | 1 | 1 |
| ⬜ | `worldbossactivity.tab.bytes` | 0,0% | 1 | 1 |

</details>

<details><summary><code>missoes/task.json</code>: 3 tabela(s) com pendências</summary>

| | Tabela | % | Pendentes | Total |
|---|---|---:|---:|---:|
| 🔄 | `task.tab.bytes` | 98,2% | 494 | 27.868 |
| ⬜ | `newplayertasktalk.tab.bytes` | 0,0% | 42 | 42 |
| ⬜ | `newplayertaskgroup.tab.bytes` | 0,0% | 7 | 7 |

</details>

<details><summary><code>missoes/signin.json</code>: 4 tabela(s) com pendências</summary>

| | Tabela | % | Pendentes | Total |
|---|---|---:|---:|---:|
| ⬜ | `summermessage.tab.bytes` | 0,0% | 267 | 267 |
| 🔄 | `subround.tab.bytes` | 47,1% | 157 | 297 |
| ⬜ | `signcard.tab.bytes` | 0,0% | 10 | 10 |
| ⬜ | `signfirstrecharge.tab.bytes` | 0,0% | 4 | 4 |

</details>

<details><summary><code>missoes/scoretower.json</code>: 8 tabela(s) com pendências</summary>

| | Tabela | % | Pendentes | Total |
|---|---|---:|---:|---:|
| ⬜ | `scoretowerplugpoint.tab.bytes` | 0,0% | 210 | 210 |
| 🔄 | `scoretowerplug.tab.bytes` | 2,4% | 41 | 42 |
| ⬜ | `scoretowerfloor.tab.bytes` | 0,0% | 35 | 35 |
| ⬜ | `scoretowertag.tab.bytes` | 0,0% | 20 | 20 |
| ⬜ | `scoretowerchargroup.tab.bytes` | 0,0% | 9 | 9 |
| ⬜ | `scoretowertower.tab.bytes` | 0,0% | 9 | 9 |
| ⬜ | `scoretowerchapter.tab.bytes` | 0,0% | 5 | 5 |
| ⬜ | `scoretowertask.tab.bytes` | 0,0% | 3 | 3 |

</details>

<details><summary><code>missoes/skytower.json</code>: 2 tabela(s) com pendências</summary>

| | Tabela | % | Pendentes | Total |
|---|---|---:|---:|---:|
| ⬜ | `skytowerordermodel.tab.bytes` | 0,0% | 56 | 56 |
| ⬜ | `skytowernpc.tab.bytes` | 0,0% | 52 | 52 |

</details>

<details><summary><code>missoes/newactivitycalendar.json</code>: 2 tabela(s) com pendências</summary>

| | Tabela | % | Pendentes | Total |
|---|---|---:|---:|---:|
| ⬜ | `newactivitycalendarkind.tab.bytes` | 0,0% | 36 | 36 |
| ⬜ | `newactivitycalendarclientconfig.tab.bytes` | 0,0% | 16 | 16 |

</details>

<details><summary><code>missoes/activity.json</code>: 2 tabela(s) com pendências</summary>

| | Tabela | % | Pendentes | Total |
|---|---|---:|---:|---:|
| 🔄 | `activity.tab.bytes` | 47,3% | 29 | 55 |
| ⬜ | `activitylink.tab.bytes` | 0,0% | 4 | 4 |

</details>

## modos

25,0% traduzido · 66.648 pendentes · 76 arquivo(s) faltando (32 🔄, 44 ⬜) e 0 ✅ completo(s).

| | Arquivo | % | Pendentes | Total |
|---|---|---:|---:|---:|
| ⬜ | `modos/punishaar.json` | 0,0% | 1.057 | 1.057 |
| ⬜ | `modos/teamrecommend.json` | 0,0% | 709 | 709 |
| ⬜ | `modos/itemcollection.json` | 0,0% | 506 | 506 |
| ⬜ | `modos/taskforce.json` | 0,0% | 459 | 459 |
| ⬜ | `modos/video.json` | 0,0% | 433 | 433 |
| ⬜ | `modos/restaurant.json` | 0,0% | 428 | 428 |
| ⬜ | `modos/regression2.json` | 0,0% | 369 | 369 |
| ⬜ | `modos/nameplate.json` | 0,0% | 319 | 319 |
| ⬜ | `modos/theatre6pvp.json` | 0,0% | 258 | 258 |
| ⬜ | `modos/musicplayer.json` | 0,0% | 230 | 230 |
| ⬜ | `modos/baseequip.json` | 0,0% | 216 | 216 |
| ⬜ | `modos/attrib.json` | 0,0% | 171 | 171 |
| ⬜ | `modos/activitybrief.json` | 0,0% | 127 | 127 |
| ⬜ | `modos/report.json` | 0,0% | 114 | 114 |
| ⬜ | `modos/holdregression.json` | 0,0% | 101 | 101 |
| ⬜ | `modos/bountytask.json` | 0,0% | 81 | 81 |
| ⬜ | `modos/wheelchairmanual.json` | 0,0% | 73 | 73 |
| ⬜ | `modos/dailylottery.json` | 0,0% | 72 | 72 |
| ⬜ | `modos/hostel.json` | 0,0% | 70 | 70 |
| ⬜ | `modos/newbirthdayplot.json` | 0,0% | 57 | 57 |
| ⬜ | `modos/uimain.json` | 0,0% | 52 | 52 |
| ⬜ | `modos/config.json` | 0,0% | 48 | 48 |
| ⬜ | `modos/pay.json` | 0,0% | 48 | 48 |
| ⬜ | `modos/radiosign.json` | 0,0% | 28 | 28 |
| ⬜ | `modos/medal.json` | 0,0% | 24 | 24 |
| ⬜ | `modos/regression4.json` | 0,0% | 24 | 24 |
| ⬜ | `modos/login.json` | 0,0% | 22 | 22 |
| ⬜ | `modos/switchablescene.json` | 0,0% | 22 | 22 |
| ⬜ | `modos/festivalactivity.json` | 0,0% | 20 | 20 |
| ⬜ | `modos/clickcleargame.json` | 0,0% | 16 | 16 |
| ⬜ | `modos/team.json` | 0,0% | 16 | 16 |
| ⬜ | `modos/calendar.json` | 0,0% | 14 | 14 |
| ⬜ | `modos/reviewactivity.json` | 0,0% | 13 | 13 |
| ⬜ | `modos/emojishield.json` | 0,0% | 11 | 11 |
| ⬜ | `modos/mentorship.json` | 0,0% | 10 | 10 |
| ⬜ | `modos/achievement.json` | 0,0% | 8 | 8 |
| ⬜ | `modos/camera.json` | 0,0% | 7 | 7 |
| ⬜ | `modos/pixelgame.json` | 0,0% | 6 | 6 |
| ⬜ | `modos/skinvote.json` | 0,0% | 6 | 6 |
| ⬜ | `modos/weekchallenge.json` | 0,0% | 5 | 5 |
| ⬜ | `modos/guardcamp.json` | 0,0% | 4 | 4 |
| ⬜ | `modos/musicscene.json` | 0,0% | 4 | 4 |
| ⬜ | `modos/reward.json` | 0,0% | 4 | 4 |
| ⬜ | `modos/boardeffect.json` | 0,0% | 1 | 1 |
| 🔄 | `modos/miniactivity.json` | 13,0% | 12.108 | 13.917 |
| 🔄 | `modos/statussyncfight.json` | 18,6% | 9.526 | 11.705 |
| 🔄 | `modos/dormitory.json` | 13,7% | 4.663 | 5.401 |
| 🔄 | `modos/theatre3.json` | 42,7% | 4.220 | 7.371 |
| 🔄 | `modos/theatre5.json` | 18,6% | 4.019 | 4.938 |
| 🔄 | `modos/roguesim.json` | 15,4% | 3.523 | 4.164 |
| 🔄 | `modos/trpg.json` | 18,5% | 3.504 | 4.297 |
| 🔄 | `modos/bigworld.json` | 27,4% | 2.440 | 3.359 |
| 🔄 | `modos/dlcworld.json` | 4,9% | 2.052 | 2.157 |
| 🔄 | `modos/biancatheatre.json` | 57,2% | 1.443 | 3.370 |
| 🔄 | `modos/planetrunning.json` | 7,8% | 1.313 | 1.424 |
| 🔄 | `modos/theatre4.json` | 73,2% | 1.287 | 4.811 |
| 🔄 | `modos/blackrockchess.json` | 6,6% | 1.160 | 1.242 |
| 🔄 | `modos/guild.json` | 3,2% | 1.091 | 1.127 |
| 🔄 | `modos/samecolorgame.json` | 1,6% | 1.076 | 1.094 |
| 🔄 | `modos/theatre.json` | 46,1% | 986 | 1.828 |
| 🔄 | `modos/pbr.json` | 24,0% | 978 | 1.286 |
| 🔄 | `modos/theatre6.json` | 55,6% | 951 | 2.144 |
| 🔄 | `modos/moewar.json` | 33,7% | 903 | 1.362 |
| 🔄 | `modos/guilddorm.json` | 55,9% | 847 | 1.921 |
| 🔄 | `modos/areawar.json` | 4,8% | 521 | 547 |
| 🔄 | `modos/dlchunt.json` | 4,9% | 488 | 513 |
| 🔄 | `modos/guildwar.json` | 60,9% | 304 | 777 |
| 🔄 | `modos/race.json` | 12,8% | 224 | 257 |
| 🔄 | `modos/goldenminer.json` | 78,5% | 209 | 972 |
| 🔄 | `modos/guildsign.json` | 14,3% | 132 | 154 |
| 🔄 | `modos/chesspursuit.json` | 8,4% | 131 | 143 |
| 🔄 | `modos/pokemon.json` | 25,0% | 81 | 108 |
| 🔄 | `modos/lifetree.json` | 7,0% | 80 | 86 |
| 🔄 | `modos/linkcraft.json` | 10,9% | 49 | 55 |
| 🔄 | `modos/regression3.json` | 28,1% | 41 | 57 |
| 🔄 | `modos/slotmachines.json` | 20,5% | 35 | 44 |

<details><summary><code>modos/punishaar.json</code>: 11 tabela(s) com pendências</summary>

| | Tabela | % | Pendentes | Total |
|---|---|---:|---:|---:|
| ⬜ | `punishaareventcontent.tab.bytes` | 0,0% | 461 | 461 |
| ⬜ | `punishaarshop.tab.bytes` | 0,0% | 234 | 234 |
| ⬜ | `punishaarcard.tab.bytes` | 0,0% | 228 | 228 |
| ⬜ | `punishaarclientconfig.tab.bytes` | 0,0% | 42 | 42 |
| ⬜ | `punishaarenemyskill.tab.bytes` | 0,0% | 26 | 26 |
| ⬜ | `punishaarconfig.tab.bytes` | 0,0% | 20 | 20 |
| ⬜ | `punishaarstagegroup.tab.bytes` | 0,0% | 18 | 18 |
| ⬜ | `punishaarhud.tab.bytes` | 0,0% | 13 | 13 |
| ⬜ | `punishaarenemy.tab.bytes` | 0,0% | 8 | 8 |
| ⬜ | `punishaarcardtag.tab.bytes` | 0,0% | 6 | 6 |
| ⬜ | `punishaaractivity.tab.bytes` | 0,0% | 1 | 1 |

</details>

<details><summary><code>modos/teamrecommend.json</code>: 5 tabela(s) com pendências</summary>

| | Tabela | % | Pendentes | Total |
|---|---|---:|---:|---:|
| ⬜ | `teamrecommendbaseformation.tab.bytes` | 0,0% | 479 | 479 |
| ⬜ | `teamrecommendcharactertarget.tab.bytes` | 0,0% | 187 | 187 |
| ⬜ | `teamrecommendformation.tab.bytes` | 0,0% | 24 | 24 |
| ⬜ | `teamrecommendprogressweight.tab.bytes` | 0,0% | 13 | 13 |
| ⬜ | `teamrecommendconfig.tab.bytes` | 0,0% | 6 | 6 |

</details>

<details><summary><code>modos/taskforce.json</code>: 2 tabela(s) com pendências</summary>

| | Tabela | % | Pendentes | Total |
|---|---|---:|---:|---:|
| ⬜ | `taskforcetaskpool.tab.bytes` | 0,0% | 450 | 450 |
| ⬜ | `taskforcesection.tab.bytes` | 0,0% | 9 | 9 |

</details>

<details><summary><code>modos/restaurant.json</code>: 14 tabela(s) com pendências</summary>

| | Tabela | % | Pendentes | Total |
|---|---|---:|---:|---:|
| ⬜ | `restaurantcharacterskill.tab.bytes` | 0,0% | 193 | 193 |
| ⬜ | `restaurantclientconfig.tab.bytes` | 0,0% | 104 | 104 |
| ⬜ | `signaward.tab.bytes` | 0,0% | 42 | 42 |
| ⬜ | `restaurantsectionbuff.tab.bytes` | 0,0% | 38 | 38 |
| ⬜ | `restaurantfood.tab.bytes` | 0,0% | 18 | 18 |
| ⬜ | `restaurantphotoelement.tab.bytes` | 0,0% | 8 | 8 |
| ⬜ | `restaurantorder.tab.bytes` | 0,0% | 7 | 7 |
| ⬜ | `restaurantingredient.tab.bytes` | 0,0% | 5 | 5 |
| ⬜ | `restaurantcameraauxiliary.tab.bytes` | 0,0% | 3 | 3 |
| ⬜ | `restaurantskilltype.tab.bytes` | 0,0% | 3 | 3 |
| ⬜ | `restaurantactivity.tab.bytes` | 0,0% | 2 | 2 |
| ⬜ | `restaurantillustrated.tab.bytes` | 0,0% | 2 | 2 |
| ⬜ | `signactivity.tab.bytes` | 0,0% | 2 | 2 |
| ⬜ | `orderactivity.tab.bytes` | 0,0% | 1 | 1 |

</details>

<details><summary><code>modos/regression2.json</code>: 2 tabela(s) com pendências</summary>

| | Tabela | % | Pendentes | Total |
|---|---|---:|---:|---:|
| ⬜ | `regression2shareconfig.tab.bytes` | 0,0% | 360 | 360 |
| ⬜ | `regression2clienconfig.tab.bytes` | 0,0% | 9 | 9 |

</details>

<details><summary><code>modos/theatre6pvp.json</code>: 5 tabela(s) com pendências</summary>

| | Tabela | % | Pendentes | Total |
|---|---|---:|---:|---:|
| ⬜ | `theatre6pvprobot.tab.bytes` | 0,0% | 173 | 173 |
| ⬜ | `theatre6pvpbuff.tab.bytes` | 0,0% | 30 | 30 |
| ⬜ | `theatre6pvpclientconfig.tab.bytes` | 0,0% | 30 | 30 |
| ⬜ | `theatre6pvpconfig.tab.bytes` | 0,0% | 16 | 16 |
| ⬜ | `theatre6pvprank.tab.bytes` | 0,0% | 9 | 9 |

</details>

<details><summary><code>modos/report.json</code>: 2 tabela(s) com pendências</summary>

| | Tabela | % | Pendentes | Total |
|---|---|---:|---:|---:|
| ⬜ | `reporttag.tab.bytes` | 0,0% | 104 | 104 |
| ⬜ | `reportentry.tab.bytes` | 0,0% | 10 | 10 |

</details>

<details><summary><code>modos/holdregression.json</code>: 5 tabela(s) com pendências</summary>

| | Tabela | % | Pendentes | Total |
|---|---|---:|---:|---:|
| ⬜ | `holdregressiontask.tab.bytes` | 0,0% | 61 | 61 |
| ⬜ | `holdregressioninvite.tab.bytes` | 0,0% | 22 | 22 |
| ⬜ | `holdregressionactivity.tab.bytes` | 0,0% | 8 | 8 |
| ⬜ | `holdregressionclientconfig.tab.bytes` | 0,0% | 7 | 7 |
| ⬜ | `holdregressionshareconfig.tab.bytes` | 0,0% | 3 | 3 |

</details>

<details><summary><code>modos/bountytask.json</code>: 2 tabela(s) com pendências</summary>

| | Tabela | % | Pendentes | Total |
|---|---|---:|---:|---:|
| ⬜ | `bountytask.tab.bytes` | 0,0% | 64 | 64 |
| ⬜ | `bountytaskrandomevent.tab.bytes` | 0,0% | 17 | 17 |

</details>

<details><summary><code>modos/wheelchairmanual.json</code>: 9 tabela(s) com pendências</summary>

| | Tabela | % | Pendentes | Total |
|---|---|---:|---:|---:|
| ⬜ | `wheelchairmanualclientconfig.tab.bytes` | 0,0% | 23 | 23 |
| ⬜ | `wheelchairmanualguideactivity.tab.bytes` | 0,0% | 12 | 12 |
| ⬜ | `wheelchairmanualtabs.tab.bytes` | 0,0% | 12 | 12 |
| ⬜ | `wheelchairmanualbattlepassplan.tab.bytes` | 0,0% | 7 | 7 |
| ⬜ | `wheelchairmanualbattlepassmanual.tab.bytes` | 0,0% | 6 | 6 |
| ⬜ | `wheelchairmanualguideweekactivity.tab.bytes` | 0,0% | 6 | 6 |
| ⬜ | `wheelchairmanualguidekind.tab.bytes` | 0,0% | 4 | 4 |
| ⬜ | `wheelchairmanualpassportprefab.tab.bytes` | 0,0% | 2 | 2 |
| ⬜ | `wheelchairmanualactivityshow.tab.bytes` | 0,0% | 1 | 1 |

</details>

<details><summary><code>modos/dailylottery.json</code>: 2 tabela(s) com pendências</summary>

| | Tabela | % | Pendentes | Total |
|---|---|---:|---:|---:|
| ⬜ | `dailylotteryreward.tab.bytes` | 0,0% | 60 | 60 |
| ⬜ | `dailylottery.tab.bytes` | 0,0% | 12 | 12 |

</details>

<details><summary><code>modos/hostel.json</code>: 5 tabela(s) com pendências</summary>

| | Tabela | % | Pendentes | Total |
|---|---|---:|---:|---:|
| ⬜ | `functiondevice.tab.bytes` | 0,0% | 36 | 36 |
| ⬜ | `hosteldevicenode.tab.bytes` | 0,0% | 14 | 14 |
| ⬜ | `furnitureviewangle.tab.bytes` | 0,0% | 8 | 8 |
| ⬜ | `hostelrest.tab.bytes` | 0,0% | 8 | 8 |
| ⬜ | `hostelroomnode.tab.bytes` | 0,0% | 4 | 4 |

</details>

<details><summary><code>modos/uimain.json</code>: 2 tabela(s) com pendências</summary>

| | Tabela | % | Pendentes | Total |
|---|---|---:|---:|---:|
| ⬜ | `activitybtn.tab.bytes` | 0,0% | 51 | 51 |
| ⬜ | `activitytoasthall.tab.bytes` | 0,0% | 1 | 1 |

</details>

<details><summary><code>modos/config.json</code>: 2 tabela(s) com pendências</summary>

| | Tabela | % | Pendentes | Total |
|---|---|---:|---:|---:|
| ⬜ | `clientconfig.tab.bytes` | 0,0% | 38 | 38 |
| ⬜ | `config.tab.bytes` | 0,0% | 10 | 10 |

</details>

<details><summary><code>modos/radiosign.json</code>: 2 tabela(s) com pendências</summary>

| | Tabela | % | Pendentes | Total |
|---|---|---:|---:|---:|
| ⬜ | `radiosigncontent.tab.bytes` | 0,0% | 21 | 21 |
| ⬜ | `radiosignclientconfig.tab.bytes` | 0,0% | 7 | 7 |

</details>

<details><summary><code>modos/regression4.json</code>: 5 tabela(s) com pendências</summary>

| | Tabela | % | Pendentes | Total |
|---|---|---:|---:|---:|
| ⬜ | `regression4clientconfig.tab.bytes` | 0,0% | 13 | 13 |
| ⬜ | `regression4activityoverview.tab.bytes` | 0,0% | 5 | 5 |
| ⬜ | `regression4passporttypeinfo.tab.bytes` | 0,0% | 3 | 3 |
| ⬜ | `regression4survey.tab.bytes` | 0,0% | 2 | 2 |
| ⬜ | `regression4passportactivity.tab.bytes` | 0,0% | 1 | 1 |

</details>

<details><summary><code>modos/login.json</code>: 2 tabela(s) com pendências</summary>

| | Tabela | % | Pendentes | Total |
|---|---|---:|---:|---:|
| ⬜ | `logincode.tab.bytes` | 0,0% | 18 | 18 |
| ⬜ | `loginprotect.tab.bytes` | 0,0% | 4 | 4 |

</details>

<details><summary><code>modos/switchablescene.json</code>: 2 tabela(s) com pendências</summary>

| | Tabela | % | Pendentes | Total |
|---|---|---:|---:|---:|
| ⬜ | `switchablesceneclientconfig.tab.bytes` | 0,0% | 13 | 13 |
| ⬜ | `switchablescenesettings.tab.bytes` | 0,0% | 9 | 9 |

</details>

<details><summary><code>modos/festivalactivity.json</code>: 4 tabela(s) com pendências</summary>

| | Tabela | % | Pendentes | Total |
|---|---|---:|---:|---:|
| ⬜ | `collectwords.tab.bytes` | 0,0% | 9 | 9 |
| ⬜ | `smasheggsbuffitem.tab.bytes` | 0,0% | 8 | 8 |
| ⬜ | `collectwordsreward.tab.bytes` | 0,0% | 2 | 2 |
| ⬜ | `springfestivalactivity.tab.bytes` | 0,0% | 1 | 1 |

</details>

<details><summary><code>modos/mentorship.json</code>: 2 tabela(s) com pendências</summary>

| | Tabela | % | Pendentes | Total |
|---|---|---:|---:|---:|
| ⬜ | `manifestotag.tab.bytes` | 0,0% | 5 | 5 |
| ⬜ | `onlinetag.tab.bytes` | 0,0% | 5 | 5 |

</details>

<details><summary><code>modos/skinvote.json</code>: 2 tabela(s) com pendências</summary>

| | Tabela | % | Pendentes | Total |
|---|---|---:|---:|---:|
| ⬜ | `skinvotenamegroup.tab.bytes` | 0,0% | 4 | 4 |
| ⬜ | `skinvoteactivityclient.tab.bytes` | 0,0% | 2 | 2 |

</details>

<details><summary><code>modos/miniactivity.json</code>: 185 tabela(s) com pendências</summary>

| | Tabela | % | Pendentes | Total |
|---|---|---:|---:|---:|
| ⬜ | `colortableevent.tab.bytes` | 0,0% | 1.587 | 1.587 |
| ⬜ | `pcgeffects.tab.bytes` | 0,0% | 1.400 | 1.400 |
| 🔄 | `doomsdayevent.tab.bytes` | 33,9% | 973 | 1.471 |
| ⬜ | `rpgmakergamestage.tab.bytes` | 0,0% | 968 | 968 |
| ⬜ | `colortablepoint.tab.bytes` | 0,0% | 615 | 615 |
| ⬜ | `pcgmonsterbehavior.tab.bytes` | 0,0% | 397 | 397 |
| 🔄 | `colortabledrama.tab.bytes` | 3,5% | 328 | 340 |
| 🔄 | `colortableeffect.tab.bytes` | 11,8% | 261 | 296 |
| ⬜ | `pokerguessing2character.tab.bytes` | 0,0% | 259 | 259 |
| ⬜ | `connectinglinestage.tab.bytes` | 0,0% | 238 | 238 |
| ⬜ | `game2048board.tab.bytes` | 0,0% | 233 | 233 |
| ⬜ | `linearithmeticstage.tab.bytes` | 0,0% | 188 | 188 |
| ⬜ | `rpgmakergamehintdialogbox.tab.bytes` | 0,0% | 182 | 182 |
| ⬜ | `rpgmakergamehintline.tab.bytes` | 0,0% | 182 | 182 |
| 🔄 | `doomsdaystageplace.tab.bytes` | 0,6% | 161 | 162 |
| ⬜ | `whitevalentinesdaystory.tab.bytes` | 0,0% | 144 | 144 |
| ⬜ | `rpgmakergamerole.tab.bytes` | 0,0% | 134 | 134 |
| ⬜ | `colortablebuffdetail.tab.bytes` | 0,0% | 131 | 131 |
| 🔄 | `pokerguessing2stageperform.tab.bytes` | 2,3% | 129 | 132 |
| ⬜ | `pcgtoken.tab.bytes` | 0,0% | 126 | 126 |
| ⬜ | `pcgmonster.tab.bytes` | 0,0% | 125 | 125 |
| 🔄 | `temple2grid.tab.bytes` | 2,3% | 125 | 128 |
| ⬜ | `luckytenant2chess.tab.bytes` | 0,0% | 120 | 120 |
| ⬜ | `pcgcards.tab.bytes` | 0,0% | 98 | 98 |
| 🔄 | `pcgstage.tab.bytes` | 38,5% | 96 | 156 |
| ⬜ | `temple2block.tab.bytes` | 0,0% | 84 | 84 |
| 🔄 | `fangkuaistage.tab.bytes` | 10,8% | 83 | 93 |
| ⬜ | `colortablestage.tab.bytes` | 0,0% | 80 | 80 |
| ⬜ | `anniversarypreheatingcontent.tab.bytes` | 0,0% | 78 | 78 |
| ⬜ | `rpgmakergamemodel.tab.bytes` | 0,0% | 74 | 74 |
| 🔄 | `temple2bubble.tab.bytes` | 17,4% | 71 | 86 |
| ⬜ | `luckytenantstagetask.tab.bytes` | 0,0% | 70 | 70 |
| ⬜ | `linearithmeticcell.tab.bytes` | 0,0% | 67 | 67 |
| ⬜ | `temple2rule.tab.bytes` | 0,0% | 66 | 66 |
| ⬜ | `pokerguessingrole.tab.bytes` | 0,0% | 64 | 64 |
| 🔄 | `doomsdaytask.tab.bytes` | 6,3% | 59 | 63 |
| ⬜ | `colortablestageendstory.tab.bytes` | 0,0% | 56 | 56 |
| ⬜ | `invertcardstage.tab.bytes` | 0,0% | 56 | 56 |
| ⬜ | `pcgcharacter.tab.bytes` | 0,0% | 54 | 54 |
| ⬜ | `colortablehandbook.tab.bytes` | 0,0% | 52 | 52 |
| ⬜ | `doomsdayweather.tab.bytes` | 0,0% | 52 | 52 |
| ⬜ | `temple2blockoption.tab.bytes` | 0,0% | 51 | 51 |
| ⬜ | `doomsdaybuilding.tab.bytes` | 0,0% | 50 | 50 |
| ⬜ | `connectinglinehead.tab.bytes` | 0,0% | 49 | 49 |
| ⬜ | `templefairstage.tab.bytes` | 0,0% | 48 | 48 |
| 🔄 | `luckytenantchess.tab.bytes` | 2,2% | 44 | 45 |
| ⬜ | `whitevalentinesdayevent.tab.bytes` | 0,0% | 44 | 44 |
| 🔄 | `bagorganizeevent.tab.bytes` | 2,4% | 41 | 42 |
| ⬜ | `fangkuaicharacter.tab.bytes` | 0,0% | 41 | 41 |
| ⬜ | `arrangementgamemusic.tab.bytes` | 0,0% | 40 | 40 |
| ⬜ | `doomsdaystageending.tab.bytes` | 0,0% | 40 | 40 |
| ⬜ | `envelopecharacter.tab.bytes` | 0,0% | 40 | 40 |
| ⬜ | `fangkuaiitem.tab.bytes` | 0,0% | 40 | 40 |
| ⬜ | `luckytenant2chessskill.tab.bytes` | 0,0% | 38 | 38 |
| ⬜ | `rpgmakergamehinticon.tab.bytes` | 0,0% | 38 | 38 |
| ⬜ | `bagorganizeeventresult.tab.bytes` | 0,0% | 37 | 37 |
| ⬜ | `whitevalentinesdayrole.tab.bytes` | 0,0% | 36 | 36 |
| ⬜ | `fingerguessingstage.tab.bytes` | 0,0% | 35 | 35 |
| ⬜ | `colortableeventcondition.tab.bytes` | 0,0% | 33 | 33 |
| ⬜ | `doomsdayweathermode.tab.bytes` | 0,0% | 32 | 32 |
| ⬜ | `muralsharepainting.tab.bytes` | 0,0% | 32 | 32 |
| ⬜ | `pacman2entity.tab.bytes` | 0,0% | 32 | 32 |
| ⬜ | `doomsdayreporttext.tab.bytes` | 0,0% | 29 | 29 |
| ⬜ | `connectinglinebubble.tab.bytes` | 0,0% | 28 | 28 |
| ⬜ | `doomsdaystage.tab.bytes` | 0,0% | 28 | 28 |
| ⬜ | `fangkuaistagegroup.tab.bytes` | 0,0% | 25 | 25 |
| 🔄 | `game2048buff.tab.bytes` | 47,9% | 25 | 48 |
| ⬜ | `pokerguessing2card.tab.bytes` | 0,0% | 25 | 25 |
| 🔄 | `bodycombinegamestage.tab.bytes` | 27,3% | 24 | 33 |
| ⬜ | `dyemergechapter.tab.bytes` | 0,0% | 24 | 24 |
| ⬜ | `luckytenantstage.tab.bytes` | 0,0% | 24 | 24 |
| ⬜ | `game2048boardshow.tab.bytes` | 0,0% | 23 | 23 |
| ⬜ | `rpgmakergamechapter.tab.bytes` | 0,0% | 23 | 23 |
| ⬜ | `colortablestageeffect.tab.bytes` | 0,0% | 22 | 22 |
| ⬜ | `temple2stage.tab.bytes` | 0,0% | 22 | 22 |
| ⬜ | `game2048clientconfig.tab.bytes` | 0,0% | 21 | 21 |
| ⬜ | `livwarmsoundsactivitystagelocal.tab.bytes` | 0,0% | 21 | 21 |
| ⬜ | `luckytenantchesscondition.tab.bytes` | 0,0% | 20 | 20 |
| 🔄 | `nonogramchapterclient.tab.bytes` | 25,0% | 18 | 24 |
| ⬜ | `connectinglinechapter.tab.bytes` | 0,0% | 17 | 17 |
| ⬜ | `temple2chat.tab.bytes` | 0,0% | 17 | 17 |
| ⬜ | `bagorganizegoodsrule.tab.bytes` | 0,0% | 16 | 16 |
| ⬜ | `colortablecaptain.tab.bytes` | 0,0% | 16 | 16 |
| ⬜ | `colortablemap.tab.bytes` | 0,0% | 16 | 16 |
| ⬜ | `christmastreeornaments.tab.bytes` | 0,0% | 15 | 15 |
| ⬜ | `temple2map.tab.bytes` | 0,0% | 15 | 15 |
| ⬜ | `arrangementgameselection.tab.bytes` | 0,0% | 14 | 14 |
| 🔄 | `accumulateexpendactivity.tab.bytes` | 35,0% | 13 | 20 |
| ⬜ | `fangkuaiactivity.tab.bytes` | 0,0% | 13 | 13 |
| 🔄 | `combaccumulateexpendactivity.tab.bytes` | 33,3% | 12 | 18 |
| ⬜ | `doomsdayresourceallot.tab.bytes` | 0,0% | 12 | 12 |
| ⬜ | `fangkuaiarchieve.tab.bytes` | 0,0% | 12 | 12 |
| ⬜ | `linearithmeticchapter.tab.bytes` | 0,0% | 12 | 12 |
| ⬜ | `luckytenant2bond.tab.bytes` | 0,0% | 12 | 12 |
| ⬜ | `pcgchapter.tab.bytes` | 0,0% | 11 | 11 |
| ⬜ | `pcgcharactertag.tab.bytes` | 0,0% | 11 | 11 |
| ⬜ | `accumulatedconsumedrawprobshow.tab.bytes` | 0,0% | 10 | 10 |
| ⬜ | `anniversaryactivity.tab.bytes` | 0,0% | 10 | 10 |
| ⬜ | `bagorganizeclientconfig.tab.bytes` | 0,0% | 10 | 10 |
| ⬜ | `game2048blocktype.tab.bytes` | 0,0% | 10 | 10 |
| ⬜ | `luckytenantchessskill.tab.bytes` | 0,0% | 10 | 10 |
| ⬜ | `rpgmakergameanimation.tab.bytes` | 0,0% | 10 | 10 |
| ⬜ | `colortablewincondition.tab.bytes` | 0,0% | 9 | 9 |
| ⬜ | `composegoods.tab.bytes` | 0,0% | 9 | 9 |
| ⬜ | `livwarmactivitystagelocal.tab.bytes` | 0,0% | 9 | 9 |
| ⬜ | `pickflipitemtypeconfig.tab.bytes` | 0,0% | 9 | 9 |
| ⬜ | `temple2npc.tab.bytes` | 0,0% | 9 | 9 |
| ⬜ | `versiongiftactivity.tab.bytes` | 0,0% | 9 | 9 |
| ⬜ | `fangkuaiclientconfig.tab.bytes` | 0,0% | 8 | 8 |
| ⬜ | `pickfliptextrule.tab.bytes` | 0,0% | 8 | 8 |
| 🔄 | `turntableactivity.tab.bytes` | 50,0% | 8 | 16 |
| ⬜ | `anniversarypreheatinggroup.tab.bytes` | 0,0% | 7 | 7 |
| ⬜ | `fangkuaichapter.tab.bytes` | 0,0% | 7 | 7 |
| ⬜ | `livwarmexttimeline.tab.bytes` | 0,0% | 7 | 7 |
| ⬜ | `luckytenant2chapter.tab.bytes` | 0,0% | 7 | 7 |
| ⬜ | `newyearlucklevel.tab.bytes` | 0,0% | 7 | 7 |
| ⬜ | `rpgmakergameskilltype.tab.bytes` | 0,0% | 7 | 7 |
| ⬜ | `accumulatedconsumedrawrule.tab.bytes` | 0,0% | 6 | 6 |
| ⬜ | `connectinglineactivity.tab.bytes` | 0,0% | 6 | 6 |
| 🔄 | `dragpuzzleactivitypuzzle.tab.bytes` | 85,4% | 6 | 41 |
| ⬜ | `dyemergeclientconfig.tab.bytes` | 0,0% | 6 | 6 |
| ⬜ | `foolsdaymaininterface.tab.bytes` | 0,0% | 6 | 6 |
| ⬜ | `pcgteam.tab.bytes` | 0,0% | 6 | 6 |
| ⬜ | `couplet.tab.bytes` | 0,0% | 5 | 5 |
| ⬜ | `hitmouseactivity.tab.bytes` | 0,0% | 5 | 5 |
| ⬜ | `hitmousegame.tab.bytes` | 0,0% | 5 | 5 |
| ⬜ | `pacman2stagetips.tab.bytes` | 0,0% | 5 | 5 |
| ⬜ | `rpgmakergamechaptergroup.tab.bytes` | 0,0% | 5 | 5 |
| ⬜ | `rpgmakergamedeathtitle.tab.bytes` | 0,0% | 5 | 5 |
| ⬜ | `stagememoryshow.tab.bytes` | 0,0% | 5 | 5 |
| ⬜ | `accumulatedconsumedrawactivitydetail.tab.bytes` | 0,0% | 4 | 4 |
| ⬜ | `dicegameeasteregg.tab.bytes` | 0,0% | 4 | 4 |
| ⬜ | `fingerguessingactivity.tab.bytes` | 0,0% | 4 | 4 |
| ⬜ | `hitmousestage.tab.bytes` | 0,0% | 4 | 4 |
| ⬜ | `luckytenanttag.tab.bytes` | 0,0% | 4 | 4 |
| ⬜ | `minesweepingchapter.tab.bytes` | 0,0% | 4 | 4 |
| ⬜ | `pokerguessingactivity.tab.bytes` | 0,0% | 4 | 4 |
| ⬜ | `whitevalentinesdayattr.tab.bytes` | 0,0% | 4 | 4 |
| ⬜ | `accumulateexpendshopactivity.tab.bytes` | 0,0% | 3 | 3 |
| ⬜ | `bagorganizechapter.tab.bytes` | 0,0% | 3 | 3 |
| ⬜ | `doomsdaybroadcast.tab.bytes` | 0,0% | 3 | 3 |
| ⬜ | `gamecollection.tab.bytes` | 0,0% | 3 | 3 |
| ⬜ | `linearithmeticactivity.tab.bytes` | 0,0% | 3 | 3 |
| ⬜ | `map1000099.tab.bytes` | 0,0% | 3 | 3 |
| ⬜ | `nonogramactivity.tab.bytes` | 0,0% | 3 | 3 |
| ⬜ | `pacman2activity.tab.bytes` | 0,0% | 3 | 3 |
| ⬜ | `pcgactivity.tab.bytes` | 0,0% | 3 | 3 |
| ⬜ | `rpgmakergametrigger.tab.bytes` | 0,0% | 3 | 3 |
| ⬜ | `templefairchapter.tab.bytes` | 0,0% | 3 | 3 |
| ⬜ | `accumulatedconsumedrawrewardtype.tab.bytes` | 0,0% | 2 | 2 |
| ⬜ | `colortablechapter.tab.bytes` | 0,0% | 2 | 2 |
| ⬜ | `composeclientconfig.tab.bytes` | 0,0% | 2 | 2 |
| ⬜ | `doomsdayactivity.tab.bytes` | 0,0% | 2 | 2 |
| 🔄 | `dragpuzzleactivitypassword.tab.bytes` | 66,7% | 2 | 6 |
| ⬜ | `dyemergeactivity.tab.bytes` | 0,0% | 2 | 2 |
| ⬜ | `foolsdayclearoutconfig.tab.bytes` | 0,0% | 2 | 2 |
| ⬜ | `livwarmextactivity.tab.bytes` | 0,0% | 2 | 2 |
| ⬜ | `luckytenant2activity.tab.bytes` | 0,0% | 2 | 2 |
| ⬜ | `map1000101.tab.bytes` | 0,0% | 2 | 2 |
| ⬜ | `rpgmakergameplaymaindownhint.tab.bytes` | 0,0% | 2 | 2 |
| ⬜ | `scratchticketactivity.tab.bytes` | 0,0% | 2 | 2 |
| ⬜ | `temple2chapter.tab.bytes` | 0,0% | 2 | 2 |
| ⬜ | `arrangementgamecontrol.tab.bytes` | 0,0% | 1 | 1 |
| ⬜ | `bagorganizeactivity.tab.bytes` | 0,0% | 1 | 1 |
| ⬜ | `christmastree.tab.bytes` | 0,0% | 1 | 1 |
| ⬜ | `colortableactivity.tab.bytes` | 0,0% | 1 | 1 |
| ⬜ | `colortableshop.tab.bytes` | 0,0% | 1 | 1 |
| ⬜ | `concertpreheatingactivity.tab.bytes` | 0,0% | 1 | 1 |
| ⬜ | `concertpreheatingstage.tab.bytes` | 0,0% | 1 | 1 |
| ⬜ | `coupletactivitybase.tab.bytes` | 0,0% | 1 | 1 |
| ⬜ | `foolsdayactivitybroadcast.tab.bytes` | 0,0% | 1 | 1 |
| ⬜ | `linearithmeticclientconfig.tab.bytes` | 0,0% | 1 | 1 |
| ⬜ | `luckytenantactivity.tab.bytes` | 0,0% | 1 | 1 |
| 🔄 | `luckytenantchesstype.tab.bytes` | 50,0% | 1 | 2 |
| ⬜ | `map1010101.tab.bytes` | 0,0% | 1 | 1 |
| ⬜ | `map1010301.tab.bytes` | 0,0% | 1 | 1 |
| ⬜ | `map2010101.tab.bytes` | 0,0% | 1 | 1 |
| ⬜ | `musicgameactivity.tab.bytes` | 0,0% | 1 | 1 |
| 🔄 | `newyearluckactivity.tab.bytes` | 50,0% | 1 | 2 |
| ⬜ | `pickflipactivity.tab.bytes` | 0,0% | 1 | 1 |
| ⬜ | `rhythmgamecontrol.tab.bytes` | 0,0% | 1 | 1 |
| ⬜ | `rpgmakergamerandomdialogbox.tab.bytes` | 0,0% | 1 | 1 |
| ⬜ | `temple2activity.tab.bytes` | 0,0% | 1 | 1 |
| ⬜ | `templefairactivity.tab.bytes` | 0,0% | 1 | 1 |
| ⬜ | `whitevalentinesdayconfig.tab.bytes` | 0,0% | 1 | 1 |

</details>

<details><summary><code>modos/statussyncfight.json</code>: 626 tabela(s) com pendências</summary>

| | Tabela | % | Pendentes | Total |
|---|---|---:|---:|---:|
| ⬜ | `sceneobjectbase.tab.bytes` | 0,0% | 350 | 350 |
| ⬜ | `levelnpcbase.tab.bytes` | 0,0% | 294 | 294 |
| ⬜ | `sceneobjecttexts_4021.tab.bytes` | 0,0% | 237 | 237 |
| ⬜ | `sceneobjecttexts_6003.tab.bytes` | 0,0% | 201 | 201 |
| ⬜ | `fightguidestepdlc.tab.bytes` | 0,0% | 182 | 182 |
| ⬜ | `sceneobjecttexts_1.tab.bytes` | 0,0% | 167 | 167 |
| ⬜ | `sceneobjecttexts_6006.tab.bytes` | 0,0% | 167 | 167 |
| ⬜ | `sceneobjecttexts_6005.tab.bytes` | 0,0% | 163 | 163 |
| ⬜ | `dramaskipdialog.tab.bytes` | 0,0% | 161 | 161 |
| ⬜ | `sceneobjecttexts_6004.tab.bytes` | 0,0% | 160 | 160 |
| ⬜ | `sceneobjecttexts_6002.tab.bytes` | 0,0% | 123 | 123 |
| 🔄 | `part.tab.bytes` | 36,6% | 111 | 175 |
| ⬜ | `npctext_4021.tab.bytes` | 0,0% | 94 | 94 |
| ⬜ | `partroulette.tab.bytes` | 0,0% | 92 | 92 |
| ⬜ | `sceneobjecttexts_4027.tab.bytes` | 0,0% | 77 | 77 |
| ⬜ | `sceneobjecttexts_2.tab.bytes` | 0,0% | 71 | 71 |
| ⬜ | `fightguidesteprelinkcommentary.tab.bytes` | 0,0% | 61 | 61 |
| ⬜ | `dramalines_drama_1001_011.tab.bytes` | 0,0% | 58 | 58 |
| ⬜ | `sceneobjecttexts_4026.tab.bytes` | 0,0% | 58 | 58 |
| 🔄 | `sceneobjecttexts_6001.tab.bytes` | 34,5% | 57 | 87 |
| ⬜ | `dramalines_drama_7003_010.tab.bytes` | 0,0% | 54 | 54 |
| ⬜ | `sceneobjecttexts_4019.tab.bytes` | 0,0% | 51 | 51 |
| 🔄 | `dramalines_drama200122.tab.bytes` | 23,4% | 49 | 64 |
| ⬜ | `dramalines_drama200502.tab.bytes` | 0,0% | 47 | 47 |
| ⬜ | `dramalines_drama_2016_003.tab.bytes` | 0,0% | 45 | 45 |
| 🔄 | `dramalines_drama200104.tab.bytes` | 2,3% | 43 | 44 |
| ⬜ | `dramalines_drama_2009_003.tab.bytes` | 0,0% | 43 | 43 |
| ⬜ | `dramalines_drama_1001_020.tab.bytes` | 0,0% | 42 | 42 |
| ⬜ | `fightguidesteprelinkimagevideo.tab.bytes` | 0,0% | 42 | 42 |
| 🔄 | `sceneobjecttexts_1001.tab.bytes` | 25,0% | 42 | 56 |
| ⬜ | `dramalines_drama_2016_007.tab.bytes` | 0,0% | 41 | 41 |
| 🔄 | `npctext_4006.tab.bytes` | 59,4% | 41 | 101 |
| 🔄 | `dramalines_drama_1001_013.tab.bytes` | 2,4% | 40 | 41 |
| ⬜ | `dlctiptext.tab.bytes` | 0,0% | 39 | 39 |
| ⬜ | `dramalines_drama60010125.tab.bytes` | 0,0% | 38 | 38 |
| ⬜ | `dramalines_drama_2014_002.tab.bytes` | 0,0% | 38 | 38 |
| ⬜ | `dramalines_drama_302002.tab.bytes` | 0,0% | 38 | 38 |
| ⬜ | `sceneobjecttexts_4009.tab.bytes` | 0,0% | 38 | 38 |
| ⬜ | `sceneobjecttexts_4029.tab.bytes` | 0,0% | 38 | 38 |
| 🔄 | `dramalines_drama_2015_001.tab.bytes` | 24,5% | 37 | 49 |
| ⬜ | `dramalines_drama302004.tab.bytes` | 0,0% | 36 | 36 |
| ⬜ | `dramalines_drama_2007_002.tab.bytes` | 0,0% | 36 | 36 |
| ⬜ | `dramalines_drama_2007_003.tab.bytes` | 0,0% | 36 | 36 |
| ⬜ | `npctext_600106.tab.bytes` | 0,0% | 36 | 36 |
| ⬜ | `dramalines_drama302001.tab.bytes` | 0,0% | 35 | 35 |
| ⬜ | `dramalines_drama_1001_003.tab.bytes` | 0,0% | 35 | 35 |
| ⬜ | `dramalines_drama_2009_002.tab.bytes` | 0,0% | 35 | 35 |
| ⬜ | `dramalines_drama_3018_002.tab.bytes` | 0,0% | 35 | 35 |
| 🔄 | `dramalines_drama200402.tab.bytes` | 19,0% | 34 | 42 |
| 🔄 | `dramalines_drama_1001_045.tab.bytes` | 8,1% | 34 | 37 |
| ⬜ | `dramalines_drama_2016_001.tab.bytes` | 0,0% | 34 | 34 |
| ⬜ | `dramalines_drama_302001.tab.bytes` | 0,0% | 34 | 34 |
| ⬜ | `dramalines_drama_1001_006.tab.bytes` | 0,0% | 33 | 33 |
| ⬜ | `sceneobjecttexts_4012.tab.bytes` | 0,0% | 33 | 33 |
| 🔄 | `dramalines_drama_1001_010.tab.bytes` | 8,6% | 32 | 35 |
| ⬜ | `dramalines_drama_1002_006.tab.bytes` | 0,0% | 31 | 31 |
| 🔄 | `dramalines_drama200114.tab.bytes` | 11,8% | 30 | 34 |
| ⬜ | `dramalines_drama_1001_025.tab.bytes` | 0,0% | 30 | 30 |
| ⬜ | `dramalines_drama_1001_028.tab.bytes` | 0,0% | 30 | 30 |
| ⬜ | `dramalines_drama_2015_006.tab.bytes` | 0,0% | 30 | 30 |
| ⬜ | `dramalines_drama_2016_006.tab.bytes` | 0,0% | 30 | 30 |
| ⬜ | `mappintext_4006.tab.bytes` | 0,0% | 30 | 30 |
| 🔄 | `dramalines_drama200120.tab.bytes` | 27,5% | 29 | 40 |
| 🔄 | `dramalines_drama_1002_004.tab.bytes` | 3,3% | 29 | 30 |
| 🔄 | `dramalines_drama_200306.tab.bytes` | 35,6% | 29 | 45 |
| ⬜ | `dramalines_drama_2011_001.tab.bytes` | 0,0% | 29 | 29 |
| ⬜ | `dramalines_drama_3027_001.tab.bytes` | 0,0% | 29 | 29 |
| ⬜ | `dramalines_quest_302701.tab.bytes` | 0,0% | 29 | 29 |
| ⬜ | `dramalines_quest_6066.tab.bytes` | 0,0% | 29 | 29 |
| ⬜ | `sceneobjecttexts_6007.tab.bytes` | 0,0% | 29 | 29 |
| 🔄 | `dramalines_drama200129.tab.bytes` | 24,3% | 28 | 37 |
| ⬜ | `dramalines_drama_1001_021.tab.bytes` | 0,0% | 28 | 28 |
| ⬜ | `dramalines_dramanpc2100010.tab.bytes` | 0,0% | 28 | 28 |
| ⬜ | `relinkskilltips.tab.bytes` | 0,0% | 28 | 28 |
| ⬜ | `dramalines_drama200103.tab.bytes` | 0,0% | 27 | 27 |
| ⬜ | `dramalines_drama_1001_007.tab.bytes` | 0,0% | 27 | 27 |
| ⬜ | `dramalines_drama_1001_019.tab.bytes` | 0,0% | 27 | 27 |
| ⬜ | `dramalines_drama_5008.tab.bytes` | 0,0% | 27 | 27 |
| ⬜ | `dramalines_dramanpcselena8000104.tab.bytes` | 0,0% | 27 | 27 |
| 🔄 | `dramalines_drama200112.tab.bytes` | 29,7% | 26 | 37 |
| ⬜ | `dramalines_drama_1001_032.tab.bytes` | 0,0% | 26 | 26 |
| 🔄 | `dramalines_drama_3025_007.tab.bytes` | 27,8% | 26 | 36 |
| ⬜ | `dramalines_drama200101.tab.bytes` | 0,0% | 25 | 25 |
| 🔄 | `dramalines_drama_200310.tab.bytes` | 16,7% | 25 | 30 |
| ⬜ | `dramalines_drama_2016_005.tab.bytes` | 0,0% | 25 | 25 |
| ⬜ | `dramalines_dramanpclee8000103.tab.bytes` | 0,0% | 25 | 25 |
| ⬜ | `sceneobjecttexts_4.tab.bytes` | 0,0% | 25 | 25 |
| 🔄 | `dramalines_drama_200205.tab.bytes` | 11,1% | 24 | 27 |
| ⬜ | `dramalines_drama_2006_04.tab.bytes` | 0,0% | 24 | 24 |
| ⬜ | `dramalines_drama_1001_026.tab.bytes` | 0,0% | 23 | 23 |
| ⬜ | `dramalines_drama_200207.tab.bytes` | 0,0% | 23 | 23 |
| ⬜ | `dramalines_drama_2013_002.tab.bytes` | 0,0% | 23 | 23 |
| ⬜ | `dramalines_drama_7003_017.tab.bytes` | 0,0% | 23 | 23 |
| 🔄 | `dramalines_dramanpc2200015.tab.bytes` | 34,3% | 23 | 35 |
| ⬜ | `dramalines_dramanpcliv8000109.tab.bytes` | 0,0% | 23 | 23 |
| ⬜ | `interactoptiontype.tab.bytes` | 0,0% | 23 | 23 |
| 🔄 | `questtext_1001.tab.bytes` | 20,7% | 23 | 29 |
| ⬜ | `sceneobjecttexts_2001.tab.bytes` | 0,0% | 23 | 23 |
| ⬜ | `dramalines_deamanpctest1.tab.bytes` | 0,0% | 22 | 22 |
| 🔄 | `dramalines_drama_1001_035.tab.bytes` | 37,1% | 22 | 35 |
| 🔄 | `dramalines_drama_2015_005.tab.bytes` | 24,1% | 22 | 29 |
| ⬜ | `dramalines_dramanpcnanami8000108.tab.bytes` | 0,0% | 22 | 22 |
| ⬜ | `fightrolltheatre.tab.bytes` | 0,0% | 22 | 22 |
| ⬜ | `dramalines_drama200118.tab.bytes` | 0,0% | 21 | 21 |
| ⬜ | `dramalines_drama60010134.tab.bytes` | 0,0% | 21 | 21 |
| ⬜ | `dramalines_drama_1001_002.tab.bytes` | 0,0% | 21 | 21 |
| 🔄 | `dramalines_drama_1001_036.tab.bytes` | 30,0% | 21 | 30 |
| ⬜ | `dramalines_dramanpcqu8000107.tab.bytes` | 0,0% | 21 | 21 |
| ⬜ | `dramalines_drama60010124.tab.bytes` | 0,0% | 20 | 20 |
| 🔄 | `dramalines_drama_3004_006.tab.bytes` | 35,5% | 20 | 31 |
| ⬜ | `dramalines_drama_7003_001.tab.bytes` | 0,0% | 20 | 20 |
| ⬜ | `fightrollrelink.tab.bytes` | 0,0% | 20 | 20 |
| 🔄 | `uibufficon.tab.bytes` | 52,4% | 20 | 42 |
| ⬜ | `dramaimagetachie.tab.bytes` | 0,0% | 19 | 19 |
| ⬜ | `dramalines_drama200401.tab.bytes` | 0,0% | 19 | 19 |
| 🔄 | `dramalines_drama_1001_012.tab.bytes` | 24,0% | 19 | 25 |
| ⬜ | `dramalines_drama_1002_002.tab.bytes` | 0,0% | 19 | 19 |
| ⬜ | `dramalines_drama_1002_012.tab.bytes` | 0,0% | 19 | 19 |
| 🔄 | `dramalines_drama_200206.tab.bytes` | 9,5% | 19 | 21 |
| ⬜ | `dramalines_drama_7001_001.tab.bytes` | 0,0% | 19 | 19 |
| 🔄 | `dramalines_drama_7003_014.tab.bytes` | 24,0% | 19 | 25 |
| 🔄 | `dramalines_drama_7003_021.tab.bytes` | 20,8% | 19 | 24 |
| 🔄 | `dramalines_dramanpc2100018.tab.bytes` | 34,5% | 19 | 29 |
| ⬜ | `dramalines_dramanpc9000309.tab.bytes` | 0,0% | 19 | 19 |
| ⬜ | `npctext_4041.tab.bytes` | 0,0% | 19 | 19 |
| 🔄 | `dramalines_drama200107.tab.bytes` | 10,0% | 18 | 20 |
| 🔄 | `dramalines_drama200108.tab.bytes` | 21,7% | 18 | 23 |
| ⬜ | `dramalines_drama200130.tab.bytes` | 0,0% | 18 | 18 |
| ⬜ | `dramalines_drama200501.tab.bytes` | 0,0% | 18 | 18 |
| 🔄 | `dramalines_drama60010126.tab.bytes` | 40,0% | 18 | 30 |
| ⬜ | `dramalines_drama_1001_005.tab.bytes` | 0,0% | 18 | 18 |
| ⬜ | `dramalines_drama_1001_039.tab.bytes` | 0,0% | 18 | 18 |
| ⬜ | `dramalines_drama_7003_005.tab.bytes` | 0,0% | 18 | 18 |
| ⬜ | `dramalines_dramanpc2900024.tab.bytes` | 0,0% | 18 | 18 |
| ⬜ | `dramalines_dramanpc9000207.tab.bytes` | 0,0% | 18 | 18 |
| ⬜ | `dramalines_dramanpcvera8000105.tab.bytes` | 0,0% | 18 | 18 |
| ⬜ | `dramalines_drama200109.tab.bytes` | 0,0% | 17 | 17 |
| 🔄 | `dramalines_drama_3027_001_new.tab.bytes` | 41,4% | 17 | 29 |
| ⬜ | `dramalines_dramanpckarenina8000102.tab.bytes` | 0,0% | 17 | 17 |
| 🔄 | `npctext_500107.tab.bytes` | 10,5% | 17 | 19 |
| ⬜ | `sceneobjectmapshowinfos_6001.tab.bytes` | 0,0% | 17 | 17 |
| ⬜ | `dramalines_drama60010107.tab.bytes` | 0,0% | 16 | 16 |
| ⬜ | `dramalines_drama60010135.tab.bytes` | 0,0% | 16 | 16 |
| ⬜ | `dramalines_drama_1001_018.tab.bytes` | 0,0% | 16 | 16 |
| ⬜ | `dramalines_drama_1001_027.tab.bytes` | 0,0% | 16 | 16 |
| ⬜ | `dramalines_drama_1001_029.tab.bytes` | 0,0% | 16 | 16 |
| ⬜ | `dramalines_drama_1001_044.tab.bytes` | 0,0% | 16 | 16 |
| ⬜ | `dramalines_drama_200305.tab.bytes` | 0,0% | 16 | 16 |
| 🔄 | `dramalines_drama_200311.tab.bytes` | 36,0% | 16 | 25 |
| ⬜ | `dramalines_drama_2009_001.tab.bytes` | 0,0% | 16 | 16 |
| 🔄 | `dramalines_drama_3005_005.tab.bytes` | 23,8% | 16 | 21 |
| ⬜ | `dramalines_dramanpc9000209.tab.bytes` | 0,0% | 16 | 16 |
| ⬜ | `dramalines_dramanpcbianca8000101.tab.bytes` | 0,0% | 16 | 16 |
| ⬜ | `sceneobjecttexts_200101.tab.bytes` | 0,0% | 16 | 16 |
| ⬜ | `sceneobjecttexts_4011.tab.bytes` | 0,0% | 16 | 16 |
| ⬜ | `dramalines_drama_2006_02.tab.bytes` | 0,0% | 15 | 15 |
| ⬜ | `dramalines_drama_2015_002.tab.bytes` | 0,0% | 15 | 15 |
| 🔄 | `dramalines_drama_3005_002.tab.bytes` | 40,0% | 15 | 25 |
| 🔄 | `dramalines_drama_3005_004.tab.bytes` | 42,3% | 15 | 26 |
| 🔄 | `dramalines_drama_3025_006.tab.bytes` | 25,0% | 15 | 20 |
| 🔄 | `dramalines_dramanpc2100005.tab.bytes` | 31,8% | 15 | 22 |
| ⬜ | `dramalines_dramanpc9000201.tab.bytes` | 0,0% | 15 | 15 |
| ⬜ | `dramalines_dramanpc9000211.tab.bytes` | 0,0% | 15 | 15 |
| ⬜ | `dramalines_drama60010136.tab.bytes` | 0,0% | 14 | 14 |
| ⬜ | `dramalines_drama_1001_014.tab.bytes` | 0,0% | 14 | 14 |
| ⬜ | `dramalines_drama_1001_017.tab.bytes` | 0,0% | 14 | 14 |
| 🔄 | `dramalines_drama_1001_042.tab.bytes` | 44,0% | 14 | 25 |
| ⬜ | `dramalines_drama_1002_010.tab.bytes` | 0,0% | 14 | 14 |
| 🔄 | `dramalines_drama_200307.tab.bytes` | 33,3% | 14 | 21 |
| 🔄 | `dramalines_drama_3004_002.tab.bytes` | 36,4% | 14 | 22 |
| ⬜ | `dramalines_drama_3016_001.tab.bytes` | 0,0% | 14 | 14 |
| ⬜ | `dramalines_drama_3016_007.tab.bytes` | 0,0% | 14 | 14 |
| ⬜ | `dramalines_drama_7003_012.tab.bytes` | 0,0% | 14 | 14 |
| 🔄 | `dramalines_drama_7003_022.tab.bytes` | 39,1% | 14 | 23 |
| ⬜ | `dramalines_dramanpc2900009.tab.bytes` | 0,0% | 14 | 14 |
| ⬜ | `dramalines_dramanpc2900013.tab.bytes` | 0,0% | 14 | 14 |
| ⬜ | `dramalines_dramanpc9000116.tab.bytes` | 0,0% | 14 | 14 |
| ⬜ | `dramalines_dramanpc9000312.tab.bytes` | 0,0% | 14 | 14 |
| ⬜ | `mappintext_6001.tab.bytes` | 0,0% | 14 | 14 |
| ⬜ | `npctext_600103.tab.bytes` | 0,0% | 14 | 14 |
| ⬜ | `questtext_5001.tab.bytes` | 0,0% | 14 | 14 |
| ⬜ | `questtext_5002.tab.bytes` | 0,0% | 14 | 14 |
| ⬜ | `questtext_5003.tab.bytes` | 0,0% | 14 | 14 |
| ⬜ | `questtext_5004.tab.bytes` | 0,0% | 14 | 14 |
| ⬜ | `questtext_5005.tab.bytes` | 0,0% | 14 | 14 |
| ⬜ | `questtext_5006.tab.bytes` | 0,0% | 14 | 14 |
| ⬜ | `questtext_5007.tab.bytes` | 0,0% | 14 | 14 |
| 🔄 | `dramalines_drama60010127.tab.bytes` | 48,0% | 13 | 25 |
| ⬜ | `dramalines_drama_1001_031.tab.bytes` | 0,0% | 13 | 13 |
| 🔄 | `dramalines_drama_1001_037.tab.bytes` | 35,0% | 13 | 20 |
| ⬜ | `dramalines_drama_1001_043.tab.bytes` | 0,0% | 13 | 13 |
| ⬜ | `dramalines_drama_1002_011.tab.bytes` | 0,0% | 13 | 13 |
| 🔄 | `dramalines_drama_200312.tab.bytes` | 27,8% | 13 | 18 |
| ⬜ | `dramalines_drama_2012_005.tab.bytes` | 0,0% | 13 | 13 |
| ⬜ | `dramalines_drama_3015_005.tab.bytes` | 0,0% | 13 | 13 |
| ⬜ | `dramalines_drama_3018_001.tab.bytes` | 0,0% | 13 | 13 |
| ⬜ | `dramalines_drama_3018_003.tab.bytes` | 0,0% | 13 | 13 |
| ⬜ | `dramalines_drama_3025_001.tab.bytes` | 0,0% | 13 | 13 |
| 🔄 | `dramalines_dramanpc2300012.tab.bytes` | 38,1% | 13 | 21 |
| 🔄 | `dramalines_dramanpc2300016.tab.bytes` | 38,1% | 13 | 21 |
| ⬜ | `dramalines_dramanpc2900023.tab.bytes` | 0,0% | 13 | 13 |
| ⬜ | `dramalines_dramanpclucia8000106.tab.bytes` | 0,0% | 13 | 13 |
| 🔄 | `npctext_500105.tab.bytes` | 31,6% | 13 | 19 |
| ⬜ | `dramaintertitledialog.tab.bytes` | 0,0% | 12 | 12 |
| ⬜ | `dramalines_drama_1001_004.tab.bytes` | 0,0% | 12 | 12 |
| ⬜ | `dramalines_drama_200203.tab.bytes` | 0,0% | 12 | 12 |
| ⬜ | `dramalines_drama_200209.tab.bytes` | 0,0% | 12 | 12 |
| ⬜ | `dramalines_drama_2012_004.tab.bytes` | 0,0% | 12 | 12 |
| 🔄 | `dramalines_drama_2016_002.tab.bytes` | 25,0% | 12 | 16 |
| ⬜ | `dramalines_drama_300902.tab.bytes` | 0,0% | 12 | 12 |
| ⬜ | `dramalines_drama_301202.tab.bytes` | 0,0% | 12 | 12 |
| ⬜ | `dramalines_drama_3013_003.tab.bytes` | 0,0% | 12 | 12 |
| ⬜ | `dramalines_drama_3025_003.tab.bytes` | 0,0% | 12 | 12 |
| ⬜ | `dramalines_drama_7003_013.tab.bytes` | 0,0% | 12 | 12 |
| ⬜ | `dramalines_dramanpc2100006.tab.bytes` | 0,0% | 12 | 12 |
| ⬜ | `dramalines_dramanpc2100014.tab.bytes` | 0,0% | 12 | 12 |
| 🔄 | `dramalines_dramanpc2400011.tab.bytes` | 36,8% | 12 | 19 |
| ⬜ | `dramalines_dramanpc9000021.tab.bytes` | 0,0% | 12 | 12 |
| ⬜ | `dramalines_dramanpc9000023.tab.bytes` | 0,0% | 12 | 12 |
| ⬜ | `dramalines_dramanpc9000305.tab.bytes` | 0,0% | 12 | 12 |
| 🔄 | `dramalines_drama200102.tab.bytes` | 50,0% | 11 | 22 |
| 🔄 | `dramalines_drama60010122.tab.bytes` | 38,9% | 11 | 18 |
| ⬜ | `dramalines_drama_1001_015.tab.bytes` | 0,0% | 11 | 11 |
| 🔄 | `dramalines_drama_1002_008.tab.bytes` | 42,1% | 11 | 19 |
| 🔄 | `dramalines_drama_200317.tab.bytes` | 15,4% | 11 | 13 |
| ⬜ | `dramalines_drama_2007_001.tab.bytes` | 0,0% | 11 | 11 |
| ⬜ | `dramalines_drama_2012_002.tab.bytes` | 0,0% | 11 | 11 |
| ⬜ | `dramalines_drama_2012_006.tab.bytes` | 0,0% | 11 | 11 |
| ⬜ | `dramalines_drama_2014_004.tab.bytes` | 0,0% | 11 | 11 |
| ⬜ | `dramalines_drama_300903.tab.bytes` | 0,0% | 11 | 11 |
| ⬜ | `dramalines_drama_3012001.tab.bytes` | 0,0% | 11 | 11 |
| ⬜ | `dramalines_drama_301203.tab.bytes` | 0,0% | 11 | 11 |
| ⬜ | `dramalines_drama_3014_003.tab.bytes` | 0,0% | 11 | 11 |
| ⬜ | `dramalines_drama_3019_002.tab.bytes` | 0,0% | 11 | 11 |
| ⬜ | `dramalines_drama_3025_002.tab.bytes` | 0,0% | 11 | 11 |
| 🔄 | `dramalines_drama_7003_029.tab.bytes` | 42,1% | 11 | 19 |
| ⬜ | `dramalines_drama_wanshi003.tab.bytes` | 0,0% | 11 | 11 |
| 🔄 | `dramalines_dramanpc2300002.tab.bytes` | 38,9% | 11 | 18 |
| 🔄 | `dramalines_dramanpc2900025.tab.bytes` | 31,2% | 11 | 16 |
| ⬜ | `dramalines_dramanpc9000205.tab.bytes` | 0,0% | 11 | 11 |
| 🔄 | `dramalines_dramanpc9000210.tab.bytes` | 26,7% | 11 | 15 |
| ⬜ | `mechanism.tab.bytes` | 0,0% | 11 | 11 |
| ⬜ | `dramalines_drama200106.tab.bytes` | 0,0% | 10 | 10 |
| 🔄 | `dramalines_drama60010128.tab.bytes` | 44,4% | 10 | 18 |
| 🔄 | `dramalines_drama60010129.tab.bytes` | 50,0% | 10 | 20 |
| 🔄 | `dramalines_drama60010130.tab.bytes` | 37,5% | 10 | 16 |
| 🔄 | `dramalines_drama_200304.tab.bytes` | 41,2% | 10 | 17 |
| ⬜ | `dramalines_drama_2015_004.tab.bytes` | 0,0% | 10 | 10 |
| 🔄 | `dramalines_drama_3004_001.tab.bytes` | 44,4% | 10 | 18 |
| ⬜ | `dramalines_drama_3016_004.tab.bytes` | 0,0% | 10 | 10 |
| ⬜ | `dramalines_drama_3017_006.tab.bytes` | 0,0% | 10 | 10 |
| ⬜ | `dramalines_drama_3025_004.tab.bytes` | 0,0% | 10 | 10 |
| 🔄 | `dramalines_drama_3027_005.tab.bytes` | 44,4% | 10 | 18 |
| 🔄 | `dramalines_drama_3027_005_new.tab.bytes` | 44,4% | 10 | 18 |
| ⬜ | `dramalines_drama_7003_020.tab.bytes` | 0,0% | 10 | 10 |
| 🔄 | `dramalines_dramanpc2400010.tab.bytes` | 37,5% | 10 | 16 |
| ⬜ | `dramalines_dramanpc9000014.tab.bytes` | 0,0% | 10 | 10 |
| 🔄 | `dramalines_dramanpc9000108.tab.bytes` | 37,5% | 10 | 16 |
| ⬜ | `dramalines_dramanpc9000206.tab.bytes` | 0,0% | 10 | 10 |
| ⬜ | `dramalines_dramanpc9000304.tab.bytes` | 0,0% | 10 | 10 |
| ⬜ | `mousehuntertext.tab.bytes` | 0,0% | 10 | 10 |
| 🔄 | `dramalines_drama60010112.tab.bytes` | 30,8% | 9 | 13 |
| 🔄 | `dramalines_drama60010114.tab.bytes` | 50,0% | 9 | 18 |
| 🔄 | `dramalines_drama60010115.tab.bytes` | 50,0% | 9 | 18 |
| 🔄 | `dramalines_drama60010133.tab.bytes` | 25,0% | 9 | 12 |
| 🔄 | `dramalines_drama_1001_041.tab.bytes` | 35,7% | 9 | 14 |
| ⬜ | `dramalines_drama_200303.tab.bytes` | 0,0% | 9 | 9 |
| 🔄 | `dramalines_drama_200315.tab.bytes` | 35,7% | 9 | 14 |
| ⬜ | `dramalines_drama_2006_03.tab.bytes` | 0,0% | 9 | 9 |
| 🔄 | `dramalines_drama_3004_003.tab.bytes` | 40,0% | 9 | 15 |
| 🔄 | `dramalines_drama_3005_001.tab.bytes` | 40,0% | 9 | 15 |
| 🔄 | `dramalines_drama_3005_006.tab.bytes` | 43,8% | 9 | 16 |
| ⬜ | `dramalines_drama_300704.tab.bytes` | 0,0% | 9 | 9 |
| ⬜ | `dramalines_drama_300904.tab.bytes` | 0,0% | 9 | 9 |
| ⬜ | `dramalines_drama_301201.tab.bytes` | 0,0% | 9 | 9 |
| ⬜ | `dramalines_drama_3017_002.tab.bytes` | 0,0% | 9 | 9 |
| ⬜ | `dramalines_drama_3017_003.tab.bytes` | 0,0% | 9 | 9 |
| ⬜ | `dramalines_drama_3019_001.tab.bytes` | 0,0% | 9 | 9 |
| ⬜ | `dramalines_drama_3027_003.tab.bytes` | 0,0% | 9 | 9 |
| 🔄 | `dramalines_drama_3027_006.tab.bytes` | 43,8% | 9 | 16 |
| 🔄 | `dramalines_drama_3027_006_new.tab.bytes` | 43,8% | 9 | 16 |
| ⬜ | `dramalines_drama_7003_006.tab.bytes` | 0,0% | 9 | 9 |
| ⬜ | `dramalines_drama_wanshi001.tab.bytes` | 0,0% | 9 | 9 |
| ⬜ | `dramalines_drama_wanshi002.tab.bytes` | 0,0% | 9 | 9 |
| 🔄 | `dramalines_dramanpc2100007.tab.bytes` | 40,0% | 9 | 15 |
| ⬜ | `dramalines_dramanpc2300008.tab.bytes` | 0,0% | 9 | 9 |
| 🔄 | `dramalines_dramanpc2900021.tab.bytes` | 35,7% | 9 | 14 |
| 🔄 | `dramalines_dramanpc9000025.tab.bytes` | 43,8% | 9 | 16 |
| ⬜ | `dramalines_dramanpc9000109.tab.bytes` | 0,0% | 9 | 9 |
| 🔄 | `dramalines_dramanpc9000118.tab.bytes` | 43,8% | 9 | 16 |
| 🔄 | `dramalines_dramanpc9000301.tab.bytes` | 43,8% | 9 | 16 |
| ⬜ | `dramalines_dramanpc9000303.tab.bytes` | 0,0% | 9 | 9 |
| ⬜ | `dramalines_dramanpc9000308.tab.bytes` | 0,0% | 9 | 9 |
| ⬜ | `dramalines_quest_302703.tab.bytes` | 0,0% | 9 | 9 |
| 🔄 | `mappintext_5001.tab.bytes` | 25,0% | 9 | 12 |
| ⬜ | `npctext_4012.tab.bytes` | 0,0% | 9 | 9 |
| ⬜ | `dramalines_drama200105.tab.bytes` | 0,0% | 8 | 8 |
| 🔄 | `dramalines_drama200113.tab.bytes` | 20,0% | 8 | 10 |
| 🔄 | `dramalines_drama200125.tab.bytes` | 38,5% | 8 | 13 |
| ⬜ | `dramalines_drama200132.tab.bytes` | 0,0% | 8 | 8 |
| ⬜ | `dramalines_drama60010101.tab.bytes` | 0,0% | 8 | 8 |
| ⬜ | `dramalines_drama60010116.tab.bytes` | 0,0% | 8 | 8 |
| 🔄 | `dramalines_drama60010123.tab.bytes` | 52,9% | 8 | 17 |
| 🔄 | `dramalines_drama_1001_001.tab.bytes` | 11,1% | 8 | 9 |
| ⬜ | `dramalines_drama_1001_016.tab.bytes` | 0,0% | 8 | 8 |
| 🔄 | `dramalines_drama_1002_003.tab.bytes` | 42,9% | 8 | 14 |
| ⬜ | `dramalines_drama_200208.tab.bytes` | 0,0% | 8 | 8 |
| ⬜ | `dramalines_drama_200302.tab.bytes` | 0,0% | 8 | 8 |
| ⬜ | `dramalines_drama_2012_007.tab.bytes` | 0,0% | 8 | 8 |
| ⬜ | `dramalines_drama_2013_001.tab.bytes` | 0,0% | 8 | 8 |
| 🔄 | `dramalines_drama_3004_005.tab.bytes` | 42,9% | 8 | 14 |
| ⬜ | `dramalines_drama_7003_003.tab.bytes` | 0,0% | 8 | 8 |
| ⬜ | `dramalines_drama_7003_007.tab.bytes` | 0,0% | 8 | 8 |
| 🔄 | `dramalines_drama_artscene_005.tab.bytes` | 38,5% | 8 | 13 |
| 🔄 | `dramalines_dramanpc2100003.tab.bytes` | 27,3% | 8 | 11 |
| 🔄 | `dramalines_dramanpc2900004.tab.bytes` | 50,0% | 8 | 16 |
| 🔄 | `dramalines_dramanpc2900022.tab.bytes` | 33,3% | 8 | 12 |
| 🔄 | `dramalines_dramanpc9000102.tab.bytes` | 33,3% | 8 | 12 |
| ⬜ | `dramalines_dramanpc9000204.tab.bytes` | 0,0% | 8 | 8 |
| ⬜ | `dramalines_dramanpc9000208.tab.bytes` | 0,0% | 8 | 8 |
| ⬜ | `mousehunteritem.tab.bytes` | 0,0% | 8 | 8 |
| ⬜ | `npctext_500106.tab.bytes` | 0,0% | 8 | 8 |
| ⬜ | `questtext_4037.tab.bytes` | 0,0% | 8 | 8 |
| 🔄 | `questtext_4040.tab.bytes` | 20,0% | 8 | 10 |
| ⬜ | `sceneobjecttexts_2012.tab.bytes` | 0,0% | 8 | 8 |
| 🔄 | `dramalines_drama60010103.tab.bytes` | 30,0% | 7 | 10 |
| 🔄 | `dramalines_drama60010106.tab.bytes` | 36,4% | 7 | 11 |
| ⬜ | `dramalines_drama60010109.tab.bytes` | 0,0% | 7 | 7 |
| 🔄 | `dramalines_drama60010113.tab.bytes` | 22,2% | 7 | 9 |
| ⬜ | `dramalines_drama_1002_007.tab.bytes` | 0,0% | 7 | 7 |
| 🔄 | `dramalines_drama_1002_025.tab.bytes` | 50,0% | 7 | 14 |
| ⬜ | `dramalines_drama_200204.tab.bytes` | 0,0% | 7 | 7 |
| ⬜ | `dramalines_drama_200309.tab.bytes` | 0,0% | 7 | 7 |
| 🔄 | `dramalines_drama_200314.tab.bytes` | 41,7% | 7 | 12 |
| ⬜ | `dramalines_drama_2012_008.tab.bytes` | 0,0% | 7 | 7 |
| ⬜ | `dramalines_drama_301204.tab.bytes` | 0,0% | 7 | 7 |
| ⬜ | `dramalines_drama_3014_002.tab.bytes` | 0,0% | 7 | 7 |
| ⬜ | `dramalines_drama_3015_001.tab.bytes` | 0,0% | 7 | 7 |
| ⬜ | `dramalines_drama_3015_003.tab.bytes` | 0,0% | 7 | 7 |
| ⬜ | `dramalines_drama_3016_003.tab.bytes` | 0,0% | 7 | 7 |
| ⬜ | `dramalines_drama_3016_005.tab.bytes` | 0,0% | 7 | 7 |
| ⬜ | `dramalines_drama_3016_006.tab.bytes` | 0,0% | 7 | 7 |
| ⬜ | `dramalines_drama_3017_004.tab.bytes` | 0,0% | 7 | 7 |
| 🔄 | `dramalines_drama_3025_005.tab.bytes` | 30,0% | 7 | 10 |
| ⬜ | `dramalines_drama_3025_009.tab.bytes` | 0,0% | 7 | 7 |
| 🔄 | `dramalines_drama_3027_002.tab.bytes` | 41,7% | 7 | 12 |
| 🔄 | `dramalines_drama_3027_002_new.tab.bytes` | 41,7% | 7 | 12 |
| ⬜ | `dramalines_drama_artscene_001.tab.bytes` | 0,0% | 7 | 7 |
| ⬜ | `dramalines_drama_artscene_002.tab.bytes` | 0,0% | 7 | 7 |
| 🔄 | `dramalines_dramanpc2200017.tab.bytes` | 36,4% | 7 | 11 |
| 🔄 | `dramalines_dramanpc2200022.tab.bytes` | 36,4% | 7 | 11 |
| 🔄 | `dramalines_dramanpc2900002.tab.bytes` | 41,7% | 7 | 12 |
| ⬜ | `dramalines_dramanpc2900012.tab.bytes` | 0,0% | 7 | 7 |
| 🔄 | `dramalines_dramanpc9000019.tab.bytes` | 36,4% | 7 | 11 |
| 🔄 | `dramalines_dramanpc9000114.tab.bytes` | 36,4% | 7 | 11 |
| 🔄 | `dramalines_dramanpc9000117.tab.bytes` | 41,7% | 7 | 12 |
| 🔄 | `dramalines_dramanpc9000202.tab.bytes` | 41,7% | 7 | 12 |
| 🔄 | `dramalines_dramanpc9000214.tab.bytes` | 41,7% | 7 | 12 |
| 🔄 | `dramalines_dramanpc9000302.tab.bytes` | 50,0% | 7 | 14 |
| ⬜ | `dramalines_dramanpc9000306.tab.bytes` | 0,0% | 7 | 7 |
| 🔄 | `dramalines_dramanpc9000313.tab.bytes` | 41,7% | 7 | 12 |
| 🔄 | `dramalines_dramanpc9000314.tab.bytes` | 50,0% | 7 | 14 |
| ⬜ | `npctext_13.tab.bytes` | 0,0% | 7 | 7 |
| ⬜ | `partaccumulativetype.tab.bytes` | 0,0% | 7 | 7 |
| ⬜ | `questtext_2004.tab.bytes` | 0,0% | 7 | 7 |
| ⬜ | `questtext_2005.tab.bytes` | 0,0% | 7 | 7 |
| 🔄 | `sceneobjecttexts_2003.tab.bytes` | 46,2% | 7 | 13 |
| ⬜ | `dramalines_drama200117.tab.bytes` | 0,0% | 6 | 6 |
| ⬜ | `dramalines_drama200128.tab.bytes` | 0,0% | 6 | 6 |
| ⬜ | `dramalines_drama302002.tab.bytes` | 0,0% | 6 | 6 |
| ⬜ | `dramalines_drama302003.tab.bytes` | 0,0% | 6 | 6 |
| ⬜ | `dramalines_drama50001.tab.bytes` | 0,0% | 6 | 6 |
| 🔄 | `dramalines_drama60010102.tab.bytes` | 33,3% | 6 | 9 |
| 🔄 | `dramalines_drama60010104.tab.bytes` | 25,0% | 6 | 8 |
| ⬜ | `dramalines_drama60010140.tab.bytes` | 0,0% | 6 | 6 |
| ⬜ | `dramalines_drama60010141.tab.bytes` | 0,0% | 6 | 6 |
| ⬜ | `dramalines_drama_1001_038.tab.bytes` | 0,0% | 6 | 6 |
| ⬜ | `dramalines_drama_1002_005.tab.bytes` | 0,0% | 6 | 6 |
| 🔄 | `dramalines_drama_200316.tab.bytes` | 33,3% | 6 | 9 |
| ⬜ | `dramalines_drama_2012_001.tab.bytes` | 0,0% | 6 | 6 |
| ⬜ | `dramalines_drama_2013_003.tab.bytes` | 0,0% | 6 | 6 |
| ⬜ | `dramalines_drama_2015_011.tab.bytes` | 0,0% | 6 | 6 |
| ⬜ | `dramalines_drama_300603.tab.bytes` | 0,0% | 6 | 6 |
| ⬜ | `dramalines_drama_300901.tab.bytes` | 0,0% | 6 | 6 |
| ⬜ | `dramalines_drama_301001.tab.bytes` | 0,0% | 6 | 6 |
| ⬜ | `dramalines_drama_3013_001.tab.bytes` | 0,0% | 6 | 6 |
| ⬜ | `dramalines_drama_3013_002.tab.bytes` | 0,0% | 6 | 6 |
| ⬜ | `dramalines_drama_3015_006.tab.bytes` | 0,0% | 6 | 6 |
| ⬜ | `dramalines_drama_3017_001.tab.bytes` | 0,0% | 6 | 6 |
| ⬜ | `dramalines_drama_3017_005.tab.bytes` | 0,0% | 6 | 6 |
| ⬜ | `dramalines_drama_5001_001.tab.bytes` | 0,0% | 6 | 6 |
| ⬜ | `dramalines_drama_5002_001.tab.bytes` | 0,0% | 6 | 6 |
| ⬜ | `dramalines_drama_7003_004.tab.bytes` | 0,0% | 6 | 6 |
| 🔄 | `dramalines_drama_7003_028.tab.bytes` | 50,0% | 6 | 12 |
| 🔄 | `dramalines_drama_artscene_007.tab.bytes` | 33,3% | 6 | 9 |
| ⬜ | `dramalines_drama_nietiya_2.tab.bytes` | 0,0% | 6 | 6 |
| ⬜ | `dramalines_drama_vera003.tab.bytes` | 0,0% | 6 | 6 |
| ⬜ | `dramalines_drama_vera004.tab.bytes` | 0,0% | 6 | 6 |
| 🔄 | `dramalines_dramanpc2900006.tab.bytes` | 25,0% | 6 | 8 |
| 🔄 | `dramalines_dramanpc9000008.tab.bytes` | 33,3% | 6 | 9 |
| ⬜ | `dramalines_dramanpc9000016.tab.bytes` | 0,0% | 6 | 6 |
| ⬜ | `dramalines_dramanpc9000027.tab.bytes` | 0,0% | 6 | 6 |
| 🔄 | `dramalines_dramanpc9000103.tab.bytes` | 33,3% | 6 | 9 |
| 🔄 | `dramalines_dramanpc9000120.tab.bytes` | 40,0% | 6 | 10 |
| 🔄 | `dramalines_dramanpc9000203.tab.bytes` | 40,0% | 6 | 10 |
| 🔄 | `dramalines_dramanpc9000311.tab.bytes` | 33,3% | 6 | 9 |
| ⬜ | `levelconditiontipdesc.tab.bytes` | 0,0% | 6 | 6 |
| ⬜ | `npctext_4009.tab.bytes` | 0,0% | 6 | 6 |
| ⬜ | `npctext_4019.tab.bytes` | 0,0% | 6 | 6 |
| ⬜ | `npctext_4029.tab.bytes` | 0,0% | 6 | 6 |
| ⬜ | `questtext_2018.tab.bytes` | 0,0% | 6 | 6 |
| ⬜ | `questtext_30201.tab.bytes` | 0,0% | 6 | 6 |
| 🔄 | `questtext_4041.tab.bytes` | 14,3% | 6 | 7 |
| ⬜ | `sceneobjecttexts_4038.tab.bytes` | 0,0% | 6 | 6 |
| 🔄 | `sceneobjecttexts_5001.tab.bytes` | 90,0% | 6 | 60 |
| 🔄 | `sceneobjecttexts_500107.tab.bytes` | 40,0% | 6 | 10 |
| ⬜ | `dramalines_drama200110.tab.bytes` | 0,0% | 5 | 5 |
| ⬜ | `dramalines_drama200119.tab.bytes` | 0,0% | 5 | 5 |
| 🔄 | `dramalines_drama60010105.tab.bytes` | 37,5% | 5 | 8 |
| 🔄 | `dramalines_drama60010121.tab.bytes` | 50,0% | 5 | 10 |
| 🔄 | `dramalines_drama60010132.tab.bytes` | 37,5% | 5 | 8 |
| ⬜ | `dramalines_drama60010137.tab.bytes` | 0,0% | 5 | 5 |
| ⬜ | `dramalines_drama60010138.tab.bytes` | 0,0% | 5 | 5 |
| ⬜ | `dramalines_drama60010139.tab.bytes` | 0,0% | 5 | 5 |
| ⬜ | `dramalines_drama60010142.tab.bytes` | 0,0% | 5 | 5 |
| 🔄 | `dramalines_drama60010144.tab.bytes` | 37,5% | 5 | 8 |
| ⬜ | `dramalines_drama_1001_030.tab.bytes` | 0,0% | 5 | 5 |
| 🔄 | `dramalines_drama_1001_034.tab.bytes` | 37,5% | 5 | 8 |
| ⬜ | `dramalines_drama_1001_040.tab.bytes` | 0,0% | 5 | 5 |
| ⬜ | `dramalines_drama_1002_017.tab.bytes` | 0,0% | 5 | 5 |
| ⬜ | `dramalines_drama_1002_018.tab.bytes` | 0,0% | 5 | 5 |
| 🔄 | `dramalines_drama_1002_026.tab.bytes` | 37,5% | 5 | 8 |
| ⬜ | `dramalines_drama_2014_003.tab.bytes` | 0,0% | 5 | 5 |
| ⬜ | `dramalines_drama_2016_004.tab.bytes` | 0,0% | 5 | 5 |
| ⬜ | `dramalines_drama_3004_004.tab.bytes` | 0,0% | 5 | 5 |
| ⬜ | `dramalines_drama_300602.tab.bytes` | 0,0% | 5 | 5 |
| ⬜ | `dramalines_drama_300604.tab.bytes` | 0,0% | 5 | 5 |
| ⬜ | `dramalines_drama_301003.tab.bytes` | 0,0% | 5 | 5 |
| ⬜ | `dramalines_drama_3015_004.tab.bytes` | 0,0% | 5 | 5 |
| ⬜ | `dramalines_drama_3016_002.tab.bytes` | 0,0% | 5 | 5 |
| ⬜ | `dramalines_drama_3027_004.tab.bytes` | 0,0% | 5 | 5 |
| 🔄 | `dramalines_drama_artscene_004.tab.bytes` | 37,5% | 5 | 8 |
| 🔄 | `dramalines_dramanpc2900010.tab.bytes` | 50,0% | 5 | 10 |
| ⬜ | `dramalines_dramanpc9000004.tab.bytes` | 0,0% | 5 | 5 |
| ⬜ | `dramalines_dramanpc9000005.tab.bytes` | 0,0% | 5 | 5 |
| 🔄 | `dramalines_dramanpc9000007.tab.bytes` | 37,5% | 5 | 8 |
| 🔄 | `dramalines_dramanpc9000012.tab.bytes` | 37,5% | 5 | 8 |
| ⬜ | `dramalines_dramanpc9000017.tab.bytes` | 0,0% | 5 | 5 |
| 🔄 | `dramalines_dramanpc9000024.tab.bytes` | 37,5% | 5 | 8 |
| ⬜ | `dramalines_dramanpc9000101.tab.bytes` | 0,0% | 5 | 5 |
| 🔄 | `dramalines_dramanpc9000104.tab.bytes` | 37,5% | 5 | 8 |
| ⬜ | `dramalines_dramanpc9000110.tab.bytes` | 0,0% | 5 | 5 |
| 🔄 | `dramalines_dramanpc9000115.tab.bytes` | 50,0% | 5 | 10 |
| 🔄 | `dramalines_dramanpc9000307.tab.bytes` | 37,5% | 5 | 8 |
| ⬜ | `dramalines_dramanpc9000310.tab.bytes` | 0,0% | 5 | 5 |
| ⬜ | `fightrollbuff.tab.bytes` | 0,0% | 5 | 5 |
| ⬜ | `scene_main.tab.bytes` | 0,0% | 5 | 5 |
| ⬜ | `sceneobjecttexts_4001.tab.bytes` | 0,0% | 5 | 5 |
| ⬜ | `sceneobjecttexts_500106.tab.bytes` | 0,0% | 5 | 5 |
| ⬜ | `dramacommunication.tab.bytes` | 0,0% | 4 | 4 |
| ⬜ | `dramalines_drama200100.tab.bytes` | 0,0% | 4 | 4 |
| ⬜ | `dramalines_drama302005.tab.bytes` | 0,0% | 4 | 4 |
| ⬜ | `dramalines_drama60010111.tab.bytes` | 0,0% | 4 | 4 |
| 🔄 | `dramalines_drama60010117.tab.bytes` | 50,0% | 4 | 8 |
| ⬜ | `dramalines_drama60010118.tab.bytes` | 0,0% | 4 | 4 |
| ⬜ | `dramalines_drama60010119.tab.bytes` | 0,0% | 4 | 4 |
| ⬜ | `dramalines_drama60010131.tab.bytes` | 0,0% | 4 | 4 |
| ⬜ | `dramalines_drama60010143.tab.bytes` | 0,0% | 4 | 4 |
| ⬜ | `dramalines_drama60010145.tab.bytes` | 0,0% | 4 | 4 |
| 🔄 | `dramalines_drama_1001_008.tab.bytes` | 33,3% | 4 | 6 |
| 🔄 | `dramalines_drama_1002_015.tab.bytes` | 50,0% | 4 | 8 |
| 🔄 | `dramalines_drama_200313.tab.bytes` | 50,0% | 4 | 8 |
| ⬜ | `dramalines_drama_2011_002.tab.bytes` | 0,0% | 4 | 4 |
| ⬜ | `dramalines_drama_2012_003.tab.bytes` | 0,0% | 4 | 4 |
| ⬜ | `dramalines_drama_2013_004.tab.bytes` | 0,0% | 4 | 4 |
| ⬜ | `dramalines_drama_300601.tab.bytes` | 0,0% | 4 | 4 |
| ⬜ | `dramalines_drama_300701.tab.bytes` | 0,0% | 4 | 4 |
| ⬜ | `dramalines_drama_300702.tab.bytes` | 0,0% | 4 | 4 |
| ⬜ | `dramalines_drama_300705.tab.bytes` | 0,0% | 4 | 4 |
| ⬜ | `dramalines_drama_301004.tab.bytes` | 0,0% | 4 | 4 |
| ⬜ | `dramalines_drama_301005.tab.bytes` | 0,0% | 4 | 4 |
| 🔄 | `dramalines_drama_3014_001.tab.bytes` | 20,0% | 4 | 5 |
| ⬜ | `dramalines_drama_3025_010.tab.bytes` | 0,0% | 4 | 4 |
| ⬜ | `dramalines_drama_7003_008.tab.bytes` | 0,0% | 4 | 4 |
| 🔄 | `dramalines_drama_7003_023.tab.bytes` | 50,0% | 4 | 8 |
| ⬜ | `dramalines_drama_artscene_010.tab.bytes` | 0,0% | 4 | 4 |
| ⬜ | `dramalines_drama_effect.tab.bytes` | 0,0% | 4 | 4 |
| ⬜ | `dramalines_drama_vera001.tab.bytes` | 0,0% | 4 | 4 |
| ⬜ | `dramalines_drama_vera002.tab.bytes` | 0,0% | 4 | 4 |
| ⬜ | `dramalines_dramanpc9000003.tab.bytes` | 0,0% | 4 | 4 |
| ⬜ | `dramalines_dramanpc9000006.tab.bytes` | 0,0% | 4 | 4 |
| 🔄 | `dramalines_dramanpc9000009.tab.bytes` | 33,3% | 4 | 6 |
| ⬜ | `dramalines_dramanpc9000010.tab.bytes` | 0,0% | 4 | 4 |
| 🔄 | `dramalines_dramanpc9000011.tab.bytes` | 33,3% | 4 | 6 |
| ⬜ | `dramalines_dramanpc9000013.tab.bytes` | 0,0% | 4 | 4 |
| 🔄 | `dramalines_dramanpc9000015.tab.bytes` | 42,9% | 4 | 7 |
| 🔄 | `dramalines_dramanpc9000018.tab.bytes` | 50,0% | 4 | 8 |
| ⬜ | `dramalines_dramanpc9000212.tab.bytes` | 0,0% | 4 | 4 |
| ⬜ | `dramalines_liptest.tab.bytes` | 0,0% | 4 | 4 |
| ⬜ | `dramaspinetachie.tab.bytes` | 0,0% | 4 | 4 |
| 🔄 | `npctext_3002.tab.bytes` | 20,0% | 4 | 5 |
| 🔄 | `npctext_6001.tab.bytes` | 55,6% | 4 | 9 |
| ⬜ | `npctext_6002.tab.bytes` | 0,0% | 4 | 4 |
| ⬜ | `npctext_6003.tab.bytes` | 0,0% | 4 | 4 |
| ⬜ | `npctext_6004.tab.bytes` | 0,0% | 4 | 4 |
| ⬜ | `npctext_6005.tab.bytes` | 0,0% | 4 | 4 |
| ⬜ | `npctext_6006.tab.bytes` | 0,0% | 4 | 4 |
| ⬜ | `npctext_6007.tab.bytes` | 0,0% | 4 | 4 |
| 🔄 | `questtext_2016.tab.bytes` | 20,0% | 4 | 5 |
| ⬜ | `questtext_4024.tab.bytes` | 0,0% | 4 | 4 |
| 🔄 | `sceneobjecttexts_4034.tab.bytes` | 33,3% | 4 | 6 |
| ⬜ | `config.tab.bytes` | 0,0% | 3 | 3 |
| ⬜ | `dramalines_drama200127.tab.bytes` | 0,0% | 3 | 3 |
| ⬜ | `dramalines_drama201201.tab.bytes` | 0,0% | 3 | 3 |
| 🔄 | `dramalines_drama60010110.tab.bytes` | 40,0% | 3 | 5 |
| ⬜ | `dramalines_drama_200308.tab.bytes` | 0,0% | 3 | 3 |
| ⬜ | `dramalines_drama_2014_001.tab.bytes` | 0,0% | 3 | 3 |
| 🔄 | `dramalines_drama_2015_010.tab.bytes` | 50,0% | 3 | 6 |
| ⬜ | `dramalines_drama_300703.tab.bytes` | 0,0% | 3 | 3 |
| ⬜ | `dramalines_drama_301002.tab.bytes` | 0,0% | 3 | 3 |
| ⬜ | `dramalines_drama_3013_004.tab.bytes` | 0,0% | 3 | 3 |
| ⬜ | `dramalines_drama_3015_002.tab.bytes` | 0,0% | 3 | 3 |
| ⬜ | `dramalines_drama_7003_011.tab.bytes` | 0,0% | 3 | 3 |
| ⬜ | `dramalines_drama_artscene_009.tab.bytes` | 0,0% | 3 | 3 |
| ⬜ | `dramalines_drama_wanshi004.tab.bytes` | 0,0% | 3 | 3 |
| ⬜ | `dramalines_drama_wanshi005.tab.bytes` | 0,0% | 3 | 3 |
| ⬜ | `dramalines_drama_wanshi006.tab.bytes` | 0,0% | 3 | 3 |
| 🔄 | `dramalines_dramanpc2300001.tab.bytes` | 50,0% | 3 | 6 |
| ⬜ | `dramalines_dramanpc800099.tab.bytes` | 0,0% | 3 | 3 |
| 🔄 | `dramalines_dramanpc9000001.tab.bytes` | 40,0% | 3 | 5 |
| ⬜ | `dramalines_dramanpc9000002.tab.bytes` | 0,0% | 3 | 3 |
| 🔄 | `dramalines_dramanpc9000022.tab.bytes` | 25,0% | 3 | 4 |
| ⬜ | `dramalines_dramanpc9000105.tab.bytes` | 0,0% | 3 | 3 |
| 🔄 | `dramalines_dramanpc9000111.tab.bytes` | 40,0% | 3 | 5 |
| ⬜ | `dramalines_dramanpc9000112.tab.bytes` | 0,0% | 3 | 3 |
| ⬜ | `dramalines_dramanpc9000113.tab.bytes` | 0,0% | 3 | 3 |
| ⬜ | `dramalines_dramanpc9000119.tab.bytes` | 0,0% | 3 | 3 |
| ⬜ | `dramalines_quest_6066_02.tab.bytes` | 0,0% | 3 | 3 |
| ⬜ | `fightguidesteprelinkconversation.tab.bytes` | 0,0% | 3 | 3 |
| ⬜ | `fightguidesteprelinktips.tab.bytes` | 0,0% | 3 | 3 |
| ⬜ | `mousehuntertiptext.tab.bytes` | 0,0% | 3 | 3 |
| 🔄 | `npctext_4040.tab.bytes` | 82,4% | 3 | 17 |
| 🔄 | `scanplusbescannedactorinfo.tab.bytes` | 81,2% | 3 | 16 |
| 🔄 | `sceneobjecttexts_1002.tab.bytes` | 75,0% | 3 | 12 |
| ⬜ | `sceneobjecttexts_4007.tab.bytes` | 0,0% | 3 | 3 |
| ⬜ | `sceneobjecttexts_4030.tab.bytes` | 0,0% | 3 | 3 |
| 🔄 | `sceneobjecttexts_4036.tab.bytes` | 40,0% | 3 | 5 |
| 🔄 | `sceneobjecttexts_4041.tab.bytes` | 70,0% | 3 | 10 |
| 🔄 | `sceneobjecttexts_600102.tab.bytes` | 40,0% | 3 | 5 |
| ⬜ | `sceneobjecttexts_9002.tab.bytes` | 0,0% | 3 | 3 |
| ⬜ | `dramalines_drama200116.tab.bytes` | 0,0% | 2 | 2 |
| ⬜ | `dramalines_drama200126.tab.bytes` | 0,0% | 2 | 2 |
| ⬜ | `dramalines_drama200131.tab.bytes` | 0,0% | 2 | 2 |
| ⬜ | `dramalines_drama_1001_009.tab.bytes` | 0,0% | 2 | 2 |
| ⬜ | `dramalines_drama_1001_033.tab.bytes` | 0,0% | 2 | 2 |
| 🔄 | `dramalines_drama_1002_009.tab.bytes` | 50,0% | 2 | 4 |
| ⬜ | `dramalines_drama_2006_05.tab.bytes` | 0,0% | 2 | 2 |
| ⬜ | `dramalines_drama_2015_007.tab.bytes` | 0,0% | 2 | 2 |
| 🔄 | `dramalines_drama_3005_003.tab.bytes` | 50,0% | 2 | 4 |
| ⬜ | `dramalines_drama_3018_005.tab.bytes` | 0,0% | 2 | 2 |
| 🔄 | `dramalines_drama_3025_102.tab.bytes` | 50,0% | 2 | 4 |
| ⬜ | `dramalines_drama_7001_003.tab.bytes` | 0,0% | 2 | 2 |
| ⬜ | `dramalines_drama_7003_009.tab.bytes` | 0,0% | 2 | 2 |
| ⬜ | `dramalines_drama_7003_016.tab.bytes` | 0,0% | 2 | 2 |
| 🔄 | `dramalines_drama_7003_027.tab.bytes` | 50,0% | 2 | 4 |
| ⬜ | `dramalines_drama_artscene_006.tab.bytes` | 0,0% | 2 | 2 |
| 🔄 | `dramalines_drama_artscene_008.tab.bytes` | 50,0% | 2 | 4 |
| ⬜ | `dramalines_drama_artscene_011.tab.bytes` | 0,0% | 2 | 2 |
| ⬜ | `dramalines_dramanpc9000106.tab.bytes` | 0,0% | 2 | 2 |
| ⬜ | `dramalines_dramanpc9000107.tab.bytes` | 0,0% | 2 | 2 |
| ⬜ | `mappintext_500106.tab.bytes` | 0,0% | 2 | 2 |
| 🔄 | `npctext_1002.tab.bytes` | 88,9% | 2 | 18 |
| ⬜ | `npctext_4038.tab.bytes` | 0,0% | 2 | 2 |
| 🔄 | `npctext_7003.tab.bytes` | 71,4% | 2 | 7 |
| 🔄 | `questtext_4039.tab.bytes` | 50,0% | 2 | 4 |
| ⬜ | `sceneobjecttexts_4002.tab.bytes` | 0,0% | 2 | 2 |
| ⬜ | `sceneobjecttexts_4024.tab.bytes` | 0,0% | 2 | 2 |
| 🔄 | `sceneobjecttexts_7003.tab.bytes` | 77,8% | 2 | 9 |
| ⬜ | `sceneobjecttexts_9001.tab.bytes` | 0,0% | 2 | 2 |
| ⬜ | `dramalines_drama60010108.tab.bytes` | 0,0% | 1 | 1 |
| ⬜ | `dramalines_drama60010120.tab.bytes` | 0,0% | 1 | 1 |
| ⬜ | `dramalines_drama_1002_001.tab.bytes` | 0,0% | 1 | 1 |
| ⬜ | `dramalines_drama_1002_021.tab.bytes` | 0,0% | 1 | 1 |
| ⬜ | `dramalines_drama_2006_01.tab.bytes` | 0,0% | 1 | 1 |
| ⬜ | `dramalines_drama_3018_004.tab.bytes` | 0,0% | 1 | 1 |
| ⬜ | `dramalines_drama_3025_011.tab.bytes` | 0,0% | 1 | 1 |
| ⬜ | `dramalines_drama_600103_01.tab.bytes` | 0,0% | 1 | 1 |
| ⬜ | `dramalines_drama_7003_015.tab.bytes` | 0,0% | 1 | 1 |
| ⬜ | `dramalines_drama_7003_024.tab.bytes` | 0,0% | 1 | 1 |
| ⬜ | `dramalines_drama_7003_025.tab.bytes` | 0,0% | 1 | 1 |
| ⬜ | `dramalines_drama_7003_026.tab.bytes` | 0,0% | 1 | 1 |
| ⬜ | `dramalines_drama_artscene_003.tab.bytes` | 0,0% | 1 | 1 |
| ⬜ | `dramalines_drama_artscene_012.tab.bytes` | 0,0% | 1 | 1 |
| ⬜ | `dramalines_dramanpc9000020.tab.bytes` | 0,0% | 1 | 1 |
| ⬜ | `dramalines_dramanpc9000213.tab.bytes` | 0,0% | 1 | 1 |
| 🔄 | `npctext_1001.tab.bytes` | 93,3% | 1 | 15 |
| ⬜ | `npctext_2006.tab.bytes` | 0,0% | 1 | 1 |
| ⬜ | `npctext_2016.tab.bytes` | 0,0% | 1 | 1 |
| ⬜ | `npctext_4002.tab.bytes` | 0,0% | 1 | 1 |
| ⬜ | `npctext_4004.tab.bytes` | 0,0% | 1 | 1 |
| ⬜ | `npctext_4007.tab.bytes` | 0,0% | 1 | 1 |
| ⬜ | `npctext_4011.tab.bytes` | 0,0% | 1 | 1 |
| ⬜ | `npctext_4024.tab.bytes` | 0,0% | 1 | 1 |
| 🔄 | `questtext_2006.tab.bytes` | 50,0% | 1 | 2 |
| ⬜ | `questtext_3006.tab.bytes` | 0,0% | 1 | 1 |
| ⬜ | `questtext_3007.tab.bytes` | 0,0% | 1 | 1 |
| ⬜ | `questtext_3008.tab.bytes` | 0,0% | 1 | 1 |
| ⬜ | `questtext_3012.tab.bytes` | 0,0% | 1 | 1 |
| ⬜ | `questtext_30131.tab.bytes` | 0,0% | 1 | 1 |
| ⬜ | `questtext_3014.tab.bytes` | 0,0% | 1 | 1 |
| ⬜ | `questtext_30141.tab.bytes` | 0,0% | 1 | 1 |
| ⬜ | `questtext_30151.tab.bytes` | 0,0% | 1 | 1 |
| ⬜ | `questtext_3016.tab.bytes` | 0,0% | 1 | 1 |
| ⬜ | `questtext_30161.tab.bytes` | 0,0% | 1 | 1 |
| ⬜ | `questtext_3018.tab.bytes` | 0,0% | 1 | 1 |
| ⬜ | `questtext_3019.tab.bytes` | 0,0% | 1 | 1 |
| ⬜ | `questtext_302001.tab.bytes` | 0,0% | 1 | 1 |
| ⬜ | `questtext_6004.tab.bytes` | 0,0% | 1 | 1 |
| 🔄 | `sceneobjecttexts_2007.tab.bytes` | 75,0% | 1 | 4 |
| ⬜ | `sceneobjecttexts_2013.tab.bytes` | 0,0% | 1 | 1 |
| 🔄 | `sceneobjecttexts_4010.tab.bytes` | 97,5% | 1 | 40 |
| 🔄 | `sceneobjecttexts_4044.tab.bytes` | 80,0% | 1 | 5 |
| ⬜ | `sceneobjecttexts_5003.tab.bytes` | 0,0% | 1 | 1 |
| ⬜ | `sceneobjecttexts_600106.tab.bytes` | 0,0% | 1 | 1 |
| ⬜ | `sceneobjecttexts_90006.tab.bytes` | 0,0% | 1 | 1 |
| ⬜ | `sceneobjecttexts_90009.tab.bytes` | 0,0% | 1 | 1 |

</details>

<details><summary><code>modos/dormitory.json</code>: 17 tabela(s) com pendências</summary>

| | Tabela | % | Pendentes | Total |
|---|---|---:|---:|---:|
| ⬜ | `furniture.tab.bytes` | 0,0% | 2.012 | 2.012 |
| ⬜ | `furniturereward.tab.bytes` | 0,0% | 1.003 | 1.003 |
| ⬜ | `dormcharacterrecovery.tab.bytes` | 0,0% | 480 | 480 |
| 🔄 | `questfiledetail.tab.bytes` | 33,5% | 342 | 514 |
| ⬜ | `quest.tab.bytes` | 0,0% | 322 | 322 |
| 🔄 | `dormcharacterstyle.tab.bytes` | 7,9% | 175 | 190 |
| ⬜ | `furnituresuit.tab.bytes` | 0,0% | 92 | 92 |
| ⬜ | `furnitureadditionalattr.tab.bytes` | 0,0% | 78 | 78 |
| ⬜ | `questannouncerdetail.tab.bytes` | 0,0% | 52 | 52 |
| ⬜ | `dormpetbehaviour.tab.bytes` | 0,0% | 34 | 34 |
| ⬜ | `dormtemplate.tab.bytes` | 0,0% | 34 | 34 |
| ⬜ | `dormcharacterreward.tab.bytes` | 0,0% | 18 | 18 |
| ⬜ | `dormshowevent.tab.bytes` | 0,0% | 8 | 8 |
| ⬜ | `dormfurnituretagtype.tab.bytes` | 0,0% | 5 | 5 |
| ⬜ | `dormbgm.tab.bytes` | 0,0% | 4 | 4 |
| ⬜ | `dormcharactermood.tab.bytes` | 0,0% | 2 | 2 |
| ⬜ | `dormtemplategroup.tab.bytes` | 0,0% | 2 | 2 |

</details>

<details><summary><code>modos/theatre3.json</code>: 25 tabela(s) com pendências</summary>

| | Tabela | % | Pendentes | Total |
|---|---|---:|---:|---:|
| 🔄 | `theatre3event.tab.bytes` | 64,8% | 1.188 | 3.379 |
| ⬜ | `theatre3equip.tab.bytes` | 0,0% | 677 | 677 |
| ⬜ | `theatre3item.tab.bytes` | 0,0% | 638 | 638 |
| 🔄 | `theatre3fightnode.tab.bytes` | 46,4% | 613 | 1.143 |
| 🔄 | `theatre3characterending.tab.bytes` | 25,0% | 354 | 472 |
| ⬜ | `theatre3equipsuit.tab.bytes` | 0,0% | 225 | 225 |
| 🔄 | `theatre3nodeshop.tab.bytes` | 22,8% | 98 | 127 |
| ⬜ | `theatre3gold.tab.bytes` | 0,0% | 70 | 70 |
| 🔄 | `theatre3strengthentree.tab.bytes` | 36,8% | 60 | 95 |
| ⬜ | `theatre3itembox.tab.bytes` | 0,0% | 50 | 50 |
| ⬜ | `theatre3chapter.tab.bytes` | 0,0% | 42 | 42 |
| ⬜ | `theatre3qubituptxt.tab.bytes` | 0,0% | 36 | 36 |
| ⬜ | `theatre3clientconfig.tab.bytes` | 0,0% | 35 | 35 |
| ⬜ | `theatre3qubiteffect.tab.bytes` | 0,0% | 27 | 27 |
| ⬜ | `theatre3equipbox.tab.bytes` | 0,0% | 22 | 22 |
| ⬜ | `theatre3qubitlevel.tab.bytes` | 0,0% | 18 | 18 |
| ⬜ | `theatre3ending.tab.bytes` | 0,0% | 16 | 16 |
| ⬜ | `theatre3difficulty.tab.bytes` | 0,0% | 12 | 12 |
| ⬜ | `theatre3settlefactor.tab.bytes` | 0,0% | 12 | 12 |
| ⬜ | `theatre3effectgroupdesc.tab.bytes` | 0,0% | 8 | 8 |
| ⬜ | `theatre3itemtype.tab.bytes` | 0,0% | 7 | 7 |
| ⬜ | `theatre3chaptergroup.tab.bytes` | 0,0% | 4 | 4 |
| ⬜ | `theatre3charactergroup.tab.bytes` | 0,0% | 3 | 3 |
| ⬜ | `theatre3equipsuittype.tab.bytes` | 0,0% | 3 | 3 |
| ⬜ | `theatre3task.tab.bytes` | 0,0% | 2 | 2 |

</details>

<details><summary><code>modos/theatre5.json</code>: 23 tabela(s) com pendências</summary>

| | Tabela | % | Pendentes | Total |
|---|---|---:|---:|---:|
| 🔄 | `theatre5pveevent.tab.bytes` | 33,2% | 1.698 | 2.543 |
| 🔄 | `theatre5item.tab.bytes` | 1,3% | 881 | 893 |
| ⬜ | `theatre5pvededuceclue.tab.bytes` | 0,0% | 403 | 403 |
| ⬜ | `theatre5pvededucequestion.tab.bytes` | 0,0% | 225 | 225 |
| ⬜ | `theatre5pvescenechat.tab.bytes` | 0,0% | 156 | 156 |
| ⬜ | `theatre5pveeventoption.tab.bytes` | 0,0% | 93 | 93 |
| ⬜ | `theatre5clientconfig.tab.bytes` | 0,0% | 84 | 84 |
| ⬜ | `theatre5story.tab.bytes` | 0,0% | 82 | 82 |
| ⬜ | `theatre5pvefight.tab.bytes` | 0,0% | 77 | 77 |
| ⬜ | `theatre5missioncondition.tab.bytes` | 0,0% | 70 | 70 |
| ⬜ | `theatre5pvestorylinecontent.tab.bytes` | 0,0% | 55 | 55 |
| ⬜ | `theatre5config.tab.bytes` | 0,0% | 47 | 47 |
| ⬜ | `theatre5mission.tab.bytes` | 0,0% | 38 | 38 |
| ⬜ | `theatre5character.tab.bytes` | 0,0% | 32 | 32 |
| ⬜ | `theatre5shop.tab.bytes` | 0,0% | 17 | 17 |
| ⬜ | `theatre5itemtag.tab.bytes` | 0,0% | 13 | 13 |
| ⬜ | `theatre5rank.tab.bytes` | 0,0% | 13 | 13 |
| ⬜ | `theatre5pveending.tab.bytes` | 0,0% | 12 | 12 |
| ⬜ | `theatre5shopnpcchat.tab.bytes` | 0,0% | 7 | 7 |
| ⬜ | `theatre5attrshow.tab.bytes` | 0,0% | 6 | 6 |
| ⬜ | `theatre5itemkeyword.tab.bytes` | 0,0% | 5 | 5 |
| 🔄 | `theatre5currency.tab.bytes` | 20,0% | 4 | 5 |
| ⬜ | `theatre5pvestoryline.tab.bytes` | 0,0% | 1 | 1 |

</details>

<details><summary><code>modos/roguesim.json</code>: 22 tabela(s) com pendências</summary>

| | Tabela | % | Pendentes | Total |
|---|---|---:|---:|---:|
| 🔄 | `roguesimevent.tab.bytes` | 29,6% | 774 | 1.100 |
| 🔄 | `roguesimbuff.tab.bytes` | 12,1% | 767 | 873 |
| 🔄 | `roguesimeventoption.tab.bytes` | 10,2% | 578 | 644 |
| 🔄 | `roguesimcitylevel.tab.bytes` | 12,0% | 285 | 324 |
| 🔄 | `roguesimprop.tab.bytes` | 2,6% | 227 | 233 |
| 🔄 | `roguesimillustrate.tab.bytes` | 21,5% | 183 | 233 |
| ⬜ | `roguesimtask.tab.bytes` | 0,0% | 170 | 170 |
| 🔄 | `roguesimlandform.tab.bytes` | 9,4% | 126 | 139 |
| ⬜ | `roguesimmainlevel.tab.bytes` | 0,0% | 123 | 123 |
| ⬜ | `roguesimtip.tab.bytes` | 0,0% | 56 | 56 |
| ⬜ | `roguesimarea.tab.bytes` | 0,0% | 50 | 50 |
| ⬜ | `roguesimterrain.tab.bytes` | 0,0% | 44 | 44 |
| ⬜ | `roguesimstage.tab.bytes` | 0,0% | 30 | 30 |
| 🔄 | `roguesimbuilding.tab.bytes` | 10,3% | 26 | 29 |
| ⬜ | `roguesimtoken.tab.bytes` | 0,0% | 18 | 18 |
| ⬜ | `roguesimloadingtips.tab.bytes` | 0,0% | 17 | 17 |
| ⬜ | `roguesimcommodity.tab.bytes` | 0,0% | 12 | 12 |
| ⬜ | `roguesimresource.tab.bytes` | 0,0% | 12 | 12 |
| ⬜ | `roguesimcommoditybubble.tab.bytes` | 0,0% | 11 | 11 |
| ⬜ | `roguesimscoretitle.tab.bytes` | 0,0% | 8 | 8 |
| ⬜ | `roguesimpropshowlabel.tab.bytes` | 0,0% | 5 | 5 |
| ⬜ | `roguesimactivity.tab.bytes` | 0,0% | 1 | 1 |

</details>

<details><summary><code>modos/trpg.json</code>: 23 tabela(s) com pendências</summary>

| | Tabela | % | Pendentes | Total |
|---|---|---:|---:|---:|
| 🔄 | `trpgmazecard.tab.bytes` | 8,5% | 2.512 | 2.745 |
| ⬜ | `trpgtarget.tab.bytes` | 0,0% | 268 | 268 |
| ⬜ | `trpgtruthroad.tab.bytes` | 0,0% | 187 | 187 |
| ⬜ | `trpgsecondmainstage.tab.bytes` | 0,0% | 115 | 115 |
| ⬜ | `trpgbuff.tab.bytes` | 0,0% | 106 | 106 |
| ⬜ | `trpgreward.tab.bytes` | 0,0% | 61 | 61 |
| ⬜ | `trpgmazelayer.tab.bytes` | 0,0% | 45 | 45 |
| ⬜ | `4.tab.bytes` | 0,0% | 30 | 30 |
| ⬜ | `trpgtruthroadgroup.tab.bytes` | 0,0% | 30 | 30 |
| 🔄 | `1.tab.bytes` | 13,0% | 20 | 23 |
| 🔄 | `2.tab.bytes` | 23,1% | 20 | 26 |
| 🔄 | `3.tab.bytes` | 23,1% | 20 | 26 |
| ⬜ | `trpgsecondarea.tab.bytes` | 0,0% | 19 | 19 |
| ⬜ | `trpgexamineactiontype.tab.bytes` | 0,0% | 17 | 17 |
| ⬜ | `trpgtargetlink.tab.bytes` | 0,0% | 15 | 15 |
| ⬜ | `trpgmaze.tab.bytes` | 0,0% | 14 | 14 |
| ⬜ | `trpgthirdarea.tab.bytes` | 0,0% | 11 | 11 |
| ⬜ | `trpgmainarea.tab.bytes` | 0,0% | 4 | 4 |
| ⬜ | `trpgrole.tab.bytes` | 0,0% | 4 | 4 |
| ⬜ | `trpgmemoirstory.tab.bytes` | 0,0% | 2 | 2 |
| ⬜ | `trpgpanelplottab.tab.bytes` | 0,0% | 2 | 2 |
| ⬜ | `trpgboss.tab.bytes` | 0,0% | 1 | 1 |
| ⬜ | `trpgexamineactiondifficult.tab.bytes` | 0,0% | 1 | 1 |

</details>

<details><summary><code>modos/bigworld.json</code>: 70 tabela(s) com pendências</summary>

| | Tabela | % | Pendentes | Total |
|---|---|---:|---:|---:|
| 🔄 | `sgcafecustomer.tab.bytes` | 2,5% | 579 | 594 |
| 🔄 | `sgstreetbuff.tab.bytes` | 13,6% | 204 | 236 |
| ⬜ | `bigworldtext.tab.bytes` | 0,0% | 188 | 188 |
| ⬜ | `sgstreetpromotion.tab.bytes` | 0,0% | 140 | 140 |
| ⬜ | `sgdronegamebehavior.tab.bytes` | 0,0% | 120 | 120 |
| 🔄 | `bigworldaimemory.tab.bytes` | 48,9% | 94 | 184 |
| ⬜ | `sgstreetfeedback.tab.bytes` | 0,0% | 94 | 94 |
| 🔄 | `sgdormfurniture.tab.bytes` | 31,7% | 84 | 123 |
| ⬜ | `sgdronegamestartarget.tab.bytes` | 0,0% | 84 | 84 |
| 🔄 | `sgstreetcustomereventemergency.tab.bytes` | 11,2% | 79 | 89 |
| 🔄 | `bigworldhelpcoursedetail.tab.bytes` | 34,6% | 68 | 104 |
| 🔄 | `sgstreettask.tab.bytes` | 9,4% | 58 | 64 |
| ⬜ | `sgstreetnews.tab.bytes` | 0,0% | 50 | 50 |
| ⬜ | `sgstreetbillboard.tab.bytes` | 0,0% | 40 | 40 |
| ⬜ | `bigworldguidecomplete.tab.bytes` | 0,0% | 39 | 39 |
| ⬜ | `bigworldguidegroup.tab.bytes` | 0,0% | 39 | 39 |
| 🔄 | `sgstreetstageres.tab.bytes` | 29,2% | 34 | 48 |
| 🔄 | `bigworlditem.tab.bytes` | 5,9% | 32 | 34 |
| ⬜ | `sgstreetshop.tab.bytes` | 0,0% | 32 | 32 |
| ⬜ | `sgcafeconfig.tab.bytes` | 0,0% | 26 | 26 |
| ⬜ | `sgdronegamestage.tab.bytes` | 0,0% | 22 | 22 |
| ⬜ | `sgstreetmascot.tab.bytes` | 0,0% | 22 | 22 |
| ⬜ | `sgcafebufflist.tab.bytes` | 0,0% | 20 | 20 |
| ⬜ | `sgstreetreview.tab.bytes` | 0,0% | 20 | 20 |
| ⬜ | `sgstreetgrapevine.tab.bytes` | 0,0% | 18 | 18 |
| ⬜ | `sgdormconfig.tab.bytes` | 0,0% | 17 | 17 |
| ⬜ | `sgcafestage.tab.bytes` | 0,0% | 16 | 16 |
| ⬜ | `bigworldphotographfilters.tab.bytes` | 0,0% | 15 | 15 |
| ⬜ | `sgdronegamedialogue.tab.bytes` | 0,0% | 14 | 14 |
| ⬜ | `sgdronegamedronedisplay.tab.bytes` | 0,0% | 14 | 14 |
| ⬜ | `bigworldmaparea.tab.bytes` | 0,0% | 13 | 13 |
| ⬜ | `bigworldvideoconfig.tab.bytes` | 0,0% | 11 | 11 |
| 🔄 | `bigworlddiypart.tab.bytes` | 72,2% | 10 | 36 |
| ⬜ | `bigworldsettype.tab.bytes` | 0,0% | 9 | 9 |
| ⬜ | `sgcafetag.tab.bytes` | 0,0% | 9 | 9 |
| ⬜ | `sgstreetshopattr.tab.bytes` | 0,0% | 9 | 9 |
| ⬜ | `sgdronegamechapter.tab.bytes` | 0,0% | 8 | 8 |
| 🔄 | `bigworldnews.tab.bytes` | 22,2% | 7 | 9 |
| ⬜ | `bigworldmapareagroup.tab.bytes` | 0,0% | 6 | 6 |
| ⬜ | `sgcafenpcshow.tab.bytes` | 0,0% | 6 | 6 |
| ⬜ | `sgstreetcustomerparam.tab.bytes` | 0,0% | 6 | 6 |
| ⬜ | `sgstreetinsideshopgrocerygoods.tab.bytes` | 0,0% | 6 | 6 |
| ⬜ | `sgstreetstage.tab.bytes` | 0,0% | 6 | 6 |
| 🔄 | `bigworldphotographactions.tab.bytes` | 37,5% | 5 | 8 |
| 🔄 | `sgdormfashion.tab.bytes` | 54,5% | 5 | 11 |
| ⬜ | `sgdronegameconfig.tab.bytes` | 0,0% | 5 | 5 |
| ⬜ | `bigworldactivity.tab.bytes` | 0,0% | 4 | 4 |
| ⬜ | `bigworldcoursecoregroup.tab.bytes` | 0,0% | 4 | 4 |
| 🔄 | `bigworldcoursetask.tab.bytes` | 88,9% | 4 | 36 |
| ⬜ | `scene_main_mapdata.tab.bytes` | 0,0% | 4 | 4 |
| ⬜ | `scene_main_mapdata_pc.tab.bytes` | 0,0% | 4 | 4 |
| ⬜ | `bigworldcourseversion.tab.bytes` | 0,0% | 3 | 3 |
| ⬜ | `bigworldmap.tab.bytes` | 0,0% | 3 | 3 |
| 🔄 | `bigworldtextdialog.tab.bytes` | 50,0% | 3 | 6 |
| ⬜ | `sgdormfurniturehandbooktype.tab.bytes` | 0,0% | 3 | 3 |
| ⬜ | `sgstreetinsideshopfoodchef.tab.bytes` | 0,0% | 3 | 3 |
| ⬜ | `skygardenheavyartilleryfiretext.tab.bytes` | 0,0% | 3 | 3 |
| 🔄 | `bigworldcoursecontent.tab.bytes` | 85,7% | 2 | 14 |
| 🔄 | `bigworldcoursecoreelement.tab.bytes` | 81,8% | 2 | 11 |
| ⬜ | `bigworlddiyoutfit.tab.bytes` | 0,0% | 2 | 2 |
| ⬜ | `bigworldmapoverview.tab.bytes` | 0,0% | 2 | 2 |
| ⬜ | `sgcafechapter.tab.bytes` | 0,0% | 2 | 2 |
| ⬜ | `sgdormarea.tab.bytes` | 0,0% | 2 | 2 |
| ⬜ | `bigworldopenfunctionmain.tab.bytes` | 0,0% | 1 | 1 |
| ⬜ | `relink02_qizi_mapdata.tab.bytes` | 0,0% | 1 | 1 |
| ⬜ | `relink02_qizi_mapdata_pc.tab.bytes` | 0,0% | 1 | 1 |
| ⬜ | `scene_atlantic_mapdata.tab.bytes` | 0,0% | 1 | 1 |
| ⬜ | `scene_atlantic_mapdata_pc.tab.bytes` | 0,0% | 1 | 1 |
| ⬜ | `sgcafeactivity.tab.bytes` | 0,0% | 1 | 1 |
| ⬜ | `sgstreetresource.tab.bytes` | 0,0% | 1 | 1 |

</details>

<details><summary><code>modos/dlcworld.json</code>: 37 tabela(s) com pendências</summary>

| | Tabela | % | Pendentes | Total |
|---|---|---:|---:|---:|
| ⬜ | `dlcrelinkskilldesc.tab.bytes` | 0,0% | 916 | 916 |
| ⬜ | `dlcrelinkequip.tab.bytes` | 0,0% | 343 | 343 |
| ⬜ | `dlcworldsettingdetail.tab.bytes` | 0,0% | 92 | 92 |
| ⬜ | `dlcrelinkwiki.tab.bytes` | 0,0% | 85 | 85 |
| ⬜ | `dlcrelinkequipskillfactor.tab.bytes` | 0,0% | 73 | 73 |
| ⬜ | `dlcrelinkfactordesc.tab.bytes` | 0,0% | 67 | 67 |
| ⬜ | `dlcrelinkbossskilldesc.tab.bytes` | 0,0% | 49 | 49 |
| 🔄 | `dlcmultiplayertitle.tab.bytes` | 48,3% | 46 | 89 |
| ⬜ | `dlcmultiplayerdiscussion.tab.bytes` | 0,0% | 40 | 40 |
| 🔄 | `dlcquestitem.tab.bytes` | 9,3% | 39 | 43 |
| ⬜ | `dlcmultiplayercharacter.tab.bytes` | 0,0% | 36 | 36 |
| ⬜ | `dlcmultiplayerskill.tab.bytes` | 0,0% | 31 | 31 |
| ⬜ | `dlcrelinkconfig.tab.bytes` | 0,0% | 22 | 22 |
| ⬜ | `dlcrelinkshowleveldrop.tab.bytes` | 0,0% | 22 | 22 |
| ⬜ | `dlcinvitequestresult.tab.bytes` | 0,0% | 20 | 20 |
| ⬜ | `dlcrelinkcharacter.tab.bytes` | 0,0% | 20 | 20 |
| ⬜ | `dlcrelinktextemoji.tab.bytes` | 0,0% | 19 | 19 |
| ⬜ | `dlccharactercute.tab.bytes` | 0,0% | 18 | 18 |
| ⬜ | `dlcquestgroup.tab.bytes` | 0,0% | 16 | 16 |
| 🔄 | `dlcrelinkcharacterattrib.tab.bytes` | 5,9% | 16 | 17 |
| ⬜ | `dlcmultiplayerclientconfig.tab.bytes` | 0,0% | 15 | 15 |
| ⬜ | `dlcrelinkmedaltag.tab.bytes` | 0,0% | 13 | 13 |
| ⬜ | `dlcquestarchive.tab.bytes` | 0,0% | 6 | 6 |
| ⬜ | `dlcquesttype.tab.bytes` | 0,0% | 6 | 6 |
| 🔄 | `dlcrelinkactivity.tab.bytes` | 14,3% | 6 | 7 |
| ⬜ | `dlcinvitequest.tab.bytes` | 0,0% | 5 | 5 |
| ⬜ | `dlccasualconfig.tab.bytes` | 0,0% | 4 | 4 |
| ⬜ | `dlcmultiplayerconfig.tab.bytes` | 0,0% | 4 | 4 |
| ⬜ | `dlcmultiplayerworld.tab.bytes` | 0,0% | 4 | 4 |
| ⬜ | `dlcrelinkchapter.tab.bytes` | 0,0% | 4 | 4 |
| ⬜ | `dlccasualchapter.tab.bytes` | 0,0% | 3 | 3 |
| ⬜ | `dlcmultiplayeractivity.tab.bytes` | 0,0% | 3 | 3 |
| ⬜ | `dlcrelinkequipquality.tab.bytes` | 0,0% | 3 | 3 |
| ⬜ | `dlcquestchapter.tab.bytes` | 0,0% | 2 | 2 |
| ⬜ | `dlcrelinkshoptask.tab.bytes` | 0,0% | 2 | 2 |
| ⬜ | `dlcenvironmentquestlevel.tab.bytes` | 0,0% | 1 | 1 |
| ⬜ | `dlcrelinkmechanismteach.tab.bytes` | 0,0% | 1 | 1 |

</details>

<details><summary><code>modos/biancatheatre.json</code>: 25 tabela(s) com pendências</summary>

| | Tabela | % | Pendentes | Total |
|---|---|---:|---:|---:|
| ⬜ | `biancatheatrevisiontxtshake.tab.bytes` | 0,0% | 420 | 420 |
| 🔄 | `biancatheatreitem.tab.bytes` | 0,4% | 284 | 285 |
| ⬜ | `biancatheatrecombo.tab.bytes` | 0,0% | 264 | 264 |
| 🔄 | `biancatheatrenodeshop.tab.bytes` | 50,0% | 93 | 186 |
| ⬜ | `biancatheatreclientconfig.tab.bytes` | 0,0% | 79 | 79 |
| ⬜ | `biancatheatresystemeffect.tab.bytes` | 0,0% | 76 | 76 |
| ⬜ | `biancatheatrebasecharacter.tab.bytes` | 0,0% | 51 | 51 |
| ⬜ | `biancatheatregold.tab.bytes` | 0,0% | 38 | 38 |
| 🔄 | `biancatheatreshopnodeclient.tab.bytes` | 50,0% | 31 | 62 |
| 🔄 | `biancatheatrerecruitticket.tab.bytes` | 15,4% | 22 | 26 |
| ⬜ | `biancatheatreending.tab.bytes` | 0,0% | 12 | 12 |
| 🔄 | `biancatheatreitembox.tab.bytes` | 33,3% | 12 | 18 |
| ⬜ | `biancatheatreteam.tab.bytes` | 0,0% | 12 | 12 |
| ⬜ | `biancatheatredifficulty.tab.bytes` | 0,0% | 9 | 9 |
| ⬜ | `biancatheatreitemtype.tab.bytes` | 0,0% | 7 | 7 |
| ⬜ | `biancatheatrecharacterelements.tab.bytes` | 0,0% | 6 | 6 |
| ⬜ | `biancatheatrevisionchange.tab.bytes` | 0,0% | 6 | 6 |
| ⬜ | `biancatheatresettlefactor.tab.bytes` | 0,0% | 4 | 4 |
| ⬜ | `biancatheatrevision.tab.bytes` | 0,0% | 4 | 4 |
| ⬜ | `biancatheatrecombotypename.tab.bytes` | 0,0% | 3 | 3 |
| ⬜ | `biancatheatrefieldguide.tab.bytes` | 0,0% | 3 | 3 |
| 🔄 | `biancatheatrechapter.tab.bytes` | 88,9% | 2 | 18 |
| ⬜ | `biancatheatredecayrecruitticket.tab.bytes` | 0,0% | 2 | 2 |
| ⬜ | `biancatheatretask.tab.bytes` | 0,0% | 2 | 2 |
| ⬜ | `biancatheatreteamtype.tab.bytes` | 0,0% | 1 | 1 |

</details>

<details><summary><code>modos/planetrunning.json</code>: 14 tabela(s) com pendências</summary>

| | Tabela | % | Pendentes | Total |
|---|---|---:|---:|---:|
| ⬜ | `planetrunningmoviecontent.tab.bytes` | 0,0% | 462 | 462 |
| 🔄 | `planetrunningevent.tab.bytes` | 6,5% | 316 | 338 |
| ⬜ | `planetrunninglevelattribute.tab.bytes` | 0,0% | 256 | 256 |
| ⬜ | `planetrunningcharacter.tab.bytes` | 0,0% | 64 | 64 |
| ⬜ | `planetrunningbuilding.tab.bytes` | 0,0% | 44 | 44 |
| ⬜ | `planetrunningattribute.tab.bytes` | 0,0% | 41 | 41 |
| ⬜ | `planetrunningmonster.tab.bytes` | 0,0% | 37 | 37 |
| ⬜ | `planetrunningmaterial.tab.bytes` | 0,0% | 21 | 21 |
| ⬜ | `planetrunningitem.tab.bytes` | 0,0% | 20 | 20 |
| ⬜ | `planetrunningtalentbuilding.tab.bytes` | 0,0% | 20 | 20 |
| ⬜ | `planetrunningweather.tab.bytes` | 0,0% | 16 | 16 |
| ⬜ | `planetrunningattr.tab.bytes` | 0,0% | 10 | 10 |
| ⬜ | `planetrunningchapter.tab.bytes` | 0,0% | 5 | 5 |
| ⬜ | `planetrunningactivity.tab.bytes` | 0,0% | 1 | 1 |

</details>

<details><summary><code>modos/theatre4.json</code>: 29 tabela(s) com pendências</summary>

| | Tabela | % | Pendentes | Total |
|---|---|---:|---:|---:|
| 🔄 | `theatre4effectgroup.tab.bytes` | 9,2% | 247 | 272 |
| 🔄 | `theatre4shop.tab.bytes` | 38,1% | 133 | 215 |
| 🔄 | `theatre4boxgroup.tab.bytes` | 50,0% | 128 | 256 |
| ⬜ | `theatre4colortalentpool.tab.bytes` | 0,0% | 100 | 100 |
| ⬜ | `theatre4item.tab.bytes` | 0,0% | 92 | 92 |
| ⬜ | `theatre4character.tab.bytes` | 0,0% | 69 | 69 |
| ⬜ | `theatre4map.tab.bytes` | 0,0% | 50 | 50 |
| ⬜ | `theatre4itemeffectcount.tab.bytes` | 0,0% | 46 | 46 |
| ⬜ | `theatre4asset.tab.bytes` | 0,0% | 42 | 42 |
| ⬜ | `theatre4mapclient.tab.bytes` | 0,0% | 40 | 40 |
| ⬜ | `theatre4rewarddrop.tab.bytes` | 0,0% | 40 | 40 |
| ⬜ | `theatre4tech.tab.bytes` | 0,0% | 40 | 40 |
| ⬜ | `theatre4fightmold.tab.bytes` | 0,0% | 35 | 35 |
| ⬜ | `theatre4difficulty.tab.bytes` | 0,0% | 30 | 30 |
| ⬜ | `theatre4colorresource.tab.bytes` | 0,0% | 29 | 29 |
| ⬜ | `theatre4ending.tab.bytes` | 0,0% | 25 | 25 |
| ⬜ | `theatre4mapindex.tab.bytes` | 0,0% | 20 | 20 |
| ⬜ | `theatre4recruitticket.tab.bytes` | 0,0% | 20 | 20 |
| ⬜ | `theatre4blockicon.tab.bytes` | 0,0% | 18 | 18 |
| ⬜ | `theatre4config.tab.bytes` | 0,0% | 15 | 15 |
| ⬜ | `theatre4affix.tab.bytes` | 0,0% | 14 | 14 |
| ⬜ | `theatre4colortalentrelation.tab.bytes` | 0,0% | 11 | 11 |
| ⬜ | `theatre4fateevent.tab.bytes` | 0,0% | 11 | 11 |
| 🔄 | `theatre4eventoption.tab.bytes` | 94,9% | 9 | 177 |
| ⬜ | `theatre4fate.tab.bytes` | 0,0% | 8 | 8 |
| 🔄 | `theatre4building.tab.bytes` | 66,7% | 5 | 15 |
| ⬜ | `theatre4mapblueprint.tab.bytes` | 0,0% | 5 | 5 |
| ⬜ | `theatre4task.tab.bytes` | 0,0% | 3 | 3 |
| 🔄 | `theatre4itembox.tab.bytes` | 75,0% | 2 | 8 |

</details>

<details><summary><code>modos/blackrockchess.json</code>: 17 tabela(s) com pendências</summary>

| | Tabela | % | Pendentes | Total |
|---|---|---:|---:|---:|
| ⬜ | `blackrockchesspiece.tab.bytes` | 0,0% | 729 | 729 |
| ⬜ | `blackrockchessfightnode.tab.bytes` | 0,0% | 106 | 106 |
| 🔄 | `blackrockchessweaponskill.tab.bytes` | 28,1% | 69 | 96 |
| ⬜ | `blackrockchesspartnerpiece.tab.bytes` | 0,0% | 57 | 57 |
| 🔄 | `blackrockchessbuff.tab.bytes` | 8,5% | 43 | 47 |
| ⬜ | `blackrockchessconfig.tab.bytes` | 0,0% | 41 | 41 |
| ⬜ | `chessgrowls.tab.bytes` | 0,0% | 25 | 25 |
| ⬜ | `blackrockchesscharacter.tab.bytes` | 0,0% | 16 | 16 |
| ⬜ | `blackrockchessarchive.tab.bytes` | 0,0% | 15 | 15 |
| 🔄 | `blackrockchesscharacterskill.tab.bytes` | 7,7% | 12 | 13 |
| 🔄 | `blackrockchessweapon.tab.bytes` | 35,3% | 11 | 17 |
| ⬜ | `blackrockchessshop.tab.bytes` | 0,0% | 10 | 10 |
| ⬜ | `blackrockchessstage.tab.bytes` | 0,0% | 9 | 9 |
| ⬜ | `chesscommunication.tab.bytes` | 0,0% | 8 | 8 |
| ⬜ | `blackrockchesshandbook.tab.bytes` | 0,0% | 6 | 6 |
| ⬜ | `blackrockchessarchivetype.tab.bytes` | 0,0% | 2 | 2 |
| ⬜ | `blackrockchessactivity.tab.bytes` | 0,0% | 1 | 1 |

</details>

<details><summary><code>modos/guild.json</code>: 15 tabela(s) com pendências</summary>

| | Tabela | % | Pendentes | Total |
|---|---|---:|---:|---:|
| ⬜ | `guildstageinfo.tab.bytes` | 0,0% | 456 | 456 |
| ⬜ | `guildtalentdetails.tab.bytes` | 0,0% | 384 | 384 |
| ⬜ | `guildgoods.tab.bytes` | 0,0% | 102 | 102 |
| ⬜ | `guildheadportrait.tab.bytes` | 0,0% | 47 | 47 |
| ⬜ | `guildtalent.tab.bytes` | 0,0% | 32 | 32 |
| ⬜ | `guildnews.tab.bytes` | 0,0% | 24 | 24 |
| 🔄 | `guildbossfightstyleskill.tab.bytes` | 50,0% | 14 | 28 |
| ⬜ | `guildbossstagebuff.tab.bytes` | 0,0% | 14 | 14 |
| ⬜ | `guildbossfightstyle.tab.bytes` | 0,0% | 4 | 4 |
| ⬜ | `guildbossdata.tab.bytes` | 0,0% | 3 | 3 |
| ⬜ | `guildchallengedetails.tab.bytes` | 0,0% | 3 | 3 |
| ⬜ | `guildposition.tab.bytes` | 0,0% | 3 | 3 |
| 🔄 | `guildtaskgroup.tab.bytes` | 50,0% | 2 | 4 |
| ⬜ | `guildwelfare.tab.bytes` | 0,0% | 2 | 2 |
| ⬜ | `guildwelcome.tab.bytes` | 0,0% | 1 | 1 |

</details>

<details><summary><code>modos/samecolorgame.json</code>: 9 tabela(s) com pendências</summary>

| | Tabela | % | Pendentes | Total |
|---|---|---:|---:|---:|
| 🔄 | `samecolorgameskill.tab.bytes` | 2,4% | 399 | 409 |
| ⬜ | `samecolorgamebossskill.tab.bytes` | 0,0% | 303 | 303 |
| 🔄 | `samecolorgamebuff.tab.bytes` | 2,8% | 273 | 281 |
| ⬜ | `samecolorgameball.tab.bytes` | 0,0% | 63 | 63 |
| ⬜ | `samecolorgameboss.tab.bytes` | 0,0% | 13 | 13 |
| ⬜ | `samecolorgamepassiveskill.tab.bytes` | 0,0% | 12 | 12 |
| ⬜ | `samecolorgameattributefactor.tab.bytes` | 0,0% | 7 | 7 |
| ⬜ | `samecolorgameattributetype.tab.bytes` | 0,0% | 5 | 5 |
| ⬜ | `samecolorgamecfg.tab.bytes` | 0,0% | 1 | 1 |

</details>

<details><summary><code>modos/theatre.json</code>: 15 tabela(s) com pendências</summary>

| | Tabela | % | Pendentes | Total |
|---|---|---:|---:|---:|
| ⬜ | `theatreskill.tab.bytes` | 0,0% | 364 | 364 |
| ⬜ | `theatredecoration.tab.bytes` | 0,0% | 314 | 314 |
| ⬜ | `theatrepowerfavor.tab.bytes` | 0,0% | 77 | 77 |
| ⬜ | `theatreclientconfig.tab.bytes` | 0,0% | 58 | 58 |
| 🔄 | `theatreeventclientconfig.tab.bytes` | 8,8% | 52 | 57 |
| ⬜ | `theatreitem.tab.bytes` | 0,0% | 47 | 47 |
| 🔄 | `theatreevent.tab.bytes` | 98,2% | 15 | 813 |
| ⬜ | `theatrekeepsake.tab.bytes` | 0,0% | 14 | 14 |
| 🔄 | `theatrenodeshop.tab.bytes` | 33,3% | 14 | 21 |
| ⬜ | `theatreending.tab.bytes` | 0,0% | 7 | 7 |
| ⬜ | `theatrefactor.tab.bytes` | 0,0% | 6 | 6 |
| ⬜ | `theatresettlefactor.tab.bytes` | 0,0% | 5 | 5 |
| ⬜ | `theatretask.tab.bytes` | 0,0% | 5 | 5 |
| ⬜ | `theatretaskgroup.tab.bytes` | 0,0% | 5 | 5 |
| ⬜ | `theatrefieldguide.tab.bytes` | 0,0% | 3 | 3 |

</details>

<details><summary><code>modos/pbr.json</code>: 8 tabela(s) com pendências</summary>

| | Tabela | % | Pendentes | Total |
|---|---|---:|---:|---:|
| 🔄 | `pbritem.tab.bytes` | 35,0% | 536 | 825 |
| ⬜ | `pbrskillgroupdesc.tab.bytes` | 0,0% | 228 | 228 |
| ⬜ | `pbrarchivemonster.tab.bytes` | 0,0% | 66 | 66 |
| ⬜ | `pbrmetaprogression.tab.bytes` | 0,0% | 66 | 66 |
| ⬜ | `pbrclientconfig.tab.bytes` | 0,0% | 41 | 41 |
| ⬜ | `pbrcharacter.tab.bytes` | 0,0% | 24 | 24 |
| ⬜ | `pbrbgmlist.tab.bytes` | 0,0% | 11 | 11 |
| 🔄 | `pbrstatsdesc.tab.bytes` | 76,0% | 6 | 25 |

</details>

<details><summary><code>modos/theatre6.json</code>: 12 tabela(s) com pendências</summary>

| | Tabela | % | Pendentes | Total |
|---|---|---:|---:|---:|
| 🔄 | `theatre6stagechoose.tab.bytes` | 53,0% | 522 | 1.111 |
| ⬜ | `theatre6attrpack.tab.bytes` | 0,0% | 183 | 183 |
| ⬜ | `theatre6stageanno.tab.bytes` | 0,0% | 62 | 62 |
| ⬜ | `theatre6keyword.tab.bytes` | 0,0% | 45 | 45 |
| 🔄 | `theatre6stagebuff.tab.bytes` | 5,6% | 34 | 36 |
| 🔄 | `theatre6buildtag.tab.bytes` | 36,8% | 24 | 38 |
| ⬜ | `theatre6config.tab.bytes` | 0,0% | 24 | 24 |
| 🔄 | `theatre6stagedifficulty.tab.bytes` | 28,6% | 20 | 28 |
| ⬜ | `theatre6character.tab.bytes` | 0,0% | 14 | 14 |
| ⬜ | `theatre6attr.tab.bytes` | 0,0% | 10 | 10 |
| ⬜ | `theatre6stagegoods.tab.bytes` | 0,0% | 8 | 8 |
| 🔄 | `theatre6randompool.tab.bytes` | 64,3% | 5 | 14 |

</details>

<details><summary><code>modos/moewar.json</code>: 13 tabela(s) com pendências</summary>

| | Tabela | % | Pendentes | Total |
|---|---|---:|---:|---:|
| 🔄 | `moewarpreparationquestion.tab.bytes` | 40,4% | 665 | 1.116 |
| ⬜ | `moewarmatch.tab.bytes` | 0,0% | 70 | 70 |
| ⬜ | `moewarplayerlocal.tab.bytes` | 0,0% | 53 | 53 |
| ⬜ | `moewarpreparationstagetaglabel.tab.bytes` | 0,0% | 47 | 47 |
| ⬜ | `moewarthank.tab.bytes` | 0,0% | 27 | 27 |
| ⬜ | `moewarscheduletabgroup.tab.bytes` | 0,0% | 12 | 12 |
| 🔄 | `moewarpreparationassistance.tab.bytes` | 25,0% | 9 | 12 |
| ⬜ | `moewarpreparationmatch.tab.bytes` | 0,0% | 5 | 5 |
| ⬜ | `moewarrankgroup.tab.bytes` | 0,0% | 5 | 5 |
| ⬜ | `moewarmail.tab.bytes` | 0,0% | 4 | 4 |
| ⬜ | `moewartaskgroup.tab.bytes` | 0,0% | 3 | 3 |
| 🔄 | `moewaractivity.tab.bytes` | 50,0% | 2 | 4 |
| ⬜ | `moewarpreparationactivity.tab.bytes` | 0,0% | 1 | 1 |

</details>

<details><summary><code>modos/guilddorm.json</code>: 11 tabela(s) com pendências</summary>

| | Tabela | % | Pendentes | Total |
|---|---|---:|---:|---:|
| 🔄 | `guilddormnpctalk.tab.bytes` | 62,3% | 483 | 1.282 |
| 🔄 | `guilddormbgm.tab.bytes` | 31,5% | 124 | 181 |
| ⬜ | `guilddormroomthemelabel.tab.bytes` | 0,0% | 70 | 70 |
| ⬜ | `guilddormnpc.tab.bytes` | 0,0% | 58 | 58 |
| 🔄 | `guilddormfurnitureinteraction.tab.bytes` | 42,3% | 30 | 52 |
| ⬜ | `guilddormfurniturerandomboxitem.tab.bytes` | 0,0% | 25 | 25 |
| ⬜ | `guilddormfurnitureinteractbtn.tab.bytes` | 0,0% | 16 | 16 |
| ⬜ | `guilddormnpcrefreshcontrol.tab.bytes` | 0,0% | 16 | 16 |
| ⬜ | `guilddormfurniturerandombox.tab.bytes` | 0,0% | 11 | 11 |
| ⬜ | `guilddormplayaction.tab.bytes` | 0,0% | 7 | 7 |
| ⬜ | `guilddormroomtheme.tab.bytes` | 0,0% | 7 | 7 |

</details>

<details><summary><code>modos/areawar.json</code>: 13 tabela(s) com pendências</summary>

| | Tabela | % | Pendentes | Total |
|---|---|---:|---:|---:|
| ⬜ | `areawarblock.tab.bytes` | 0,0% | 115 | 115 |
| 🔄 | `areawarbuff.tab.bytes` | 19,7% | 106 | 132 |
| ⬜ | `areawaritem.tab.bytes` | 0,0% | 100 | 100 |
| ⬜ | `areawararticle.tab.bytes` | 0,0% | 69 | 69 |
| ⬜ | `areawarclientconfig.tab.bytes` | 0,0% | 44 | 44 |
| ⬜ | `areawargrow.tab.bytes` | 0,0% | 20 | 20 |
| ⬜ | `areawardetachcondition.tab.bytes` | 0,0% | 19 | 19 |
| ⬜ | `areawarspecialrole.tab.bytes` | 0,0% | 17 | 17 |
| ⬜ | `areawarconfig.tab.bytes` | 0,0% | 13 | 13 |
| ⬜ | `areawarblockshowtype.tab.bytes` | 0,0% | 10 | 10 |
| ⬜ | `areawaractivity.tab.bytes` | 0,0% | 4 | 4 |
| ⬜ | `areawaritemquality.tab.bytes` | 0,0% | 2 | 2 |
| ⬜ | `areawarworldbossui.tab.bytes` | 0,0% | 2 | 2 |

</details>

<details><summary><code>modos/dlchunt.json</code>: 17 tabela(s) com pendências</summary>

| | Tabela | % | Pendentes | Total |
|---|---|---:|---:|---:|
| 🔄 | `dlchuntskillupgradedes.tab.bytes` | 16,8% | 124 | 149 |
| ⬜ | `dlchuntbossdetail.tab.bytes` | 0,0% | 70 | 70 |
| ⬜ | `dlchuntdifficulty.tab.bytes` | 0,0% | 60 | 60 |
| ⬜ | `dlchuntattribdesc.tab.bytes` | 0,0% | 50 | 50 |
| ⬜ | `dlchuntcharacter.tab.bytes` | 0,0% | 50 | 50 |
| ⬜ | `dlchuntchipmagic.tab.bytes` | 0,0% | 24 | 24 |
| ⬜ | `dlchuntchipbreakthrough.tab.bytes` | 0,0% | 21 | 21 |
| ⬜ | `dlchuntworld.tab.bytes` | 0,0% | 17 | 17 |
| ⬜ | `dlchuntbadge.tab.bytes` | 0,0% | 14 | 14 |
| ⬜ | `dlchuntskillteach.tab.bytes` | 0,0% | 13 | 13 |
| ⬜ | `dlchuntskilltypeinfo.tab.bytes` | 0,0% | 13 | 13 |
| ⬜ | `dlchuntchipclient.tab.bytes` | 0,0% | 8 | 8 |
| ⬜ | `dlchuntsharecfg.tab.bytes` | 0,0% | 8 | 8 |
| ⬜ | `dlchuntelement.tab.bytes` | 0,0% | 6 | 6 |
| ⬜ | `dlchuntchapter.tab.bytes` | 0,0% | 4 | 4 |
| ⬜ | `dlchuntskillgate.tab.bytes` | 0,0% | 4 | 4 |
| ⬜ | `dlchuntattrtype.tab.bytes` | 0,0% | 2 | 2 |

</details>

<details><summary><code>modos/guildwar.json</code>: 7 tabela(s) com pendências</summary>

| | Tabela | % | Pendentes | Total |
|---|---|---:|---:|---:|
| 🔄 | `guildwarnode.tab.bytes` | 62,7% | 210 | 563 |
| ⬜ | `guildwarclientconfig.tab.bytes` | 0,0% | 58 | 58 |
| ⬜ | `guildwarplaythrough.tab.bytes` | 0,0% | 12 | 12 |
| ⬜ | `guildwarspecialroleteam.tab.bytes` | 0,0% | 9 | 9 |
| ⬜ | `guildwarrankingtype.tab.bytes` | 0,0% | 7 | 7 |
| ⬜ | `guildwardifficulty.tab.bytes` | 0,0% | 4 | 4 |
| ⬜ | `guildwartasktype.tab.bytes` | 0,0% | 4 | 4 |

</details>

<details><summary><code>modos/race.json</code>: 7 tabela(s) com pendências</summary>

| | Tabela | % | Pendentes | Total |
|---|---|---:|---:|---:|
| 🔄 | `racecharacterskill.tab.bytes` | 1,6% | 126 | 128 |
| ⬜ | `racecharacter.tab.bytes` | 0,0% | 35 | 35 |
| ⬜ | `raceclientconfig.tab.bytes` | 0,0% | 25 | 25 |
| ⬜ | `raceguess.tab.bytes` | 0,0% | 15 | 15 |
| ⬜ | `raceroundclient.tab.bytes` | 0,0% | 11 | 11 |
| ⬜ | `racehomenews.tab.bytes` | 0,0% | 8 | 8 |
| ⬜ | `racesignalball.tab.bytes` | 0,0% | 4 | 4 |

</details>

<details><summary><code>modos/goldenminer.json</code>: 11 tabela(s) com pendências</summary>

| | Tabela | % | Pendentes | Total |
|---|---|---:|---:|---:|
| 🔄 | `goldenminerhexupgrade.tab.bytes` | 36,7% | 38 | 60 |
| 🔄 | `goldenminercharacter.tab.bytes` | 32,0% | 34 | 50 |
| ⬜ | `goldenminerhex.tab.bytes` | 0,0% | 32 | 32 |
| ⬜ | `goldenminerfalculatype.tab.bytes` | 0,0% | 30 | 30 |
| 🔄 | `goldenmineritem.tab.bytes` | 3,4% | 28 | 29 |
| ⬜ | `goldenminerclientconfig.tab.bytes` | 0,0% | 21 | 21 |
| 🔄 | `goldenminerupgradelocal.tab.bytes` | 47,8% | 12 | 23 |
| 🔄 | `goldenminerhidetask.tab.bytes` | 36,4% | 7 | 11 |
| ⬜ | `goldenminerpartner.tab.bytes` | 0,0% | 4 | 4 |
| ⬜ | `goldenminertask.tab.bytes` | 0,0% | 2 | 2 |
| ⬜ | `goldenmineractivity.tab.bytes` | 0,0% | 1 | 1 |

</details>

<details><summary><code>modos/guildsign.json</code>: 2 tabela(s) com pendências</summary>

| | Tabela | % | Pendentes | Total |
|---|---|---:|---:|---:|
| ⬜ | `guildsignevent.tab.bytes` | 0,0% | 94 | 94 |
| ⬜ | `guildsign.tab.bytes` | 0,0% | 38 | 38 |

</details>

<details><summary><code>modos/chesspursuit.json</code>: 4 tabela(s) com pendências</summary>

| | Tabela | % | Pendentes | Total |
|---|---|---:|---:|---:|
| ⬜ | `chesspursuitcard.tab.bytes` | 0,0% | 72 | 72 |
| ⬜ | `chesspursuitcardeffect.tab.bytes` | 0,0% | 30 | 30 |
| ⬜ | `chesspursuitboss.tab.bytes` | 0,0% | 17 | 17 |
| ⬜ | `chesspursuitmapgroup.tab.bytes` | 0,0% | 12 | 12 |

</details>

<details><summary><code>modos/pokemon.json</code>: 3 tabela(s) com pendências</summary>

| | Tabela | % | Pendentes | Total |
|---|---|---:|---:|---:|
| 🔄 | `pokemonmonsterskill.tab.bytes` | 11,9% | 52 | 59 |
| ⬜ | `pokemonmonster.tab.bytes` | 0,0% | 25 | 25 |
| ⬜ | `pokemonactivity.tab.bytes` | 0,0% | 4 | 4 |

</details>

<details><summary><code>modos/lifetree.json</code>: 4 tabela(s) com pendências</summary>

| | Tabela | % | Pendentes | Total |
|---|---|---:|---:|---:|
| ⬜ | `lifetreecharactercatalog.tab.bytes` | 0,0% | 56 | 56 |
| ⬜ | `lifetreecharacter.tab.bytes` | 0,0% | 12 | 12 |
| ⬜ | `lifetreeconstellation.tab.bytes` | 0,0% | 9 | 9 |
| ⬜ | `lifetreeclientconfig.tab.bytes` | 0,0% | 3 | 3 |

</details>

<details><summary><code>modos/linkcraft.json</code>: 5 tabela(s) com pendências</summary>

| | Tabela | % | Pendentes | Total |
|---|---|---:|---:|---:|
| 🔄 | `linkcraftskill.tab.bytes` | 27,3% | 16 | 22 |
| ⬜ | `linkcraftstage.tab.bytes` | 0,0% | 16 | 16 |
| ⬜ | `linkcraftclientconfig.tab.bytes` | 0,0% | 14 | 14 |
| ⬜ | `linkcraftchapter.tab.bytes` | 0,0% | 2 | 2 |
| ⬜ | `linkcraftlink.tab.bytes` | 0,0% | 1 | 1 |

</details>

<details><summary><code>modos/regression3.json</code>: 6 tabela(s) com pendências</summary>

| | Tabela | % | Pendentes | Total |
|---|---|---:|---:|---:|
| ⬜ | `regression3newcontent.tab.bytes` | 0,0% | 16 | 16 |
| 🔄 | `regression3clientconfig.tab.bytes` | 59,3% | 11 | 27 |
| ⬜ | `regression3activityoverview.tab.bytes` | 0,0% | 8 | 8 |
| ⬜ | `regression3passporttypeinfo.tab.bytes` | 0,0% | 3 | 3 |
| ⬜ | `regression3survey.tab.bytes` | 0,0% | 2 | 2 |
| ⬜ | `regression3passportactivity.tab.bytes` | 0,0% | 1 | 1 |

</details>

<details><summary><code>modos/slotmachines.json</code>: 2 tabela(s) com pendências</summary>

| | Tabela | % | Pendentes | Total |
|---|---|---:|---:|---:|
| ⬜ | `slotmachines.tab.bytes` | 0,0% | 26 | 26 |
| 🔄 | `slotmachinesrules.tab.bytes` | 50,0% | 9 | 18 |

</details>

## personagens

82,8% traduzido · 16.391 pendentes · 7 arquivo(s) faltando (7 🔄, 0 ⬜) e 3 ✅ completo(s).

| | Arquivo | % | Pendentes | Total |
|---|---|---:|---:|---:|
| 🔄 | `personagens/character.json` | 81,8% | 9.544 | 52.444 |
| 🔄 | `personagens/partner.json` | 36,4% | 3.915 | 6.159 |
| 🔄 | `personagens/trust.json` | 69,2% | 2.170 | 7.041 |
| 🔄 | `personagens/headportrait.json` | 42,9% | 367 | 643 |
| 🔄 | `personagens/weaponfashion.json` | 12,8% | 306 | 351 |
| 🔄 | `personagens/fashion.json` | 87,9% | 84 | 697 |
| 🔄 | `personagens/exhibition.json` | 97,5% | 5 | 202 |

<details><summary><code>personagens/character.json</code>: 20 tabela(s) com pendências</summary>

| | Tabela | % | Pendentes | Total |
|---|---|---:|---:|---:|
| 🔄 | `characterskillupgradedetail.tab.bytes` | 49,3% | 5.414 | 10.688 |
| 🔄 | `enhanceskillupgradedes.tab.bytes` | 69,5% | 2.606 | 8.550 |
| 🔄 | `characterskillteach.tab.bytes` | 54,3% | 344 | 752 |
| 🔄 | `characterskillupgradedes.tab.bytes` | 98,7% | 329 | 25.867 |
| 🔄 | `characterskillqualityapart.tab.bytes` | 44,5% | 315 | 568 |
| 🔄 | `characterskillexchangedes.tab.bytes` | 46,7% | 200 | 375 |
| 🔄 | `character.tab.bytes` | 68,8% | 85 | 272 |
| ⬜ | `enhanceskillpos.tab.bytes` | 0,0% | 63 | 63 |
| ⬜ | `charactercute.tab.bytes` | 0,0% | 59 | 59 |
| ⬜ | `characterobstriggermagic.tab.bytes` | 0,0% | 54 | 54 |
| ⬜ | `charactergeneralskill.tab.bytes` | 0,0% | 18 | 18 |
| 🔄 | `characterskillpool.tab.bytes` | 98,8% | 16 | 1.391 |
| 🔄 | `charactergrade.tab.bytes` | 98,9% | 14 | 1.218 |
| 🔄 | `characterskillpos.tab.bytes` | 99,2% | 7 | 852 |
| 🔄 | `characterskillgate.tab.bytes` | 50,0% | 6 | 12 |
| 🔄 | `characterliberation.tab.bytes` | 99,3% | 5 | 762 |
| ⬜ | `charactersorttag.tab.bytes` | 0,0% | 5 | 5 |
| ⬜ | `uiskillobservationmagicinfocontroller.tab.bytes` | 0,0% | 2 | 2 |
| 🔄 | `charactercareer.tab.bytes` | 90,0% | 1 | 10 |
| 🔄 | `characterdetail.tab.bytes` | 99,8% | 1 | 420 |

</details>

<details><summary><code>personagens/partner.json</code>: 3 tabela(s) com pendências</summary>

| | Tabela | % | Pendentes | Total |
|---|---|---:|---:|---:|
| 🔄 | `partnerskillinfo.tab.bytes` | 36,6% | 3.825 | 6.035 |
| 🔄 | `partner.tab.bytes` | 43,0% | 45 | 79 |
| ⬜ | `partnermodel.tab.bytes` | 0,0% | 45 | 45 |

</details>

<details><summary><code>personagens/trust.json</code>: 5 tabela(s) com pendências</summary>

| | Tabela | % | Pendentes | Total |
|---|---|---:|---:|---:|
| 🔄 | `characterstrangenews.tab.bytes` | 65,9% | 1.019 | 2.985 |
| 🔄 | `characterinformation.tab.bytes` | 49,8% | 521 | 1.038 |
| 🔄 | `characterstory.tab.bytes` | 49,0% | 490 | 960 |
| 🔄 | `characteraction.tab.bytes` | 92,4% | 136 | 1.800 |
| ⬜ | `trustgameposition.tab.bytes` | 0,0% | 4 | 4 |

</details>

<details><summary><code>personagens/fashion.json</code>: 3 tabela(s) com pendências</summary>

| | Tabela | % | Pendentes | Total |
|---|---|---:|---:|---:|
| ⬜ | `fashionseries.tab.bytes` | 0,0% | 45 | 45 |
| ⬜ | `fashioncolor.tab.bytes` | 0,0% | 28 | 28 |
| ⬜ | `fashionsuit.tab.bytes` | 0,0% | 11 | 11 |

</details>

<details><summary><code>personagens/exhibition.json</code>: 1 tabela(s) com pendências</summary>

| | Tabela | % | Pendentes | Total |
|---|---|---:|---:|---:|
| ⬜ | `exhibitionlevel.tab.bytes` | 0,0% | 5 | 5 |

</details>

## tutoriais

99,4% traduzido · 285 pendentes · 3 arquivo(s) faltando (3 🔄, 0 ⬜) e 0 ✅ completo(s).

| | Arquivo | % | Pendentes | Total |
|---|---|---:|---:|---:|
| 🔄 | `tutoriais/guide.json` | 99,6% | 159 | 36.063 |
| 🔄 | `tutoriais/helpcourse.json` | 92,7% | 83 | 1.134 |
| 🔄 | `tutoriais/functional.json` | 99,4% | 43 | 6.860 |

<details><summary><code>tutoriais/guide.json</code>: 4 tabela(s) com pendências</summary>

| | Tabela | % | Pendentes | Total |
|---|---|---:|---:|---:|
| 🔄 | `guidefightstep.tab.bytes` | 99,6% | 111 | 28.528 |
| 🔄 | `guidetext.tab.bytes` | 99,6% | 18 | 5.089 |
| 🔄 | `guidecomplete.tab.bytes` | 97,9% | 15 | 705 |
| 🔄 | `guidegroup.tab.bytes` | 97,9% | 15 | 701 |

</details>

<details><summary><code>tutoriais/helpcourse.json</code>: 2 tabela(s) com pendências</summary>

| | Tabela | % | Pendentes | Total |
|---|---|---:|---:|---:|
| 🔄 | `helpcoursetextgroup.tab.bytes` | 88,0% | 81 | 677 |
| 🔄 | `helpcourse.tab.bytes` | 99,6% | 2 | 457 |

</details>

<details><summary><code>tutoriais/functional.json</code>: 2 tabela(s) com pendências</summary>

| | Tabela | % | Pendentes | Total |
|---|---|---:|---:|---:|
| 🔄 | `skipfunctional.tab.bytes` | 98,8% | 36 | 2.960 |
| 🔄 | `functionalopen.tab.bytes` | 97,6% | 7 | 294 |

</details>
<!-- mapa:fim -->
