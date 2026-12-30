# Guia de tradução PT-BR — Chaos Zero Nightmare

Referência para traduzir e revisar os textos do CZN (história, cenas, interface e tabelas).
Formato dos textos, extração e montagem do pacote: `AGENTS.md`. Ferramentas: seção 10.

> Glossário aprovado e tom definido pelo usuário em 06/12/2026 (seção 12).

Segue a estrutura padrão dos guias do projeto (`../AGENTS.md`, "Estrutura de cada jogo"): as mesmas seções, na mesma ordem, em todos os jogos.

---

## 1. Regras gerais

1. **Preservar as marcações exatamente** (seção 5). O QA sinaliza e o montador recusa o texto que perder,
   sobrar ou alterar uma marcação.
2. **O protagonista ("Captain") pode ser homem ou mulher.** O jogo tem as duas versões (`남주인공`/`여주인공`,
   nome do jogador em `{닉네임}`). Traduza Captain por **Comandante**, que serve aos dois gêneros, e não use
   adjetivo ou particípio com gênero referido ao protagonista, nem formas como "cansado(a)" ou "o/a".
   Reescreva a frase:
   - "Captain, are you tired?" → ✗ "Está cansado?" → ✓ "O cansaço bateu, Comandante?"
   - "Welcome back, Captain." → ✗ "Bem-vindo de volta" → ✓ "Que bom que voltou, Comandante."
   - Isso vale também para **as falas do próprio protagonista** (quem fala = "Protagonista (escolha)" ou
     "Protagonista (pensamento)"): "I'm sure" → ✗ "Estou certo" → ✓ "Tenho certeza".
3. **Concordância com quem fala**: "obrigado/obrigada" e adjetivos sobre si mesmo concordam com o falante
   (veja a coluna "quem fala" no lote e a seção 4). Para o protagonista, use formas neutras ("valeu",
   "agradeço", "fico feliz").
