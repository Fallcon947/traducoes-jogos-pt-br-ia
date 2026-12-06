# Roadmap — tradução PT-BR de Punishing: Gray Raven

Etapas em ordem de prioridade. Comandos e detalhes em `AGENTS.md`; regras de estilo em `GUIA_TRADUCAO.md`.

O roadmap tem duas partes:

- **Tarefas contínuas:** se repetem a cada atualização do jogo ou a cada revisão e nunca "acabam".
- **Tarefas completáveis:** têm fim. Cada item feito recebe ✅; os que estão em andamento, 🔄.

Os números das etapas (0 a 8) são fixos, porque outros arquivos se referem a eles.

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

## 0. Acompanhar o jogo (sempre que houver atualização) — [pouco]

O PGR recebe atualizações de recursos sem mudar a versão (4.9.1). Quando o launcher acusar "Índice de recursos diferente":

1. `extrair_textos.py "<jogo>/PGR_Data/StreamingAssets" extracao --todos` (lê os originais do backup do launcher onde o jogo está traduzido). **[mínimo]**
2. `atualizar.py "<jogo>"` (diagnóstico) e depois `--gravar`. O script renova o EN, marca como pendente o que mudou, acrescenta textos novos e move para o arquivo certo as cenas cujo capítulo mudou de número ou de nome. **[mínimo]**
3. Traduzir o que ficou pendente (`lotes.py resumo`). Costuma ser **[pouco]**; um evento grande novo pode chegar a **[médio]**.
4. `aplicar.py --gravar`, atualizar o hash no launcher e recompilar. **[mínimo]**

Última vez: ✅ dezembro de 2026 (Time Trace). Foram 3 cenas novas, 1 capítulo renumerado (044 → 045) e 1 evento renomeado.

## 3. QA contínuo — [mínimo] por etapa

O QA não é uma etapa separada: ele acompanha cada etapa que mexe em `textos/`.

- **Tradução por lotes (etapas 0, 5 e 7):** `qa.py --lote L####` antes de `lotes.py importar`. Isso já faz parte do fluxo de `traducao/INSTRUCOES_TRADUCAO.md`.
- **Revisão por contexto (etapa 4):** depois de importar cada bloco, rode `qa.py "historia/<grupo>/"` (prefixo em `textos/`) e corrija o que o QA apontar nas falas alteradas. A revisão também corrige o glossário, as variantes e o Comandante com gênero nas falas que lê.
- **Correções em massa (etapa 2):** `qa.py` nos arquivos alterados.
- **Antes de cada teste no jogo (etapa 1):** `qa.py` em todo `textos/`, corrigindo pelo menos **tags e placeholders**, que podem quebrar a exibição ou travar uma tela. **[pouco]**
- Falso positivo conhecido: falas narradas entre `< >` (ex.: cap. 28 Polaris Bond) aparecem como "tags", mas são texto.

## 1. Testar no jogo (usuário) — [mínimo]

- Aplicar com o launcher e conferir:
  - login sem travar;
  - uma cena da história principal e uma de afinidade;
  - menus e telas (equipamento, missões);
  - descrição de item;
  - um vídeo com legenda.