4. **Nomes próprios ficam como no inglês**: personagens (Renoa, Arabella, Rossweisse…), lugares e marcas
   (Protos, Edenity, Terrascion, Arkhianon, Unigram…) e a nave **Nightmare** ("a Nightmare", "a SS Nightmare").
   Descrições genéricas de quem fala se traduzem ("Darkstar Assault Trooper A" → "Soldado de Assalto da Estrela
   Sombria A").
5. **Tratamento**: PT-BR natural com "você"; sem "tu" nem "vós". Personagens formais ou militares podem ter
   construções mais formais. Títulos: Captain → Comandante; Mr./Ms. X → Sr./Sra. X, ou só o nome se soar natural.
6. **Narração** ("Narração" na coluna quem fala) no mesmo tempo verbal e na mesma pessoa do original
   (o jogo narra muito em segunda pessoa: "A violent storm of memories surge through your mind" →
   "Uma violenta tempestade de memórias atravessa sua mente").
7. **Tom**: mantenha reticências, travessões e a emoção do original; adapte interjeições ("Ugh" → "Argh",
   "Huh?" → "Hã?", "Hehe" → "Hehe").
8. **Não traduzir os textos legados** (`textos/legado/`, chaves `enact@`): o jogo não os usa (teste D) e o
   montador os esvazia para ganhar espaço. Os lotes já os ignoram.


---

## 2. Glossário

O glossário segue o padrão comum aos jogos do projeto: as subseções 2.1 a 2.5 abaixo são geradas de
`glossario.json` por `python extrator/lotes.py glossario` (o `estado` também roda) e não se editam à mão.
No CZN, os nomes de personagens ficam em inglês, e as decisões do usuário sobre termos vão para a seção 12.

<!-- glossario:inicio (gerado de glossario.json por lotes.py glossario; não edite à mão) -->
### 2.1. Como usar

- Use a coluna "PT-BR (usar)"; "(manter)" quer dizer que fica em inglês. Cada sentido de um termo tem uma só tradução.
- Uma palavra com mais de um sentido tem uma linha por sentido, e a coluna "Contexto" diz em que caso cada uma vale.
  Leia a frase antes de escolher a linha. O QA aceita a tradução de qualquer uma delas: o sentido certo é com você.
  Se o sentido não estiver em nenhuma linha, traduza pelo contexto, mesmo que o QA sinalize.
- O lote mostra, na linha `#glossário`, os termos que aparecem nos textos dele.
- O QA sinaliza o texto em que o termo do EN não aparece com a tradução padronizada (tipo `glossario`; `glossario?` se
  só parte dela aparece), o artigo que não combina com a coluna "Gênero" (`concordancia`) e o texto que usa uma das
  formas da coluna "Variantes (corrigir)" (`glossario` no CZN, `variante` no PGR). Para corrigir:
  `lotes.py revisar <qtd> --qa <tipo>`.
- Termos com * são propostas, ainda não aprovadas pelo usuário. Use-as, mas não as trate como definitivas.

### 2.2. O que entra no glossário

| Categoria (`categoria`) | O que vai nela |
|---|---|
| Tratamento e títulos (`tratamento`) | como os personagens chamam o protagonista; títulos e formas de tratamento |
| Personagens (`personagem`) | todo personagem com fala ou citado: nome, gênero e quem é (uma linha) |
| Facções, organizações e espécies (`faccao`) | facções, organizações, esquadrões, espécies e inimigos recorrentes |
| Lugares e naves (`lugar`) | cidades, regiões, naves e estações |
| Conceitos do mundo (`conceito`) | conceitos do mundo e da história (energias, doenças, eventos, tecnologias) |
| Modos, menus e sistemas (`modo`) | modos de jogo, menus e sistemas |
| Combate e efeitos (`combate`) | mecânicas, efeitos e estados de combate |
| Cartas e classes (`carta`) | classes e tipos de carta ou de unidade |
| Atributos (`atributo`) | atributos e estatísticas |
| Interface (`interface`) | palavras de interface que se repetem em muitos textos |

Entram também as palavras comuns que o jogo usa como termo (com `maiusculas: true`). Não entram frases
inteiras, nomes de itens ou de cartas avulsos, nem palavras sem sentido especial no jogo.

### 2.3. Formato de cada termo (`glossario.json`)

| Campo | Obrigatório | Conteúdo |
|---|---|---|
| `termo` | sim | como aparece no EN (com a grafia do jogo) |
| `traducao` | sim | a forma em PT-BR; igual ao `termo` quando fica em inglês |
| `categoria` | sim | uma das categorias de 2.2 |
| `genero` | sim | `"m"`, `"f"` ou `null`; nos personagens, o gênero da pessoa, para a concordância |
| `notas` | sim | quem é ou o que é, plural, artigo, contexto; `""` se não houver |
| `variantes` | sim | formas erradas já vistas no PT, que o QA aponta; `[]` se não houver |
| `status` | sim | `"aprovado"` (decidido pelo usuário) ou `"proposta"` |
| `contexto` | não | em que caso a tradução vale; obrigatório quando o termo tem mais de uma entrada (uma por sentido) |
| `traduzir` | não | `false`: fica em inglês |
| `maiusculas` | não | `true`: casa só com a grafia exata ("Order", "Heal") e não com a palavra comum |

### 2.4. Como mudar

1. Edite o `glossario.json` (nunca a tabela abaixo). Termo novo entra com `"status": "proposta"`. Se a palavra tiver
   outro sentido, crie outra entrada com o mesmo `termo` e preencha o `contexto` de todas.
2. Rode `python extrator/lotes.py glossario`: ele valida os campos e regrava esta seção.
3. Só o usuário aprova: troque para `"aprovado"` quando ele decidir e registre a decisão no guia.
4. Ao trocar a tradução de um termo, ponha a forma antiga em `variantes` e corrija os textos pelo QA.

### 2.5. Termos

562 termos (562 aprovados; os marcados com * são propostas, à espera do usuário). "(manter)" = fica em inglês.

**Tratamento e títulos**

| Inglês | PT-BR (usar) | Gênero | Notas | Contexto | Variantes (corrigir) |
|---|---|---|---|---|---|
| Captain | Comandante |  | o protagonista (pode ser homem ou mulher): "Comandante" serve aos dois; não use adjetivos com gênero referidos a ele | o protagonista | — |
| Captain | Capitão | masc. | feminino "capitã"; Khalipe é "a líder" ou "a capitã" | quem comanda outra nave, tropa ou guarda (a Estrela Sombria, a guarda) | — |
| Captain | Chefe |  | jeito informal da Magna falar com o protagonista | Magna, nas mensagens e na amizade | — |
| Excellency | Excelência | fem. | tratamento dos Crux Cardinalis: "Your Excellency" = "Vossa Excelência"; "His/Her Excellency" = "Sua Excelência" | — | — |
| Family Head | Chefe de Família | masc. | título dos líderes de família (ex.: Chefe de Família Blazebell); também o chefe do Vazio | título, antes do nome ou sozinho | — |
| Family Head | Chefe da Casa |  | "a Chefe da Casa Freyja" | cargo, seguido ou não do nome da Casa | — |
| Holiness | Santidade | fem. | "Your Holiness" (falando com a pessoa) = "Vossa Santidade"; "Her/His Holiness" (falando dela) = "Sua Santidade" | — | — |
| Holy Monarch | Monarca Sagrada | fem. | governante de Haven, hoje Azelante: "a Monarca Sagrada"; no masculino só para o cargo em geral ("o primeiro Monarca Sagrado") | — | — |

**Personagens**

| Inglês | PT-BR (usar) | Gênero | Notas | Contexto | Variantes (corrigir) |
|---|---|---|---|---|---|
| Aavarck | (manter) |  | chefe do Interior do Caos (carapaça) | — | — |
| Adelheid | (manter) | fem. | garota que materializa contos de fadas; resgatada de piratas por Amir; fala com metáforas de contos | — | — |
| Akad | (manter) | masc. | androide doméstico que sonha em fazer parte de uma família | — | — |
| Alyssa | (manter) | fem. | fabricante de poções atrapalhada (Ironrain); alonga o fim das frases | — | — |
| Amir | (manter) | fem. | investigadora do SID; preza regras e princípios; perfeccionista | — | — |
| Anika | (manter) | fem. | líder tranquila e lógica, com um lado inquietante; fica brincalhona com quem gosta | — | — |
| Arabella | (manter) | fem. | personagem central da história (sem biografia no jogo) | — | — |
| Asteria | (manter) |  | faroleira que guia a Ark pelo espaço; o inglês usa "they": use formas neutras | — | — |
| Azelante | (manter) | fem. | a jovem Monarca Sagrada de Haven, filha de Sir Christian e Dama Daphne; "Lady Azelante" (criança) = "senhorita Azelante" | — | — |
| Battlefield Trickster | Trapaceira do Campo de Batalha | fem. | apelido de Hilde | — | — |
| Believer | Fiel |  | fiéis do Bastião Celestial | — | — |
| Bercula | (manter) | fem. | chefe Invasor (carapaça) | — | — |
| Beryl | (manter) | fem. | comandante prodígio que quer parecer adulta; neta de uma soldado lendária; adora barras de chocolate | — | — |
| Blanche | (manter) | fem. | vampira enfermeira ("Rainha do Sangue") que evita sugar sangue | — | — |
| Blazebell | (manter) | fem. | personagem da história (sem biografia no jogo) | — | — |
| Bria | (manter) | fem. | secretária de Kayron, que salvou a vida dela | — | — |
| Cannibal Spirit | Espírito Canibal | masc. |  | — | — |
| Cassius | (manter) | masc. | mágico que quer enganar o mundo; busca a imortalidade ("o mundo é uma ilusão") | — | — |
| Chizuru | (manter) | fem. | personagem da história (sem biografia no jogo) | — | — |
| Christian | (manter) | masc. | pai de Azelante, herói da Geração Dourada de Haven, morto na Ruína Profetizada; "Sir Christian", nunca "Sr." ou "senhor Christian" | — | Sr. Christian, senhor Christian |
| Colossus | Colosso | masc. | chefe da Grande Fenda | — | — |
| Cruelborn | (manter) |  | chefe de Distorção da Nebulosa | — | — |
| Dahlia | (manter) | fem. | personagem central da história (sem biografia no jogo) | a personagem | — |
| Daphne | (manter) | fem. | mãe de Azelante, da Geração Dourada de Haven; "Lady Daphne" = "Dama Daphne" | — | — |
| Dark Grip | Garra Sombria | fem. | monstro | — | — |
| Diallos | (manter) |  | divindade suprema dos Holy Crusaders | — | — |
| Diana | (manter) | fem. | personagem da história (sem biografia no jogo) | — | — |
| Dominion | Dominação | fem. | chefe anjo de Diallos com auréola | o chefe anjo de Diallos | — |
| Elaine | (manter) | fem. | trabalha com o Comandante no Sistema Zero | — | — |
| Elemental Bogart | Bogart Elemental | masc. | monstro de Vida em Chamas; padrão "Elemental X" = "X Elemental" | — | — |
| Elemental Phoenix | Fênix Elemental | fem. | monstro de Vida em Chamas | — | — |
| Elemental Spirit | Espírito Elemental | masc. | chefe da floresta em Vida em Chamas | — | — |
| Eloise | (manter) | fem. | chefe da equipe técnica da Terrascion na SS Nightmare; fria por fora, admira o Comandante | — | — |
| Emilie | (manter) | fem. | personagem da história (sem biografia no jogo) | — | — |
| Eternal Queen | Rainha Eterna | fem. | soberana da Legião dos Invasores | — | — |
| Ethea | (manter) | fem. | Combatente da parte 7 da história principal; pesquisadora do icor, animada e curiosa | — | — |
| Euphina | (manter) | fem. | arma biológica da Klein Bio (Peltion), com medo de ficar sem função | — | — |
| Evil Spirit Alraune | Espírito Maligno Alraune | masc. | monstro de Vida em Chamas | — | — |
| Evil Spirit Argos | Espírito Maligno Argos | masc. | monstro de Vida em Chamas | — | — |
| Evil Spirit Dullahan | Espírito Maligno Dullahan | masc. | monstro de Vida em Chamas; padrão "Evil Spirit X" = "Espírito Maligno X" | — | — |
| Evil Spirit Salamander | Espírito Maligno Salamandra | masc. | monstro de Vida em Chamas | — | — |
| Fairy Gremlin | Fada Gremlin | fem. | monstro de Vida em Chamas | — | — |
| Fairy Lava | Fada Lava | fem. | monstro de Vida em Chamas; padrão "Fairy X" = "Fada X" | — | — |
| Fei | (manter) | fem. | personagem da história (sem biografia no jogo) | — | — |
| Felicity | (manter) | fem. | trabalha com Latiora; brincalhona | — | — |
| Florence | (manter) | fem. | agente da SS Nightmare que manipula plantas; quer devolver a vida vegetal à Terra | — | — |
| Forest Guardian | Guardiã da Floresta | fem. | julga forasteiros com a Roda da Ordem | — | — |
| Formica | (manter) | fem. | Chevalier comandante da Legião, a lança da Legião | — | — |
| Gaya | (manter) | fem. | ex-cobaia GA01; resgatada pelo Comandante, vive na SS Nightmare; procura Narja | — | — |
| Gloomy Beast | Fera Sombria | fem. | monstro | — | — |
| Gloomy Godmother | Madrinha Sombria | fem. | chefe do Vazio (Dádiva da Natureza) | — | — |
| Golden Being | Ser Dourado | masc. |  | — | — |
| Golden Mane | Juba Dourada | fem. | chefe leonina caçada por Tiana; título do episódio 9 | — | — |
| Goto | (manter) | masc. | cozinheiro; trabalha com Maya | — | — |
| Grave Robber | Ladrão de Túmulos | masc. |  | — | — |
| Haru | (manter) | fem. | cadete naval de Clear Harbor; gentil, raramente se irrita; come muito, adora doces | — | — |
| Heidemarie | (manter) | fem. | personagem da história (sem biografia no jogo) | — | — |
| Herald of Judgment | Arauto do Julgamento | masc. | avatar de Diallos; título do episódio 11 | — | — |
| Hilde | (manter) | fem. | personagem da história (sem biografia no jogo) | — | — |
| Hugo | (manter) | masc. | faz-tudo da Azure Merchant Guild (Hugo's Solutions, na Caravan Ark); preguiçoso fora do trabalho | — | — |
| Iona | (manter) | fem. | "a Profeta Iona"; prega a Diallos entre os soldados do Império (cenas 404) | — | — |
| Iris | (manter) | fem. | controla sombras; perdeu a família num acidente e ficou muda por anos; fala pouco e curto | — | — |
| Judas | (manter) | masc. | Crux Cardinalis de Haven, herói da Geração Dourada e protetor de Azelante; "Sir Judas" (sem artigo: "de Sir Judas"), nunca "Sr." ou "senhor Judas" | — | Sr. Judas, senhor Judas |
| Karl | (manter) | masc. | "lobo leal" da White Altair; calado, fiel a Khalipe a ponto de exagerar | — | — |
| Kayron | (manter) | masc. | Desperto sem memória do passado; quer paz; salvou a vida de Bria | — | — |
| Kentris | (manter) |  | chefe de Distorção da Nebulosa | — | — |
| Khalipe | (manter) | fem. | líder da White Altair; carisma gentil, sobrecarregada pela Familia | — | — |
| Kyrken | (manter) |  | divindade de quem Rossweisse é Apóstola | — | — |
| Laine | (manter) |  | o inglês usa "they": formas neutras | — | — |
| Latiora | (manter) | fem. | dona do laboratório no Planeta Altera; "Ms. Latiora" = "Sra. Latiora" | — | — |
| Lepidola | (manter) | fem. | Chevalier dos Invasores que rejeita a Legião (asas violeta); feminina: "tola Lepidola", não "tolo" | — | — |
| Leshy | (manter) | masc. | espírito maligno que ocupa Torres e Fortalezas | — | — |
| Looty | (manter) | masc. | criatura de luz que acompanha o grupo em Vida em Chamas (Burning Life); nome próprio | — | — |
| Lucas | (manter) | masc. | aventureiro animado e atrevido; gêmeo mais velho de Luke; pinta o cabelo de vermelho | — | — |
| Luche | (manter) | fem. | personagem da história (sem biografia no jogo) | — | — |
| Luke | (manter) | masc. | tático frio e direto, gentil por dentro; gêmeo mais novo de Lucas | — | — |
| Luminus | (manter) |  | personagem da história | — | — |
| Luscus | (manter) | masc. | chefe do Interior do Caos (fraqueza: o olho) | — | — |
| Mad Artist | Artista Louco | masc. | cultista que transforma pessoas em arte | — | — |
| Magna | (manter) | fem. | aventureira da White Altair; busca emoção e tesouros, com alegria infantil | — | — |
| Maribell | (manter) | fem. | "Escudo que Abraça": ar distraído, cuida dos outros e abraça quem está sofrendo | — | — |
| Maya | (manter) | fem. | garçonete, trabalha com Goto; às vezes fala de si na 3ª pessoa | — | — |
| Mei Lin | (manter) | fem. | última discípula da tribo Xiang, da Terra; segue o ensinamento de "amar a todos" | — | — |
| Mika | (manter) | fem. | estudante e combatente; detesta violência, mas luta no lugar de alguém que admirava; responsável | — | — |
| Milia | (manter) | fem. | manipula o tempo (White Altair); fala de si na 3ª pessoa por causa da Fissura Temporal | — | — |
| Mosus | (manter) | masc. | pesquisador da Estrela Sombria, o Robô de Musgo | — | — |
| Narja | (manter) | fem. | ex-cobaia NA02 de Peltion; exausta e desiludida; procura Gaya | — | — |
| Nia | (manter) | fem. | autoproclamada maior estrela do rock do universo; confiante, alegre e muito curiosa | — | — |
| Nine | (manter) | fem. | personagem da história (sem biografia no jogo) | — | — |
| Olga | (manter) | fem. | personagem da história (sem biografia no jogo) | — | — |
| Orlea | (manter) | fem. | sacerdotisa que manipula a luz e vê o futuro; emoções contidas, aura enigmática; trabalha com Quinto | — | — |
| Owen | (manter) | masc. | garoto que treina com a lança herdada do pai para cumprir uma promessa | — | — |
| Parthena | (manter) | fem. | personagem da história (sem biografia no jogo) | — | — |
| Pathea | (manter) | fem. | pesquisadora citada na parte 7, destinatária do icor | — | — |
| Pio | (manter) | fem. | bióloga das receitas do Caos | — | — |
| Plague Lord | Senhor da Peste | masc. | chefe de Distorção da Nebulosa | — | — |
| Poacher | Caçador Furtivo | masc. | quem caça espíritos na floresta; não usar "Caçador Ilegal" | — | — |
| Punisher of Resentment | Punidor do Ressentimento | masc. | chefe do Interior do Caos e da Grande Fenda | — | — |
| Quadrille | (manter) | fem. | robô companheira de Ethea; apelido "Quadri" ("a Quadri") | — | — |
| Quinto | (manter) |  | parceiro de trabalho de Orlea; gênero não confirmado | — | — |
| Rei | (manter) | fem. | agente jovem e animada da Terrascion, estudante da SS Edenity; excêntrica, fã da marca "Coco" | — | — |
| Renoa | (manter) | fem. | "Poetisa da Rosa Negra": agente de elite da SS Justitia, fria e de sensibilidade delicada; escreve poesia; quem mais fala na história | — | — |
| Rin | (manter) | fem. | espadachim genial que sonha com o amor destinado e quer ser uma noiva comum | — | — |
| Rita | (manter) | fem. | personagem da história (sem biografia no jogo) | — | — |
| Roger Scar | (manter) | masc. | mestre da Estrela Sombria; arrogante | — | — |
| Rossweisse | (manter) | fem. | Apóstola de Kyrken ("a Apóstola") | — | — |
| Sara | (manter) | fem. | arqueira de força descomunal e muito medrosa (White Altair) | — | — |
| Scout Identifier | Identificador Batedor | masc. | monstro | — | — |
| Selena | (manter) | fem. | atiradora de elite da White Altair, tão discreta que todos esquecem dela | — | — |
| Senior Vassal | Vassalo Ancião | masc. | espírito da floresta (escama) | — | — |
| Seraphim of Pain | Serafim da Dor | masc. | monstro | — | — |
| Seraphion | (manter) |  | chefe de Distorção da Nebulosa | — | — |
| Sereniel | (manter) | fem. | personagem da história (sem biografia no jogo) | — | — |
| Siegrune | (manter) | fem. | personagem da história (sem biografia no jogo) | — | — |
| Sig | (manter) | fem. | personagem da história (sem biografia no jogo) | — | — |
| Sir Kowalski | (manter) | masc. | "o Sir Kowalski"; nome próprio | — | — |
| Slaughter | Massacre | masc. | chefe anjo de Diallos (lança elétrica); "o Massacre" | — | — |
| Slave Trader | Mercador de Escravos | masc. |  | — | — |
| Solia | (manter) | fem. | pioneira da família Leos (Sileyma); excêntrica, gentil do seu jeito | — | — |
| Sorrowful Godfather | Padrinho Pesaroso | masc. | chefe do Vazio que devora olhos | — | — |
| Spirit Kefox | Espírito Kefox | masc. | monstro de Vida em Chamas | — | — |
| Suppressed Servant | Servo Suprimido | masc. | chefe da Grande Fenda | — | — |
| Sweet Dream | Doce Sonho | masc. | criatura do Vazio que devora mentes | — | — |
| T350-RS | (manter) |  | robô de combate da Ironrain, apelidado "Lata" (Tin Can); pronome "it" no inglês | — | — |
| Tenebria | (manter) | fem. | personagem da história (sem biografia no jogo) | — | — |
| Tiphera | (manter) | fem. | personagem da história (sem biografia no jogo) | — | — |
| Tonya | (manter) | fem. | Parceira da parte 7; companheira de Ethea, desconfiada | — | — |
| Tressa | (manter) | fem. | agente da SS Nightmare perseguida pelo azar; sente culpa por envolver os outros | — | — |
| Veronica | (manter) | fem. | coelha criada por um pai rato, em crise de identidade; quer ser vilã da Black Spica, mas faz o bem | — | — |
| Viadeus | (manter) |  | chefe de Distorção da Nebulosa | — | — |
| Vine Lord | Senhor das Vinhas | masc. | monstro de Vida em Chamas | — | — |
| Volcanic Bomb | Bomba Vulcânica | fem. | monstro de Vida em Chamas | — | — |
| Wailing Prodigal | Pródigo Lamurioso | masc. | chefe; a simulação é "Desafio - Um Pródigo Lamurioso" | — | — |
| Waltraute | (manter) | fem. | chefe; rival de Rossweisse | — | — |
| Winged Humanoid Beast | Fera Humanoide Alada | fem. | monstro | — | — |
| Wolves Bane | Mata-Lobos | masc. | predador do Caos | — | — |
| Woman Within the Fog | Mulher na Névoa | fem. | líder da seita da Ordem do Caos; título do episódio 13 | — | — |
| Yuki | (manter) | fem. | vice-diretora do SID; brincalhona e provocadora, séria quando precisa | — | — |
| Yuri | (manter) | fem. | pirralha da Black Spica, engenheira talentosa que só faz pegadinhas | — | — |
| Zero | (manter) |  | IA do Projeto Caos Zero que roda o Sistema Zero (no texto também aparece em "Zero In", mecânica) | a IA; em "Zero In" (Mira Travada), não é o nome | — |

**Facções, organizações e espécies**

| Inglês | PT-BR (usar) | Gênero | Notas | Contexto | Variantes (corrigir) |
|---|---|---|---|---|---|
| Abyssal Bug | Inseto Abissal | masc. | espécie de Invasor | — | — |
| Apostle | Apóstolo | masc. | ser além do véu escolhido pelos deuses; no feminino, "Apóstola" (Rossweisse) | — | — |
| Arkhianon | (manter) |  | central de operações dos Protos do Império, na Ark Trion; sempre no feminino e com artigo ("a Arkhianon", "da Arkhianon", "na Arkhianon"); "Empire Arkhianon" = "a Arkhianon do Império"; o passe "Suprimentos Arkhianon" fica sem artigo | — | o Arkhianon, do Arkhianon, no Arkhianon |
| Azure | (manter) |  | espécie da Stella Familia de sangue mais puro | a espécie da Stella Familia | — |
| Azure Merchant Guild | Guilda Mercante Azure | fem. | guilda só da espécie Azure, sediada na Caravan Ark | — | — |
| Black Spica | (manter) |  | Familia que aceita qualquer serviço que pague bem | — | — |
| Chaos Expeditionary Alliance of Neutral Nations | Aliança Expedicionária do Caos das Nações Neutras | fem. |  | — | — |
| Chaos Provisioner | Fornecedor do Caos | masc. | quem caça e cozinha no Caos; feminino "Fornecedora do Caos" | — | — |
| Chevalier | (manter) | masc. | título dos guerreiros de elite da Legião; comum de dois gêneros ("a Chevalier Formica") | — | — |
| Empire | Império | masc. |  | — | — |
| Evil Spirit | Espírito Maligno | masc. | espíritos corrompidos da floresta; minúsculo se o inglês também for | — | — |
| Familia | (manter) | fem. | cada grupo da Stella Familia ("a Familia") | — | — |
| Fireteam Fox | Esquadrão Raposa | masc. | esquadrão de Hilde, da Ironrain; Fox Platoon = Pelotão Raposa | — | Equipe Fox, Equipe Raposa, Esquadrão Fox |
| Forest Guide | Guia da Floresta | masc. | jovem que indica o caminho nos encontros | — | — |
| Forest Keeper | Guardião da Floresta | masc. | protege o Broto nos encontros de Evolução Semeada; traços infantis | o jovem que protege o Broto (cena 405): o inglês usa "it" | — |
| Forest Keeper | Guardiã da Floresta | fem. | a mesma de "Forest Guardian" | a personagem adulta das cenas 804 e 905 e o monstro: o inglês usa "her" | — |
| forest's proxy | representante da floresta | fem. | "a representante da floresta", a mesma pessoa que a Guardiã da Floresta | — | emissário da floresta |
| Herald | Arauto | masc. | ser além do véu que age em nome dos deuses | — | — |
| Holy Crusaders | Cruzados Sagrados | masc. |  | — | — |
| Invaders | Invasores | masc. |  | — | — |
| Ironrain | (manter) |  | aliança de Arks que se declarou independente do Império Xera | — | — |
| Kaguya Pharmaceutical | Farmacêutica Kaguya | fem. | empresa farmacêutica ("a Farmacêutica Kaguya") | — | Kaguya Farmacêutica |
| Legion | Legião | fem. | o exército dos Invasores | — | — |
| Nihilum | (manter) |  | facção de monstros | — | — |
| Peltion | (manter) |  | Ark livre comandada por corporações; ex-membro da Terrascion | — | — |
| Progenitor | (manter) | masc. | ancestrais abençoados pelas estrelas, origem da Stella Familia | — | — |
| Seven Kings | Sete Reis | masc. | os sete líderes dos piratas e fora da lei; fica "Sete Reis" mesmo com integrantes mulheres, como Elia | — | Sete Soberanas, Sete Soberanos |
| Shell Bug | Inseto-Concha | masc. | espécie de Invasor | — | — |
| Sileyma | (manter) |  | espécie dos "Descendentes dos Deuses" | — | — |
| Special Investigations Department | Departamento de Investigações Especiais | masc. | da Terrascion; a sigla SID fica como está, no masculino: "o SID", "do SID" | — | — |
| Stella Familia | (manter) | fem. | raça descendente dos "Progenitores"; nome próprio, como Black Spica | — | Família Stella, Facção Stella Familia |
| Terrascion | (manter) |  | aliança das Arks que fugiram da Terra | — | — |
| Wanderer | Andarilho | masc. | quem vaga pelo espaço sem afiliação | — | — |
| White Altair | (manter) | fem. | sindicato do crime "não letal" liderado por Khalipe; nome próprio, como Black Spica | — | Altair Branco |
| Wolf Platoon | Pelotão Lobo | masc. | mercenários da Ironrain liderados por Beryl ("a Comandante" nas falas do pelotão) | — | Pelotão Wolf |
| Xera Empire | Império Xera | masc. | facção mais poderosa da Galáxia do Caos, governada pelos Xeran | — | — |
| Xeran | (manter) |  | espécie que governa o Império Xera | — | — |

**Lugares e naves**

| Inglês | PT-BR (usar) | Gênero | Notas | Contexto | Variantes (corrigir) |
|---|---|---|---|---|---|
| Academy House | Moradias da Academia | fem. | área de excursão, na Academia; plural em português | — | — |
| Adventure Starport | Porto Estelar da Aventura | masc. | área de excursão, no Resort | — | — |
| Ark City | Cidade Ark | fem. | confirmado no teste C | — | — |
| Ark Service Network | Rede de Serviços da Ark | fem. | área de excursão, na Avenida Principal | — | — |
| Ark Trion | (manter) |  | Ark com a administração do Império; nos nomes próprios, "Ark" fica em inglês | — | — |
| Caravan Ark | (manter) |  | Ark da Azure Merchant Guild | — | — |
| Central City | Cidade Central | fem. | área de excursão, na Avenida Principal | — | — |
| Chaos Galaxy | Galáxia do Caos | fem. |  | — | — |
| Chaos Lab | Laboratório do Caos | masc. | área de excursão, na Academia | — | — |
| City of Mist | Cidade da Névoa | fem. | Caos no planeta Siren | — | — |
| Dellang Shop | Loja Dellang | fem. |  | — | — |
| Dimensional Tunnel | Túnel Dimensional | masc. |  | — | — |
| Dispatch Support Station | Estação de Apoio de Envio | fem. | área de descanso, com Criar Pratos e Apoio de Envio | — | — |
| Distorted Life | Vida Distorcida | fem. | área não identificada de Vida em Chamas | — | — |
| Earth | Terra | fem. | berço da humanidade, abandonada em 36 horas por causa do Caos | — | — |
| Ecology Architect | Arquitetura Ecológica | fem. | área de excursão, no Resort | — | — |
| Edenity | (manter) |  | a nave escola SS Edenity | — | — |
| Elvera | (manter) |  | planeta gêmeo de Speitz | — | — |
| End of Memories | Fim das Memórias | masc. | área final do Bastião Celestial | — | — |
| Epione Center | Centro Epione | masc. | centro médico de saúde mental dos agentes | — | — |
| Eternal Flame | Chama Eterna | fem. | área não identificada de Vida em Chamas; também equipamentos (Chama Eterna Pálida, Brilhante) | — | — |
| Financial Plaza | Praça Financeira | fem. | área de excursão, no Distrito Administrativo | — | — |
| Golden Trail | Trilha Dourada | fem. |  | — | — |
| Gray Market | Mercado Paralelo | masc. |  | — | — |
| Haven | (manter) |  | Ark central dos Holy Crusaders | — | — |
| Heritage Museum | Museu do Patrimônio | masc. | área de excursão, no Distrito Administrativo | — | — |
| Hull Factory | Fábrica de Cascos | fem. |  | — | — |
| Kaleidoscope Hatchery | Incubadora Caleidoscópio | fem. |  | — | — |
| Laboratory 0 | Laboratório 0 | masc. |  | — | — |
| Laino | (manter) |  | planeta do sistema Poseidon, lar dos elementais | — | — |
| Level Up Hub | Centro Level Up | masc. | área de excursão, na Academia | — | — |
| Lumen Trap | Armadilha de Lumen | fem. | área não identificada de Vida em Chamas (Dark Star Lumen Trap = Armadilha de Lumen da Estrela Sombria) | — | — |
| Luminus's Call | Chamado de Luminus | masc. | área não identificada de Vida em Chamas | — | — |
| Mecha Tower | Torre Mecha | fem. | prédio da Cidade Ark | — | — |
| Mega Stadium | Mega Estádio | masc. | área de excursão, no Distrito Administrativo | — | — |
| Memory Garden | Jardim da Memória | masc. | área não identificada de Vida em Chamas | — | — |
| Memory Thief | Ladrão de Memórias | masc. | área não identificada de Vida em Chamas | — | — |
| Multiplying Form | Forma que se Multiplica | fem. | área não identificada de Vida em Chamas | — | — |
| Nightmare | (manter) | fem. | a nave (SS Nightmare): "a Nightmare" | a nave: "a SS Nightmare", "a Nightmare" | — |
| Nightmare Dream Park | Parque dos Sonhos Nightmare | masc. | evento do Carnaval Nightmare | — | — |
| Omatsuri Town | Vila Omatsuri | fem. | área de excursão, no Resort | — | — |
| Paradise Resort | Resort Paraíso | masc. | área de excursão, no Resort | — | — |
| Refracted Desire | Desejo Refratado | masc. | área não identificada da Incubadora Caleidoscópio | — | — |
| Sacred Tree | Árvore Sagrada | fem. | árvore que ligava as florestas | — | — |
| Silence Street | Rua do Silêncio | fem. | Caos de pequeno porte na Terra | — | — |
| Siren | (manter) |  | planeta enevoado do sistema Poseidon | — | — |
| Speitz | (manter) |  | planeta do cinturão Silk Road | — | — |
| Spirit Embracing Light | Espírito que Abraça a Luz | masc. | área não identificada de Vida em Chamas | — | — |
| SS Justitia | (manter) | fem. | nave de Renoa e Wilhelmina: "a SS Justitia" | — | — |
| Stalk of Life | Haste da Vida | fem. | área não identificada de Vida em Chamas | — | — |
| Stella Market | Mercado Stella | masc. | evento da bolsa de valores | — | — |
| Swamp of Judgment | Pântano do Julgamento | masc. | Caos no subterrâneo de Laino | — | — |
| The Blue Pot | o Pote Azul | masc. | Caos de pequeno porte na Terra | — | — |
| The Foretold Ruin | a Ruína Profetizada | fem. | Caos de porte ultragrande na Terra | — | — |
| Theater of Illusions | Teatro das Ilusões | masc. |  | — | — |
| Traces of Obliteration | Vestígios da Aniquilação | masc. | área não identificada de Vida em Chamas | — | — |
| Transference of Sadness | Transferência da Tristeza | fem. | área não identificada de Vida em Chamas | — | — |
| Twin Star's Shadow | Sombra das Estrelas Gêmeas | fem. | Caos de médio porte entre Speitz e Elvera | — | — |
| Unidentified Area | Área Não Identificada | fem. |  | — | — |
| World Tree | Árvore do Mundo | fem. | árvore cujos esporos são os Lumen | — | — |

**Conceitos do mundo**

| Inglês | PT-BR (usar) | Gênero | Notas | Contexto | Variantes (corrigir) |
|---|---|---|---|---|---|
| Aether | Éter | masc. |  | — | — |
| Affinity | Afinidade | fem. |  | — | — |
| Agent | Agente |  |  | — | — |
| Archetype | Arquétipo | masc. | cartas de Tiphera: "carta Arquétipo" | — | — |
| Ark | Arca | fem. | as naves-cidade das facções; plural "Arcas" | a nave-cidade, como palavra comum: "a Arca", "as Arcas" | — |
| Ark | (manter) |  |  | dentro de nome próprio: Cidade Ark, Ark Trion, Caravan Ark | — |
| Awakened One | Desperto | masc. |  | — | — |
| Azureflame | Chama Azul | fem. | prefixo de monstros: "Azureflame Bullet" = "Bala de Chama Azul" | — | — |
| Black Monolith | Monólito Negro | masc. |  | — | — |
| Bloodstone | Pedra de Sangue | fem. | pedra da Ordem do Caos; Crimson Bloodstone = Pedra de Sangue Carmesim | — | — |
| Breakdown | Colapso | masc. | colapso mental | — | — |
| Chaos | Caos | masc. | confirmado no teste C | — | — |
| Chaos Bloom | Expansão do Caos | fem. | o avanço do Caos a partir do núcleo | — | — |
| Chaos Contamination | Contaminação do Caos | fem. | "Chaos Contamination Level" = Nível de Contaminação do Caos | — | — |
| Chaos Core | Núcleo do Caos | masc. |  | — | — |
| Chaos Interior | Interior do Caos | masc. |  | — | — |
| Chaos Outskirts | Periferia do Caos | fem. | zona de baixa contaminação | — | — |
| Chaos Purge | Expurgo do Caos | masc. |  | — | — |
| Chaos relic | relíquia do Caos | fem. | objeto ligado ao Caos, como o que Judas usa em Haven; nunca "artefato" | — | artefato do Caos |
| Chaos Storm | Tempestade do Caos | fem. |  | — | — |
| Chaos Zero Project | Projeto Caos Zero | masc. |  | — | — |
| Chimeranite | (manter) | masc. | mineral dos experimentos da Kaguya Pharmaceutical; nome próprio, como na maior parte do PT | — | Quimeranita |
| Clockwork of Time | Mecanismo do Tempo | masc. | recurso gasto ao usar a Oração (Prayer) na Cidade Ark | — | — |
| Combatant | Combatente |  | confirmado no teste C | — | — |
| Contamination Zone | Zona de Contaminação | fem. | área tomada pela contaminação | — | — |
| Counseling | Aconselhamento | masc. | sessões com os Combatentes | — | — |
| Credits | Créditos | masc. | moeda | — | — |
| Dahlia | dália | fem. | minúscula no meio da frase | a flor; Dahlia comenta que tem o mesmo nome | — |
| Dark Star | Estrela Sombria | fem. |  | — | — |
| Deep Trauma | Trauma Profundo | masc. |  | — | — |
| Distortion | Distorção | fem. |  | — | — |
| Dominion | Domínio | masc. |  | território ou poder: "Dominion of Kyrken" = Domínio de Kyrken; "Dominion Shard" = Fragmento de Domínio | — |
| Ebony Lumen | Lumen Ébano | masc. | plural "Lumens Ébano"; diferente de Black Lumen (Lumen Negro) | — | Lumen de Ébano, Lumens de Ébano |
| Embers of Life | Brasas da Vida | fem. | origem da floresta; item do evento | — | — |
| Enrapturing Crystal | Cristal Arrebatador | masc. | recurso da temporada 4 | — | — |
| Epiphany | Epifania | fem. |  | — | — |
| Essence of Evolution | Essência da Evolução | fem. | essência que sincroniza os Invasores com a Legião | — | — |
| Faint Memory | Memória Esmaecida | fem. | pontos dos Dados Salvos (lost_data); plural Memórias Esmaecidas. Não é o Desmaio do combate | — | Memória de Desmaio |
| Fan Cheers | Aplausos dos Fãs | masc. | moeda do evento Melodia no Pico Mais Alto | — | — |
| Fate | Destino | masc. |  | — | — |
| Flawless Melody | Melodia Impecável | fem. | recurso da temporada 3 | — | — |
| Flower of Life | Flor da Vida | fem. | flor que expande a floresta | — | — |
| Galactic Disaster | Desastre Galáctico | masc. |  | — | — |
| Galactic Medal | Medalha Galáctica | fem. |  | — | — |
| Greatsword | Espada larga | fem. |  | a arma, na narração (a de Nine) | — |
| Greatsword | Montante | masc. | "o Montante Aquila" | o nome da arma de Khalipe, Greatsword Aquila | — |
| Harmonization | Harmonização | fem. |  | — | — |
| Hyperspace | Hiperespaço | masc. |  | — | — |
| ichor | icor | masc. | substância da parte 7; minúsculo no meio da frase, como no inglês | — | — |
| Intangible Piece | Peça Intangível | fem. |  | — | — |
| Legionization | Legionização | fem. |  | — | — |
| Life Core | Núcleo Vital | masc. | dispositivo que traz o agente de volta à nave-mãe | — | — |
| Life Force | Força Vital | fem. | energia da floresta | — | — |
| Lumen | (manter) |  |  | — | — |
| Memory Fragment | Fragmento de Memória | masc. |  | — | — |
| Morale | Moral | fem. |  | — | — |
| Mothership | nave-mãe | fem. |  | — | — |
| Mutation | Mutação | fem. |  | — | — |
| Nebula | Nebulosa | fem. |  | — | — |
| Nebula Distortion | Distorção da Nebulosa | fem. |  | — | — |
| Nightmare | Pesadelo | masc. |  | sonho ruim, inclusive em títulos de episódio, conquistas e equipamentos | — |
| Nightmare Token | Ficha Nightmare | fem. | item do evento de compras do 1º aniversário | — | — |
| Oblivion | Esquecimento | masc. | sintoma da exposição ao Caos: perda de memória | perda de memória causada pelo Caos, e a habilidade com esse nome | Oblivion |
| Oblivion | Oblívio | masc. |  | o "Monstro do Oblívio" da história | — |
| Ore Vein | Veio de Minério | masc. |  | — | — |
| Partner | Parceiro | masc. |  | unidade de apoio no jogo (Partner, Parceiro) | — |
| Partner | Par | masc. |  | par romântico, de dança ou de encontro: "fated partner" = par predestinado | — |
| Planned Revelation | Revelação Planejada | fem. |  | — | — |
| Policy | Política | fem. | políticas da Cidade Ark | as políticas que o Comandante aprova na Cidade Ark | — |
| Policy | Medida | fem. |  | regra ou prática adotada por empresa ou órgão | — |
| Primordial Discord | Discórdia Primordial | fem. | origem da Discórdia, na Bíblia da Ordem do Caos | — | — |
| Prism Module | Módulo Prisma | masc. |  | — | — |
| Protos | (manter) |  | arma contra o Caos criada pelo Império; o protagonista é um Protos; invariável ("um Protos", "uma Protos") | — | — |
| Psychotherapy | Psicoterapia | fem. | tratamento do trauma no Centro Epione | — | — |
| Pure White Fragment | Fragmento Branco Puro | masc. | recurso da temporada 1 | — | — |
| Radiant Life | Vida Radiante | fem. | recurso da temporada 2 | — | — |
| Rare Species | Espécie Rara | fem. |  | — | — |
| Remnants | Remanescentes |  |  | grupo de sobreviventes ou inimigos que restaram | — |
| Remnants | Vestígios | masc. | também "Resquícios" em nomes já fixados (Resquícios de Ouro) | marcas ou sinais do que passou: memória, sonho, sucessão, fracasso | — |
| Remnants | Restos | masc. |  | sobras de coisas: destroços, cinzas, itens | — |
| Routine Report | Relatório de Rotina | masc. |  | — | — |
| Rune Circuit | Circuito Rúnico | masc. |  | — | — |
| Save Data | Dados Salvos | masc. | mecânica que guarda o deck | — | — |
| Shackle | Grilhão | masc. | o objeto da ordem da floresta, com lado luminoso e lado sombrio | — | — |
| Singularity | Singularidade | fem. |  | — | — |
| Sprout | Broto | masc. | planta impregnada de Força Vital | — | — |
| Stress | Estresse | masc. |  | — | — |
| Teachings of the Void | Ensinamentos do Vazio | masc. | doutrina do Vazio | — | — |
| Transmitter | Transmissor | masc. |  | — | — |
| Void | Vazio | masc. | também é atributo | — | — |
| Waypoint | Ponto de Retorno | masc. | ponto instalado no Caos para reabastecer e voltar à nave; também o ícone do mapa; "Waypoint Recall" (Torre) = "Retorno" | — | Ponto de Passagem, Ponto de Teleporte, Ponto de Rota |
| Wheel of Order | Roda da Ordem | fem. | com ela o Guardião da Floresta julga | — | — |
| Zero System | Sistema Zero | masc. |  | — | — |

**Modos, menus e sistemas**

| Inglês | PT-BR (usar) | Gênero | Notas | Contexto | Variantes (corrigir) |
|---|---|---|---|---|---|
| Amplified Distress Signal | Sinal de Socorro Amplificado | masc. | nome dos gachas de destaque ("Sinal de Socorro Amplificado: Haru"); aprovado na v0.9 | — | — |
| Battle Mission | Missão de Batalha | fem. |  | — | — |
| Captain Level | Nível de Comandante | masc. |  | — | — |
| Chapter | Capítulo | masc. |  | — | — |
| Codex | Códice | masc. |  | — | — |
| Core Break | Quebra de Núcleo | fem. | Operação Conjunta | — | — |
| Dimensional Twilight | Crepúsculo Dimensional | masc. | fase da Bacia do Hiperespaço, par de Alvorada Dimensional | — | Ocaso Dimensional |
| Dispatch Support | Apoio de Envio | masc. | modo que rende ingredientes para os pratos | — | — |
| Elite Battle | Batalha de Elite | fem. |  | — | — |
| Episode | Episódio | masc. |  | — | — |
| Equipment | Equipamento | masc. |  | — | — |
| Event Encounter | Encontro de Evento | masc. |  | — | — |
| Operation Command | Comando Operacional | masc. | confirmado no teste C | — | — |
| Operation: Firebreak | Operação: Corta-Fogo | fem. | evento da temporada 2 | — | Aceiro |
| Rate Up | Chance Aumentada | fem. | gacha e banners: "Resgate com Chance Aumentada"; aprovado na v0.9 | nome do evento ou do Resgate: "Combatente com Chance Aumentada" | Aumento de Taxa, Aumento de Chance |
| Rate Up | Em destaque |  |  | a unidade anunciada: "Rate-Up Combatant" nas regras = Combatente em destaque | — |
| Ravage | Devastação | fem. |  | missão "Chaos Core Ravage" = Devastação do Núcleo do Caos | — |
| Rearguard | Retaguarda | fem. | segunda equipe contra o chefe do Desastre, par da Vanguarda; aprovado na v0.9 | — | — |
| Rescue | Resgate | masc. | gacha; confirmado no teste C | — | — |
| Season | Temporada | fem. |  | — | — |
| Seeded Evolution | Evolução Semeada | fem. | temporada do Caos do build 229 | — | — |
| Simulation | Simulação | fem. | confirmado no teste C | — | — |
| Sortie | Incursão | fem. |  | — | — |
| Story | História | fem. | confirmado no teste C | — | — |
| Sub Story | História Secundária | fem. |  | — | — |
| Trauma Code | Código Trauma | masc. |  | — | — |

**Combate e efeitos**

| Inglês | PT-BR (usar) | Gênero | Notas | Contexto | Variantes (corrigir) |
|---|---|---|---|---|---|
| Action Count | Contagem de Ações | fem. |  | — | — |
| Action Point | Ponto de Ação | masc. | sigla AP = PA | — | AP |
| Agony | Agonia | fem. |  | — | — |
| Attack | Ataque | masc. |  | substantivo: a carta, a ação e o atributo | — |
| Barrier | Barreira | fem. |  | — | — |
| Bind | Amarra | fem. |  | — | — |
| Bleed | Sangramento | masc. |  | — | — |
| Boss | Chefe | masc. |  | — | — |
| Break | Quebra | fem. |  | efeito de combate, inclusive em "Core Break" (Quebra de Núcleo) | — |
| Break | Colapso | masc. | o mesmo que Breakdown | estado do Combatente com Estresse no máximo ("Break state") | — |
| Bullet | Bala | fem. | "Handgun Bullet" = Bala de Pistola | — | Munição |
| Burn | Queimadura | fem. |  | efeito de combate | — |
| Burning Life | Vida em Chamas | fem. |  | — | — |
| Contamination | Contaminação | fem. | também a carta de efeito negativo | — | — |
| Coordinated Attack | Ataque Coordenado | masc. |  | — | — |
| Cost | Custo | masc. |  | — | — |
| Counterattack | Contra-ataque | masc. |  | — | — |
| Creation | Criação | fem. |  | — | — |
| Critical | Crítico | masc. |  | — | — |
| Critical Chance | Chance de Crítico | fem. |  | — | — |
| Critical Damage | Dano Crítico | masc. |  | — | — |
| Curse | Maldição | fem. |  | — | — |
| Damage | Dano | masc. |  | — | — |
| Damage Amount | Aumento de Dano | masc. | "+40% de Aumento de Dano para as cartas"; também em nomes de atributo | bônus no formato "+N%" | Quantidade de Dano |
| Damage Amount | Dano | masc. | "aumenta em 20% o Dano", "-15% de Dano sofrido", "+10% de Dano base", "25% do Dano causado" | com verbo, redução, ou Dano base, de Fraqueza, sofrido ou causado | Quantidade de Dano |
| Damage Reduction | Redução de Dano | fem. |  | — | — |
| Defense | Defesa | fem. |  | — | — |
| Defense-Based Damage | Dano Baseado em Defesa | masc. |  | — | — |
| Discard | Descartar |  |  | — | — |
| Discard Pile | Pilha de Descarte | fem. |  | — | — |
| Draw | Comprar |  | comprar cartas | comprar cartas do baralho | — |
| Draw Pile | Pilha de Compra | fem. |  | — | — |
| Ego Point | Ponto de Ego | masc. | sigla EP = PE | — | — |
| Elite | (manter) | fem. |  | — | — |
| Evasion | Esquiva | fem. |  | efeito de combate e atributo | — |
| Event Horizon | Horizonte de Eventos | masc. | efeito de combatente | — | — |
| Exhaust | Exaurir |  | palavra-chave de carta | — | — |
| Exhaust Pile | Pilha de Exaustão | fem. |  | — | — |
| Extra Attack | Ataque Extra | masc. |  | — | — |
| Faint | Desmaio | masc. |  | estado do Combatente que cai em batalha | — |
| Fixed Damage | Dano Fixo | masc. |  | — | — |
| Fixed Heal | Cura Fixa | fem. |  | — | — |
| Fixed Shield | Escudo Fixo | masc. |  | — | — |
| Focus | Foco | masc. |  | efeito de combate | — |
| Fracture | Fratura | fem. |  | — | — |
| Freeze | Congelamento | masc. |  | — | — |
| Full Course | Menu Completo | masc. | efeito de equipar as três categorias de Cartas de Prato | — | — |
| Graveyard | Cemitério | masc. |  | — | — |
| Guilt | Culpa | fem. | efeito de encontro | — | — |
| Haste | Pressa | fem. |  | — | — |
| Heal | Curar | masc. | palavra-chave; nas cartas (Cura 84%) e como substantivo é "Cura" | — | — |
| Health | Vida | fem. |  | atributo e barra de vida | — |
| Honed Edge | Fio Aguçado | masc. | efeito de combatente | — | — |
| Hunger | Fome | fem. |  | — | — |
| Hypermelting | Hiperderretimento | masc. | efeito das cartas de Justiça; Melting = Derretimento | — | — |
| Immunity | Imunidade | fem. |  | — | — |
| Impair | Debilitação | fem. |  | — | — |
| Iniquity | Iniquidade | fem. | efeito do chefe Shavrakhar/Waltraute; par com Guilt | — | — |
| Inspiration | Inspiração | fem. |  | — | — |
| Linked | Vinculado | masc. |  | — | — |
| Lux Engraving | Gravação Lux | fem. |  | — | — |
| Mark | Marca | fem. |  | — | — |
| Metallization | Metalização | fem. |  | — | Metallization |
| Monster | Monstro | masc. |  | — | — |
| Poison | Veneno | masc. |  | — | — |
| Powder Snow | Neve em Pó | fem. | efeito do conjunto Floco de Neve do Nosso Primeiro Encontro | — | — |
| Primonium Shard | Fragmento de Primonium | masc. | efeito do chefe Pharanes | — | — |
| Protection | Proteção | fem. |  | — | — |
| Quietus | Quietude | fem. |  | — | — |
| Rapid Speed | Celeridade | fem. |  | — | — |
| Ravage | Ruína | fem. |  | efeito que o inimigo sofre ao perder a Tenacidade, e "Attribute Ravage" (Ruína de Atributo) | — |
| Recover | Recuperar |  | palavra-chave de carta | — | — |
| Regeneration | Regeneração | fem. |  | — | — |
| Reload | Recarregar |  | o substantivo é "Recarga" | — | Reload |
| Resolve | Determinação | fem. | par de Morale (Moral) | efeito de combate, par de Morale (Moral) | — |
| Retain | Reter |  | palavra-chave de carta | palavra-chave: a carta fica na mão no fim do turno | — |
| Retain | Manter |  | "Mantém" | Escudo, PA, postura ou efeito que continua ativo | — |
| Safeguard | Salvaguarda | fem. | efeito do chefe no ranking do Desastre; nas histórias, "safeguard" comum é "proteção"; aprovado na v0.9 | — | — |
| Scorched | Chamuscado | masc. |  | — | — |
| Shape Enhancement | Aprimoramento de Forma | masc. | efeito de combatente | — | — |
| Shield | Escudo | masc. |  | — | — |
| Shock | Choque | masc. |  | — | — |
| Stealth | Furtividade | fem. |  | — | — |
| Stun | Atordoamento | masc. |  | — | — |
| Swarm Enhancement | Fortalecimento do Enxame | masc. | efeito do chefe Aavarck | — | — |
| Taunt | Provocação | fem. |  | — | — |
| Tenacity | Tenacidade | fem. |  | — | — |
| Tenacity Damage | Dano de Tenacidade | masc. |  | — | — |
| Umbra Engraving | Gravação Umbra | fem. |  | — | — |
| Unique | Única |  | palavra-chave de carta | — | — |
| Voracity | Voracidade | fem. |  | — | — |
| Vulnerable | Vulnerável |  |  | — | — |
| Weaken | Enfraquecer |  |  | — | — |
| Weakness | Fraqueza | fem. |  | — | — |
| Zero In | Mira Travada | fem. | efeito de Hilde | — | — |

**Cartas e classes**

| Inglês | PT-BR (usar) | Gênero | Notas | Contexto | Variantes (corrigir) |
|---|---|---|---|---|---|
| Adagio | (manter) | masc. | carta da Nia; fica o termo musical italiano | — | — |
| Anchor Pointer | Mira da Âncora | fem. |  | — | — |
| Arena Card | Carta de Arena | fem. |  | — | — |
| Attack Card | Carta de Ataque | fem. |  | — | — |
| Azure | Celeste |  | "Azure Fury" = "Fúria Azul-Celeste" | a cor, em nomes de cartas e efeitos (Chama Celeste, Lumen Celeste) | — |
| Basic Card | Carta Básica | fem. |  | — | — |
| Blessing of Waves | Bênção das Ondas | fem. | carta | — | — |
| Blooming Energy | Energia em Flor | fem. | série de cartas da Dahlia (Ímpeto, Perseguição, Plena Floração) | — | — |
| Bottomless Hunger | Fome Insaciável | fem. |  | — | — |
| Common Card | Carta Comum | fem. |  | — | — |
| Contaminated Spore | Esporo Contaminado | masc. | carta de Vida em Chamas | — | — |
| Controller | Controlador | masc. | classe | — | — |
| Course Number | Número da Etapa | masc. | ordem em que os pratos aparecem na batalha | — | — |
| Dark Blade | Lâmina Sombria | fem. | carta | — | — |
| Dark Mist Sword | Espada da Névoa Sombria | fem. | carta e técnica | — | — |
| Desire Card | Carta do Desejo | fem. | temporada Luz Estilhaçada e Garra; sinergias Pesquisa, Controle, Posse e Sobrevivência | — | — |
| Dice Trick | Truque dos Dados | masc. | carta | — | — |
| Dish Card | Carta de Prato | fem. | cartas de culinária da temporada Evolução Semeada | — | — |
| Ego | (manter) | masc. |  | — | — |
| Ego Skill | Habilidade de Ego | fem. |  | — | — |
| Energy Charge | Carga de Energia | fem. | carta | — | — |
| Etched Memory | Memória Gravada | fem. | carta de Memória Estilhaçada convertida no Interior | — | — |
| Fate Imprint | Marca do Destino | fem. | carta da Arconte do Tempo | — | — |
| Flashbang | Granada de Atordoamento | fem. | carta | — | — |
| Flicker Blade | Lâmina Cintilante | fem. | carta da Rossweisse; variações Amplificada, Ciclo, Égide, Lampejo e Livre | — | — |
| Fluttering Embers | Brasas Esvoaçantes | fem. | carta de Blazebell | — | — |
| Friends from Fairy Tales | Amigos dos Contos de Fadas | masc. | carta | — | — |
| Frost Charge | Investida Gélida | fem. | carta; aparece em Dados Salvos e Epifanias | — | Carga Gélida |
| Full Metal Hurricane | Furacão de Metal | masc. | carta; aparece em Dados Salvos e Epifanias | — | — |
| G Chord | Acorde de Sol | masc. | carta da Nia; é o acorde musical (a arte mostra a guitarra) | — | — |
| Greatsword | Espadão | masc. | "cartas Espadão" | tipo de carta | — |
| Guilty Pleasure | Prazer Culposo | masc. | carta da Beryl | — | — |
| Heart Breaker | Parte-Corações | fem. | carta de Diana; par com Heart Shaker = Abala-Corações | — | — |
| Heart Shaker | Abala-Corações | fem. | carta de Diana | — | — |
| Hollow Verdict | Veredito Vazio | masc. | carta da Arabella | — | — |
| Homing Arrow | Flecha Teleguiada | fem. | carta da Hilde; variações Grande e Fratura | — | — |
| Hunter | Caçador | masc. | classe | — | — |
| Knife Toss | Arremesso de Faca | masc. | carta | — | — |
| Machine Gun | Metralhadora | fem. | carta | — | — |
| Mana Field | Campo de Mana | masc. | carta | — | — |
| Memory Card | Carta de Memória | fem. | temporada Uma Promessa sobre a Neve | — | — |
| Monster Card | Carta de Monstro | fem. |  | — | — |
| Mutant | Mutante |  |  | — | — |
| Neutral Card | Carta Neutra | fem. |  | — | — |
| Oath of Vanity | Juramento da Vaidade | masc. | carta | — | — |
| Persona Card | Carta Persona | fem. | temporada Uma Canção que Percorre as Estrelas | — | — |
| Psionic | Psíquico | masc. | classe | — | — |
| Quick Fix | Solução Rápida | fem. | carta do Hugo; a arte não mostra um conserto | — | — |
| Ranger | Patrulheiro | masc. | classe | a classe | — |
| Ranger | Caçador | masc. |  | só na carta "Big Game Ranger" = Caçador de Grandes Presas | — |
| Reorganize | Recomposição | fem. | carta neutra | nome da carta neutra | — |
| Rhythm: Arpeggio | Ritmo: Arpejo | masc. | carta da Tenebria; a série "Ritmo:" tem também Staccato e Fortissimo | — | — |
| Seeded | Semeado | masc. | a temporada "Seeded Evolution" é "Evolução Semeada" | categoria de Carta de Prato | — |
| Shard:Dark | Fragmento:Trevas | masc. | carta da Rossweisse; variações Amplificado e Ciclo | — | — |
| Shard:Light | Fragmento:Luz | masc. | carta da Rossweisse; variações Amplificado e Ciclo | — | — |
| Shattered Memory | Memória Estilhaçada | fem. | temporada Uma Promessa sobre a Neve | — | — |
| Shelter Strike | Golpe de Baluarte | masc. | carta de Maribell; "Shelter" nas cartas dela vira Baluarte (Shelter Defense = Defesa de Baluarte, Shelter Kick = Chute de Baluarte, Shelter Hold = Resistência de Baluarte, Shelter Lock = Trava de Baluarte, Maribell Shelter MK.II = Baluarte Maribell MK.II); nas falas é só "escudo" | — | Golpe Abrigo, Golpe de Abrigo |
| Signature Card | Carta Exclusiva | fem. |  | — | — |
| Skill Card | Carta de Habilidade | fem. |  | — | — |
| Soul Riff | Riff da Alma | masc. | carta | — | — |
| Source of Water | Fonte de Água | fem. | carta da Mika | — | — |
| Spiritbeast | Fera Espiritual | fem. | categoria de Carta de Prato | — | — |
| Status Ailment | Efeito Negativo | masc. | cartas de efeito negativo | — | Ailmento de status, Problema de Status |
| Strike of Darkness | Golpe das Trevas | masc. | carta de Rei | — | — |
| Striker | Atacante |  | classe | — | — |
| Swarm | Enxame | masc. | categoria de Carta de Prato; também em nomes de golpes | — | — |
| Time Axis Collapse | Colapso do Eixo Temporal | masc. |  | — | — |
| Upgrade Card | Carta de Aprimoramento | fem. |  | — | — |
| Vanguard | Vanguarda | fem. | classe | — | — |
| Water Barrier | Barreira de Água | fem. | carta | — | — |

**Atributos**

| Inglês | PT-BR (usar) | Gênero | Notas | Contexto | Variantes (corrigir) |
|---|---|---|---|---|---|
| Agility | Agilidade | fem. |  | — | — |
| Desire | Desejo | masc. |  | — | — |
| Fortitude | (manter) | fem. |  | — | — |
| Imagination | Imaginação | fem. |  | — | — |
| Instinct | Instinto | masc. |  | — | — |
| Intelligence | Inteligência | fem. |  | — | — |
| Justice | Justiça | fem. |  | — | — |
| Order | Ordem | fem. |  | ordem, regra ou organização (Ordem do Caos, Roda da Ordem) e o atributo | — |
| Passion | Paixão | fem. |  | — | — |
| Persevere | Perseverança | fem. |  | — | — |
| Strength | Força | fem. |  | — | — |
| Willpower | Força de Vontade | fem. |  | — | — |

**Interface**

| Inglês | PT-BR (usar) | Gênero | Notas | Contexto | Variantes (corrigir) |
|---|---|---|---|---|---|
| Administrative Index | Índice Administrativo | masc. | índice da Cidade Ark | — | — |
| Attack | Atacar |  | imperativo "Ataque" | verbo: opção de escolha numa Área Não Identificada e ordens | — |
| Battle Encounter | Encontro de Batalha | masc. | efeito de uma escolha num encontro; "Event Encounter" = "Encontro de Evento" | — | — |
| Break | Romper |  | "Break down the door" = Arrombar a porta | verbo, fora do combate: romper o silêncio, as correntes | — |
| Break | Pausa | fem. |  | descanso; "Break Room" = sala de descanso | — |
| Burn | Queimar |  |  | verbo: pôr fogo em algo | — |
| Communication Pass | Passe de Comunicação | masc. | nome atual do passe das excursões | — | — |
| Draw | Atrair |  | "draw attention" = chamar a atenção | puxar para si: atrair a fumaça | — |
| Draw | Desenhar |  | substantivo "Desenho" | fazer um desenho | — |
| Evasion | Evasão | fem. |  | manobra de naves e projetos da Cidade Ark | — |
| Faint | Fraco |  | feminino "Fraca" | adjetivo: luz, cheiro ou sinal quase imperceptível | — |
| Focus | Concentrar-se |  | imperativo "Concentre-se" | verbo: pôr a atenção em algo | — |
| Health | Saúde | fem. |  | bem-estar, plano de saúde | — |
| Order | Pedir |  | imperativo "Peça"; substantivo "Pedido" | pedir comida ou café, e os pedidos de compra | — |
| Public Order Index | Índice de Ordem Pública | masc. | índice da Cidade Ark | — | — |
| Reorganize | Reorganizar |  |  | verbo: reorganizar a tropa, os planos | — |
| Resolve | Resolver |  |  | verbo: dar solução a um problema | — |
| Tour Pass | Tíquete de excursão | masc. | gasto para sair em excursão com um agente | — | — |
| Tourism Index | Índice de Turismo | masc. | índice da Cidade Ark | — | — |
| Unigram | (manter) |  | app de mensagens | — | — |
| Weekly Progress | Progresso Semanal | masc. |  | — | — |
<!-- glossario:fim -->


---

## 3. Cenário e premissa

Resumo do arquivo do jogo (`textos/tabelas/archive.json`, entradas `archive_universe`). Em conflito, vale o texto
do jogo.

- **Caos** (Chaos): névoa negra e miasmática que surgiu de repente e consome planetas; a humanidade abandonou a
  Terra em 36 horas. O Caos se espalha a partir de um **Núcleo do Caos** e é medido pelo Nível de Contaminação
  (periferia, interior e singularidades). Os vazios que ele abriu em cada galáxia se ligaram na **Galáxia do Caos**.
- **Projeto Caos Zero**: projeto para eliminar o Caos. Dele nasceram os **Protos**, resistentes ao Caos, que
  comandam as incursões. O **Comandante** (Captain, protagonista, homem ou mulher) é um Protos a bordo da
  **SS Nightmare**, nave feita para o projeto.
- **Agentes**: especialistas que entram no Caos com o Protos; os **Combatentes** lutam na linha de frente. O
  **Núcleo Vital** traz de volta à nave-mãe quem sofre trauma grave; estresse além do limite causa **Trauma
  Profundo**; a exposição prolongada causa **Esquecimento** (perda de memória). O Centro Epione cuida da saúde
  mental dos agentes, e o **Código Trauma** compartilha com o Comandante os traumas de cada um.
- **Sistema Zero**: simulação do Caos feita pela IA **Zero** com os dados das incursões, usada por Elaine e pelo
  Comandante.
- **Facções**:
  - **Império Xera**: o mais poderoso, governado pelos Xeran; administração na Ark Trion, onde fica a
    **Arkhianon**, central de operações dos Protos;
  - **Terrascion**: aliança das Arks que fugiram da Terra (inclui o SID, de Amir e Yuki);
  - **Ironrain**: Arks que se declararam independentes do Império;
  - **Peltion**: Ark livre comandada por corporações, famosa por experimentos perigosos (Narja, Gaya);
  - **Holy Crusaders**: ordem religiosa de Diallos, com sede em Haven;
  - **Stella Familia**: raças descendentes dos Progenitores, organizadas em Familias (White Altair, Black Spica,
    Azure Merchant Guild);
  - **Sileyma**: os "Descendentes dos Deuses";
  - **Andarilhos**: quem vaga sem afiliação.
- **Arauto** (Herald) e **Apóstolo** (Apostle): seres além do véu que agem em nome dos deuses que observam a galáxia
  (Rossweisse é a Apóstola de Kyrken).


---

## 4. Personagens e vozes

Gênero e papel de cada personagem estão no glossário (seção 2, categoria Personagens). Quem mais fala na
história e nas cenas: Renoa, Arabella, Rossweisse, Dahlia, Rei, Hilde, Olga, Heidemarie, Tenebria, Tiphera,
Blazebell, Yuki, Mika, Beryl, Narja, Elaine, Luke, Owen, Fei, Nine, Sereniel, Orlea, Anika e Tressa.

Aqui fica a voz de cada um (formal, gírias, tiques verbais). Ao traduzir a primeira cena importante de um
personagem, registre o jeito de falar escolhido, para os lotes seguintes manterem a mesma voz. As linhas abaixo
vêm das biografias do jogo; complete conforme a tradução avançar.

| Personagem | Voz |
|---|---|
| Protagonista (Comandante) | falas e escolhas sem marcar gênero |
| Renoa | fria e contida; poética quando escreve |
| Milia | fala de si na 3ª pessoa ("Milia acha que...") |
| Alyssa | alonga o fim das frases ("Tá bom~"): mantenha o efeito |
| Adelheid | metáforas e imagens de contos de fadas |
| Iris | frases curtas, poucas palavras |
| Luke | seco e direto |
| Lucas | animado, atrevido |
| Yuki | brincalhona, provocadora |
| Beryl | tenta soar adulta e militar; escapa o lado infantil |
| Asteria | o inglês usa "they": formas neutras |
| Orlea | sonolenta; enigmática nas profecias, brincalhona com quem conhece |
| Parthena | direta e pragmática; exige resultados e reconhecimento |
| Wilhelmina | formal e disciplinada no trabalho; cordial com pessoas conhecidas |
| Ethea | animada e curiosa; muitas exclamações e risadinhas ("Hehe!") |
| Tonya | desconfiada, coloquial |
| Quadrille | robótica e ácida |
| Roger Scar | arrogante |
| Latiora | impaciente, ríspida |
| Maya | animada; às vezes fala de si na 3ª pessoa |
| Espíritos malignos | frases entrecortadas e resmungonas; chamam o grupo de "intruso" |


---

## 5. Marcações

| Marcação | Exemplo | Regra |
|---|---|---|
| Cor e estilo | `<color_orange>30</>`, `<#AFF04F>…</>`, `<u>…</u>`, `<i>`, `<cc>` | manter a abertura, o conteúdo marcado e o fechamento `</>`; traduza o texto de dentro |
| Quebra de linha | `<br>` | manter a quantidade; pode mudar de posição para a frase fluir. Não acrescente `<br>` porque uma tela corta palavras: o montador cuida disso (`telas.json`) |
| Efeitos | `<$shake>…</$shake>`, `<$wave>…</$wave>` | manter |
| Variáveis | `{0}`, `{1}`, `{id}`, `{cal}…{/}`, `{닉네임}` | manter exatamente, inclusive o `{닉네임}` em coreano (nome do jogador) |
| Aspas codificadas | `#sq#`, `#dq#`, `#tv#` | manter (são aspas e símbolos que o jogo troca) |
| Contadores | `#bind_count#`, `#bind_max_count#` | manter |
| Palavras-chave de carta | `$Shield$` → `$Escudo$`, `$Morale#1$` → `$Moral#1$`, `$Rhythm card$s` → `$Cartas de Ritmo$` | manter os `$` (mesma quantidade) e o `#1`; **traduzir o texto de dentro**: o jogo o mostra como está. Substantivos iguais ao título do tooltip (`tooltip@title@...`); verbos flexionados conforme a frase (`é $ativada$`, `$Compra$ 1`, `Ao $comprar$`) |
| Códigos curtos | `[c]`, `[fc]`, `[/]` | manter |
| Termos entre colchetes | `[Basic Card Upgrade]`, `[Goal]` | traduzir o texto (não é marcação) e seguir o glossário |

Termos sublinhados (`<u>Dirge Bullet</u>`) são nomes de cartas e efeitos: traduza do mesmo jeito em todo o
jogo. Quando o nome aparecer no glossário, siga o glossário.

O PT leva as mesmas marcas do EN, em volta dos termos equivalentes. Não acrescente marcas vazias nem soltas depois do ponto final para igualar a contagem (o QA acusa `marcas:enchimento`); reestruture a frase.


---

## 6. Tamanho e espaço

- **`text.db` (interface, tabelas, cenas)**: o arquivo não pode crescer. A tradução usa a folga dos textos
  legados (~917 KB). O QA mostra quanto do espaço o PT já usa; acima de 100%, é preciso encurtar textos.
  Em botões e menus (`interface/ui_*`), prefira formas curtas: o QA sinaliza PT com mais de 1,6x os bytes do EN.
- **História (`story.db`)**: há folga de sobra (os outros idiomas das falas traduzidas são esvaziados).
  Traduza com naturalidade, sem cortar conteúdo.
- Acentos ocupam 2 bytes cada; isso já entra na conta do QA.


---

## 7. Interface

- Botões e títulos curtos: infinitivo ou substantivo ("Confirm" → "Confirmar", "Settings" → "Configurações").
- Mesma tradução para a mesma palavra em toda a interface (a memória dos lotes repete o PT de textos EN
  idênticos já traduzidos).
- Números no padrão do Brasil: ponto no milhar ("52,000TB" → "52.000TB") e vírgula no decimal ("16.630%" → "16,630%").
  O QA aponta o milhar com vírgula (`milhar`).
- "TAP TO START" é imagem, não texto: não muda pela tradução.
- Mensagens de erro (`interface/erros.json`) claras e diretas.


---

## 8. Erros recorrentes

Encontrados na interface já traduzida (v0.1). As formas erradas estão na coluna "Variantes" do glossário e o QA
as aponta; depois que o usuário decidir as propostas, corrija com `python extrator/lotes.py revisar 100 --qa
glossario`.

1. **Mesmo termo com duas traduções**: "Stella Familia" (Família Stella / Facção Stella Familia), "White Altair"
   (Altair Branco), "Reload" (Reload / Recarregar), "Oblivion" (Oblivion / Esquecimento), "AP" (AP / PA),
   "Metallization" (Metalização / em inglês), "Status Ailment" ("Ailmento de status" / Problema de Status).
2. **Nome de carta deixado em inglês no meio do PT** ("Dados Salvos especializados em [Big Game Ranger]"): quando o
   nome estiver no glossário, siga o glossário; nomes de cartas devem ter a mesma tradução em todo o jogo.
3. **Palavra-chave entre `$` deixada em inglês** (visto no jogo: "efeito de Bind", "Heal 84%"): o jogo não troca `$Bind$`
   pela palavra da tabela; traduza o que está entre `$` (seção 5). O QA sinaliza como `cifrao`.
4. **Texto que não cabe no espaço da tela** (visto no jogo): rótulos de interruptor e itens do menu lateral
   cortados ("Prévia do crescimento máximo", "Suprimentos Arkhianon"), botões curtos ("Claim All" é "Pegar
   tudo", não "Resgatar Tudo") e avisos que passam por baixo de um botão
   (`ui_build_preset_guide_text_body`). Nesses lugares, use mais ou menos o tamanho do EN.
5. **"Complete" como estado traduzido como verbo**: quando indica algo já feito (atos da história, conquistas),
   é "Concluído" (`ui_complete`, `btn_complete`, `ui_achievement_complete`); "Concluir" fica só para botões que
   executam a ação.
6. **Nome de quem fala colado no PT** ("Khalipe|Você..."): o lote mostra `id|quem fala|EN`, mas o PT leva só a fala.
   O jogo mostraria o nome e a barra na tela. O "|" só fica quando o EN também tem (opções de escolha).
7. **Gênero dado ao Comandante** (regra 2 da seção 1), o erro mais comum nas histórias: "está ocupada?", "está
   atrasado!", "vai sozinha?", "Bem-vindo". Use "tem um minuto?", "você se atrasou!", "por conta própria",
   "Boas-vindas", "que bom que veio". Vale também para as falas do protagonista ("estou cansado" → "estou sem
   energia").
8. **Linguagem neutra com "x" ou "e"** ("adultx", "sozinhx", "amigues", "juntes", "elu"), vista nas visitas: nunca use, não existe no
   português oficial. **No plural misto ou genérico, use o masculino** ("Tiphera e eu tomamos café juntos"). Para o
   Comandante, reescreva sem marca de gênero ("por conta própria", "faz parte dos meus amigos"); para outra
   personagem, use o gênero dela ("adulta" para Adelheid). "Formas neutras", neste guia, são frases sem marca de gênero, nunca "-e" ou "-x". O `importar` e a
   verificação do PR recusam essas formas.


---

## 9. Onde consultar contexto

- **Quem fala**: terceira coluna das linhas de `textos/historia/` e `textos/cenas/` (também no lote).
- **Cena inteira**: abra o arquivo em `textos/historia/` (falas na ordem da cena) ou `textos/cenas/`.
- **Fala anterior**: o lote mostra «antes: …» nas falas curtas.
- Rótulos especiais de quem fala: `[capítulo]`, `[local]`, `[resumo]`, `[botão]`, `[fim]`, "Narração",
  "(escolha)" = opção do jogador, "(pensamento)" = monólogo interno. Nomes não resolvidos aparecem em coreano
  entre aspas.
- Em conflito com fontes externas, vale o texto do jogo.


---

## 10. Fluxo de trabalho: tradução por lotes

Antes de começar, leia as seções 1 (regras), 2 (glossário), 4 (vozes), 5 (marcações) e 7 (interface).

**Ambiente**

- Python 3.14 do venv da raiz (`../AGENTS.md`, seção Python), com `PYTHONIOENCODING=utf-8`; rode tudo a partir de `ChaosZeroNightmare/`.
- Não rode o jogo, não leia a memória dele e nunca mande textos para serviços externos de tradução.
- Só crie ou edite os `traducao/lotes/L####_pt.json` dos seus lotes. Não grave em `textos/` por fora do `lotes.py`
  enquanto houver lotes abertos; uma correção pontual pode ser feita editando a linha (só o PT) com a ferramenta
  de edição de arquivos.
- Não crie scripts nem listas no repositório: `lotes.py` e `qa.py` cobrem o fluxo (`../AGENTS.md`, "use as
  ferramentas").
- Grave o `_pt.json` com a ferramenta de escrita de arquivos, nunca pelo terminal (argumento, pipe, `echo`): o
  PowerShell troca acentos por `?`. O `importar` recusa lotes com texto corrompido.

**Passos** (repita do 2 ao 6 até cobrir sua parte)

1. `python extrator/lotes.py resumo`: traduzidos e pendentes por pasta (`--arquivos` detalha por arquivo).
2. `python extrator/lotes.py novo 300 [prefixo]`: próximo lote. Sem prefixo, segue a prioridade: interface (`ui_*`
   primeiro), história principal, outras histórias, cenas, tabelas. Os textos legados (`legado/`) ficam de fora.
   - A saída traz o nome do lote (`L0001`), `#glossário` (termos presentes), `## arquivo` e linhas
     `id|quem fala ou chave|EN` (com «antes: …» nas falas curtas).
   - O que a memória de tradução já resolve não aparece (fica gravado no próprio lote).
   - Um EN repetido no lote, com o mesmo quem fala, aparece uma vez só, com `(×N)` no fim: traduza uma vez, e o
     `importar` copia o PT para as outras ocorrências. Se uma delas pedir outra tradução, grave o id dela também.
   - Um EN só de pontuação ("...", "!?", "—") já sai com o PT igual ao EN e não é listado. O `importar` recusa o
     lote se um desses receber um PT com palavras: é sinal de ids trocados no `_pt.json`.
3. Traduza **todas** as linhas listadas e grave `traducao/lotes/L0001_pt.json` = `{"id": "tradução", ...}` (JSON
   válido; o `\n` literal do jogo vira `\\n`).
4. `python extrator/qa.py --lote L0001`: grava `traducao/qa.json` e imprime as contagens. Leia só as linhas
   sinalizadas e corrija o que for erro de verdade.
5. `python extrator/lotes.py importar L0001`: grava o PT em `textos/`, só onde o EN ainda confere, e apaga o lote.
6. Volte ao passo 2.
7. Ao fim da sessão, `python extrator/qa.py`: auditoria geral (todos os tipos, mais o
   espaço do `text.db`, o formato de `textos/` e os arquivos soltos).
8. `python extrator/lotes.py estado`: regrava no `ROADMAP.md` o bloco "Progresso", o progresso de cada
   etapa e o mapa por arquivo (✅ 🔄 ⬜ e %), a % nos READMEs e a seção 2 deste guia.
9. Envie por pull request (abaixo).

**Enviar: sempre por pull request**

A `main` publica direto para os jogadores. Quem contribui (pessoa ou agente) nunca commita nela, não envia
(`git push`) para ela e não faz merge: o trabalho vai num branch e entra por pull request, revisado por quem mantém
o projeto. Não é preciso fork. Passo a passo e o que entra no commit: `../CONTRIBUTING.md`, seção 6.

1. Antes do primeiro lote, crie o branch: `git switch -c traducao/<jogo>-<area>` (ex.: `traducao/czn-historia`).
2. Antes de commitar, `git branch --show-current` tem de mostrar esse branch, não `main`.
3. Commite só `textos/` (e `contexto/por_linha/`, na revisão por contexto) e o que o `estado` regravou
   (o `qa.json` e os lotes ficam fora do git).
4. Rode `python ../common/verificar_pr.py`: é a mesma verificação que o PR roda no GitHub (EN intacto, formato,
   acentos, progresso do `ROADMAP.md`). Só envie com `ok`.
5. `git push -u origin <branch>` e `gh pr create --base main --fill`. Correções pedidas na revisão vão no mesmo
   branch. O `lotes.py importar` recusa a branch `main` e avisa se o branch está atrás da `origin/main`.

**Corrigir o que já foi traduzido**

- `python extrator/lotes.py revisar 100 --qa <tipo>` (ex.: `misto`, `acento`, `cifrao`, `glossario`, `marcas`): lote com o EN e o PT atual dos textos
  sinalizados no último `qa.py`. Grave no `_pt.json` só os ids que mudam e siga os passos 4 e 5.
- `python extrator/lotes.py revisar 50 interface/ --busca REGEX` (ou `--chaves k1,k2`): o mesmo, por busca no EN ou no PT.
- Acentos corrompidos: `revisar 100 --qa acento --sugerir` já grava no `_pt.json` o que a ferramenta resolveu;
  confira e corrija à mão só o que ela listar.
- Termos do glossário: depois de mudar o `glossario.json` (seção 2.4), `revisar 100 --qa glossario`.
- `python extrator/lotes.py ver <prefixo ou chave> [--pendentes|--traduzidos] [--busca REGEX]`: só consulta
  (contexto, um termo, uma área).

**Montar e publicar** (quem coordena)

1. `python extrator/montar.py "<pasta do jogo>"`: grava `payload/`, `manifest.json` e `pacote.json` e
   atualiza `jogo` em `traducao.json`. Para se alguma marcação do PT diferir da do EN (`--ignorar-qa` pula a checagem).
2. `python ../launcher/release.py preparar czn --versao <nova>`: troca a versão no `traducao.json` e confere o que
   falta (README, pacote montado, textos commitados).

Depois, publique conforme `../AGENTS.md`, seção Release (`release.py pacote` e `publicar`, catálogo assinado).

**Modelo**: use um modelo forte para falas da história e um menor para interface, rótulos e itens.

**Relatório final**, em poucas linhas: lotes feitos; quantos itens você traduziu e quantos a memória resolveu;
problemas que não conseguiu resolver.

---

## 11. Revisão por contexto

Revisa a história já traduzida, um capítulo por vez, na ordem do jogo (`ROADMAP.md`, etapa 4). A unidade é o
capítulo de uma parte (`part1new/05` = capítulo 5 da parte 1), com tudo o que o jogador vê nele:

- os **episódios da main**, em linha (`story_main_<parte>`, chaves `_chCCEE`);
- as **subs**, que saem de um episódio da main e continuam o mesmo contexto (`story_sub_<parte>`, chave
  `sub_<parte>_chCCEE[n]` = sai do episódio EE do capítulo CC);
- os **textos de apoio** do mapa da história (`tabelas/story.json`): nome e sinopse do capítulo e o título e a
  sinopse de cada etapa (main e subs).

A `story_main_part1` (versão antiga da parte 1) fica de fora: o jogo usa a `part1new`.

**Passos**

1. Leia as seções 1, 2, 4 e 8 e os resumos dos capítulos anteriores em `contexto/resumos/`.
2. `python extrator/revisar.py capitulos` mostra as unidades, os sinais e o que já foi revisado (`[x]`).
3. `python extrator/revisar.py capitulo part1new/05` lista o capítulo inteiro (ou `--episodio 02`, um episódio e
   as subs dele):
   - `· chave|quem|EN || PT` é uma fala sem sinal;
   - `> ...  «tipo: nota»` é uma fala que a varredura marcou: decida no contexto;
   - `#gêneros` traz o gênero de quem fala (glossário ou maioria das falas).
4. Grave `contexto/resumos/<parte>/<capítulo>.md` com:
   - o enredo por episódio e por sub;
   - uma tabela de personagens (gênero, papel, voz);
   - as notas de tradução (termos, decisões, o que conferir nos capítulos seguintes).
5. Grave `contexto/revisao/<parte>/<capítulo>.json` = `{chave: PT corrigido}`, só com o que muda, com a ferramenta de
   escrita de arquivos (UTF-8). Sem correções, grave `{}`: o arquivo marca o capítulo como revisado.
6. `python extrator/lotes.py importar-revisao contexto/revisao/<parte>/<capítulo>.json`, depois
   `python extrator/qa.py` e `python extrator/lotes.py estado`.

**O que corrigir.** Erros que só o contexto mostra. Não reescreva por gosto.

- **comandante:** marca de gênero na fala ou no pensamento do protagonista ("Estou pronto", "fiquei preocupado").
  Reescreva sem gênero (regra 2 da seção 1). Se a palavra se refere a outra pessoa ("Orlea murmurava sozinha"), está
  certo.
- **ouvinte:** adjetivo ou particípio com gênero dirigido ao Comandante ("Você está pronto?", "Bem-vindo"). Use as
  formas neutras da seção 8, item 7. Se a fala é para outro personagem, concorde com ele.
- **falante:** quem fala usa o gênero errado para si ("Renoa: Está pronto?" pode ser pergunta ao Comandante, aí é
  ouvinte). Confira de quem é a palavra.
- **tu:** use "você", salvo fala ritual ou arcaica de propósito (orações, profecias).
- **desalinhada:** PT muito mais curto ou longo que o EN; pode ser a fala vizinha (trocada) ou uma frase cortada.
- Além dos sinais: sujeito trocado, frase sem sentido no contexto, a mesma coisa com nomes diferentes no capítulo,
  voz do personagem fora do tom da seção 4, título de episódio diferente do título da etapa no mapa.
- **Textos de apoio:** já traduzidos (`tabelas/story.json`). Na revisão, confira se o título da etapa
  é igual ao título do episódio ("Episódio 2<br><br>Purificação" e a etapa "Purificação") e se a sinopse bate com o
  que acontece.

**Relatório final:** capítulos cobertos, quantas correções gravou por tipo e padrões que se repetem (para corrigir de
uma vez com `lotes.py revisar --busca`).


---

## 12. Decisões do usuário (06/12/2026)

1. **Glossário aprovado** (135 termos, todos `aprovado`). Escolhas discutidas: Captain → **Comandante**;
   Save Data → **Dados Salvos**; Sortie → **Incursão**; Counseling → **Aconselhamento**; Epiphany →
   **Epifania**; palavras-chave de carta → **Exaurir** (Pilha de Exaustão), **Reter**, **Única**, **Pressa**,
   **Amarra**. Mudanças futuras: edite `glossario.json` e registre aqui.
2. **Tom misto**: neutro na narração e na interface ("estou", "para"); nas falas, coloquial moderado conforme a
   personagem ("tô", "pra", "né" para quem fala solto; formal para militares e nobres). Registre a voz de cada
   personagem na seção 4.
3. **Revisão da parte 1 (15/12/2026)**. Decisões tomadas na revisão por contexto de part1new:
   - **Haven**: "Sir" e "Lady" de cavaleiros e nobres viram **Sir Judas**, **Sir Christian**, **Dama Luche** e
     **Dama Daphne**, sem artigo ("de Sir Judas", "a Sir Christian"). Nunca "Sr." ou "senhor Judas". Azelante
     criança é "senhorita Azelante". O pronome formal "o senhor" continua normal.
   - **Monarca Sagrada** (Holy Monarch, Azelante) no feminino. **Vossa Santidade** e **Vossa Excelência** ao falar
     com a pessoa; **Sua Santidade** e **Sua Excelência** ao falar dela.
   - **relíquia do Caos** (Chaos relic) e **Sete Reis** (Seven Kings), mesmo com integrantes mulheres.
   - **a Arkhianon**: sempre no feminino e com artigo ("da Arkhianon", "na Arkhianon"). Só o passe "Suprimentos
     Arkhianon" fica sem artigo.
   - **Ponto de Retorno** (Waypoint) em todo o jogo: mapa, história, Código Trauma e Torre. "Waypoint Recall" é
     "Retorno".
   - Os capítulos da parte 1 levam os nomes do mapa novo (`nw_story_map_chapter`: "O Pote Azul", "Haven, a
     Cidade Sagrada"...). A tabela antiga (`story_map_chapter`) fica traduzida pelo próprio inglês.
4. **Tabelas (17/12/2026)**. Decisões depois da v0.9:
   - **Nomes de cartas são traduzidos** (`<u>Anchor Shot</u>` → `<u>Tiro Ancorado</u>`), com o mesmo nome em todo o
     jogo: em `tabelas/card.json` e onde a carta for citada (descrições, tooltips, histórias, interface). Ao
     traduzir `card.json`, confira os nomes já usados nas tabelas da v0.9 e atualize os textos antigos que ainda
     trazem o nome em inglês. Nomes de personagens continuam no original.
   - **Rate Up** → **Chance Aumentada** ("Resgate com Chance Aumentada", "Combatente com Chance Aumentada – Haru").
     "Pickup" continua **Destaque** ("Resgate em Destaque").
   - **Sinal de Socorro Amplificado** (Amplified Distress Signal), **Retaguarda** (Rearguard, par da Vanguarda no
     Desastre) e **Salvaguarda** (Safeguard, efeito do chefe) aprovados.
5. **Glossário de nomes (18/12/2026)**. Aprovados 91 nomes de monstros, chefes, áreas, conceitos e cartas, para que
   `card.json`, `monster.json`, `relic.json` e `encounter.json` sigam os nomes já usados nas tabelas:
   - **Farmacêutica Kaguya** (Kaguya Pharmaceutical), no feminino ("da Farmacêutica Kaguya"). O nome de quem fala
     ("Kaguya Pharmaceutical Researcher") vem do extrator e não muda.
   - **Chimeranite** fica em inglês, no masculino ("o Chimeranite"); nunca "Quimeranita".
   - Padrões de monstros: "Evil Spirit X" → **Espírito Maligno X**; "Elemental X" → **X Elemental**; "Fairy X" →
     **Fada X**.
   - **Lepidola** é feminina ("a Invasora roxa", "tola Lepidola"); **Chevalier** serve aos dois gêneros.
   - **Sir Kowalski** como os cavaleiros de Haven: "Sir", nunca "Sr." ou "senhor".
   - **Baluarte**: "Shelter" nas cartas de Maribell (Golpe de Baluarte, Defesa de Baluarte, Resistência de Baluarte,
     Trava de Baluarte, Chute de Baluarte, Baluarte Maribell MK.II). Nas falas ela só diz "meu escudo"; não use
     "Abrigo" nem "Escudo" (Shield é o efeito).
   - **Investida Gélida** (Frost Charge) e **Espadão** (Greatsword, tipo de carta). A arma de Khalipe é "o Montante
     Aquila".
6. **Glossário inteiro aprovado (24/12/2026)**. Os 277 termos que ainda eram proposta foram aprovados. Decisões tomadas junto:
   - **Uma entrada por sentido**: a palavra que muda de tradução conforme o caso tem mais de uma linha no glossário,
     com a coluna "Contexto" preenchida (Order = Ordem ou Pedir; Break = Quebra, Pausa, Romper ou Colapso).
   - **Guardiã da Floresta** (Forest Guardian e Forest Keeper) no feminino: o inglês usa "her" na ficha do monstro.
     Só o jovem que protege o Broto (cena 405, "it" no inglês) é "o Guardião da Floresta".
   - **a representante da floresta** (forest's proxy), nunca "o emissário".
   - **Lumen Ébano** (Ebony Lumen), plural "Lumens Ébano"; Black Lumen continua "Lumen Negro".
   - **a Profeta Iona** no feminino, também quando a cena diz só "a Profeta".
   - **Operação: Corta-Fogo** (Firebreak), **Crepúsculo Dimensional** (Dimensional Twilight) e **o SID**, no masculino.
   - **Esquadrão Raposa** (Fireteam Fox) em todo o jogo, inclusive nas histórias.
7. **Palavras-chave entre `$` (24/12/2026)**. O usuário viu no jogo que `$Bind$` aparece em inglês no corpo da carta, embora a
   etiqueta estivesse traduzida. O conteúdo de `$...$` passou a ser traduzido em todo o jogo (seção 5), "Bind" é sempre
   **Amarra**, também na etiqueta (antes "Amarrar"), e AP é **PA**.
8. **Damage Amount (24/12/2026)**. "Quantidade de Dano" soava estranho nas cartas e saiu do jogo. No bônus "+N%", use
   **Aumento de Dano** ("+40% de Aumento de Dano para as cartas aliadas"), que não se confunde com o dano da própria
   carta. Nas outras frases, só **Dano**: "Aumenta em 20% o Dano das Cartas de Ataque" (nunca "aumenta o Aumento de
   Dano"), "-15% de Dano sofrido", "+10% de Dano base". Em listas: "aumenta em 10% o Dano, o Escudo obtido e a Cura".