- Se travar, ver o log em `%USERPROFILE%\AppData\LocalLow\kurogame\PGR\log\`.

## 8. Publicar cada revisão — [mínimo]

- `aplicar.py --gravar`, `ManifestSha256` de `Jogos.PGR` em `../launcher/src/TraducoesPTBR.cs`, recompilar, `LEIA-ME.md`.
- Teste no jogo pelo usuário antes de publicar. `Atualizacoes.VersaoAtual` só muda em release oficial.

---

# Tarefas completáveis

## Já concluídas

- ✅ Adaptação do pacote à atualização de dezembro de 2026 (etapa 0) e `mover_cenas` em `atualizar.py`.
- ✅ Detecção automática da pasta do jogo no launcher. A busca passa por:
  - Steam e `libraryfolders.vdf`;
  - registro de desinstalação;
  - MuiCache e firewall;
  - pastas comuns.
- ✅ Etapa 6 (decisões de estilo).
- ✅ Etapa 2 (correções em massa).
- ✅ Etapa 4, bloco 1 da história principal (capítulos 00 a 12), com resumos.

## 2. Correções em massa já conhecidas — ✅ concluída

Feitas por script, com a IA conferindo só uma amostra:

- ✅ Rótulos de quem fala traduzidos por engano ("Célica", "Ana", "Rolando" etc.) voltaram ao nome original. Rótulos genéricos ("Criança C", "Soldado", "Guarda") continuam traduzidos. A lista revisada também corrigiu traduções quebradas ("Constructo UMA", "Leste Geral", "Porta Deus").
- ✅ Nomes próprios traduzidos na narração (Troiano, Berço, Discórdia, Ofélia e outros) voltaram ao original; "Sapo" (Froggie) e "José" (Jos) corrigidos em `modos/statussyncfight.json`.
- ✅ Verbo no singular com "o Vírus Punishing" (exceto quando há outro sujeito coordenado com "e").
- ✅ Yui (F) na tabela `FIXOS` de `varredura.py`; varredura refeita.

## 6. Decisões de estilo (usuário) — ✅ concluída

- ✅ "o Escolhido" (título do Comandante no evento Begin Anew) fica como está.
- ✅ "The Merciful One" é sempre "o Misericordioso" (título no masculino; o pronome de Ishmael continua "ela"). Aplicado em todas as ocorrências.
- Pendentes (anotados nos resumos):
  - "Iron Maiden" está traduzido como "Donzela de Ferro" nas falas e no rótulo; falta decidir se fica em inglês, como os outros nomes próprios. **[mínimo]**
  - Títulos compostos com nome ("Capitão Gunnar") foram mantidos traduzidos.

## 4. Revisão por contexto da história, por capítulo — 🔄 em andamento, [muito alto] no total

Revisar capítulo por capítulo, na ordem da história, para ter o contexto contínuo: quem fala, quem é o Comandante na cena, a quem se refere cada frase.

- `revisar.py capitulos [prefixo]`: lista os capítulos com itens e marca `[x]` nos já revisados.
- `revisar.py capitulo "<arquivo>"`: mostra os itens do capítulo com as falas vizinhas e as sugestões. A correção vai para `contexto/por_linha/<arquivo>` e entra com `lotes.py importar-por-linha`.
- **Resumos da história:** a cada capítulo revisado, grave um resumo em `contexto/resumos/<grupo>/<capítulo>.md`. O resumo tem:
  - o enredo por fase;
  - uma tabela de personagens com gênero, papel e voz;
  - notas de tradução.

  Leia os resumos dos capítulos anteriores antes de começar um bloco.
- Ordem sugerida (um agente por bloco de capítulos):

| Bloco | Sinalizados | Sugestões | Consumo | Estado |
|---|---:|---:|---|---|
| 01 História principal (dividida abaixo) | 808 | 856 | muito alto | 🔄 bloco 1 de 12 feito |
| Afinidade | 544 | 718 | muito alto | |
| 12 Eventos festivos | 448 | 492 | muito alto | |
| 03 Floating Record | 429 | 427 | muito alto | |
| 11 Eventos | 347 | 425 | muito alto | |
| 07 Interlúdios | 105 | 0 | médio | |
| 17 Multiversal Chronicles | 83 | 40 | médio | |
| Demais grupos (oculta, extras, colaborações, outros) | 256 | 314 | muito alto | |

Os grupos **muito alto** devem ser divididos em blocos de capítulos, como a história principal abaixo.

### 4.1 História principal, por capítulo

Arquivos em `textos/historia/01 Historia principal/`. Os blocos seguem a ordem da história; um agente por bloco, um capítulo por vez.

| Bloco | Capítulos | Sinalizados | Sugestões | Consumo | Estado |
|---|---|---:|---:|---|---|
| 1 | 00 Prologue a 12 Kowloong Metropolis | 23 | 12 | pouco | ✅ 24 falas corrigidas; resumos em `contexto/resumos/01 Historia principal/` |
| 2 | 13 Fake Ascension a 16 Evernight Beat | 58 | 105 | médio | |
| 3 | 17 The Surviving Lucem a 21 Spiral of Chronos | 40 | 23 | pouco | |
| 4 | 22 Renaissance du Fantastique a 24 Chaos Unsnarled | 80 | 90 | médio | |
| 5 | 25 Everglowing Justice a 28 Polaris Bond | 93 | 16 | médio | |
| 6 | 29 Source Beacon a 31 Shaper's Ripples | 86 | 56 | médio | |
| 7 | 32 To the Galaxies a 34 Dream till the Timeless End | 88 | 84 | médio | |
| 8 | 35 Echoes Adrift a 38 Sightline Breach | 84 | 70 | médio | |
| 9 | 39 Withering Crown a 41 Homecoming Voyage | 113 | 100 | alto | |
| 10 | 42 Steering By Light | 48 | 87 | médio | |
| 11 | 43 Anchored in Faith | 49 | 125 | médio | |
| 12 | 44 A Comet's Afterglow | 46 | 88 | médio | |

- Comando de cada capítulo: `python extrator/revisar.py capitulo "historia/01 Historia principal/<arquivo>"`. Andamento: `revisar.py capitulos "historia/01"`.
- Leia o capítulo inteiro (não só os itens sinalizados), escreva o resumo e só então corrija. No bloco 1, isso achou erros que a varredura não pegou: Comandante com gênero na narração, "corrupto" por Corrompido, "estrutura" por frame, "força tarefa".
- Os capítulos com mais itens (13, 22, 31, 40 a 44) concentram as sugestões dos agentes: confira-as com cuidado antes de aceitar.
- Importe ao fim de cada bloco, para que a varredura do bloco seguinte já parta do texto corrigido.
- Bloco 5: a narração em 2ª pessoa do cap. 28 (Polaris Bond, cenas `moviezx04230*`) trata o Comandante no masculino ("o deixa", "encostado", "muito bom"). Reescreva na forma neutra.

### 4.2 Instruções

- Instruções para os agentes: `contexto/INSTRUCOES_REVISAO.md`.
- Ao fim de cada bloco:
  - importe as correções;
  - rode `varredura.py` de novo;
  - confira se os padrões repetidos pedem uma correção em massa. **[pouco]**

## 5. Pendências pequenas — [médio]

- Por lotes (`lotes.py novo 120 <pasta>`):
  - história (69) **[pouco]**;
  - interface (11) **[mínimo]**;
  - telas (398) **[médio]**: textos curtos; muitos são marcadores que ficam em inglês.
- A memória marca nomes e onomatopeias como "manter".

## 7. Textos ainda em inglês (~760 mil palavras) — [muito alto]

Traduzir por lotes, com QA a cada lote (`traducao/INSTRUCOES_TRADUCAO.md`), do mais visível ao menos visível. É a etapa mais cara: divida em muitos lotes e sessões e use um modelo menor para os textos curtos e repetitivos.

1. Tutoriais e dicas de combate (`tutoriais/`, 12.151). **[muito alto]**
2. Habilidades dos personagens (`personagens/`, 9.783). **[muito alto]**: textos longos e cheios de tags.
3. Itens (`itens/`, 2.624). **[alto]**
4. Lore e arquivos dos personagens. **[muito alto]**: os textos mais longos do jogo.
