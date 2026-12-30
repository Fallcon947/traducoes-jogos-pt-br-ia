# Guia de tradução PT-BR — Punishing: Gray Raven

Referência para traduzir e revisar as falas da história e os textos de interface.
Montado a partir de:

- resumos de capítulos da wiki de fãs grayravens.com (Story_Summary, caps. 00–30; o cap. 29 não tem resumo em texto);
- perfis de personagem da grayravens.com (Lucia: Lotus, Lee: Palefire, Liv: Eclipse);
- análise das falas já traduzidas (escolhas de termos e erros recorrentes).

O TV Tropes (403) e a wiki da Fandom (402) bloquearam acesso automatizado e não foram usados.
A wiki é feita por fãs: em caso de conflito, vale o texto do jogo.

Segue a estrutura padrão dos guias do projeto (`../AGENTS.md`, "Estrutura de cada jogo"): as mesmas seções, na mesma ordem, em todos os jogos.

---

## 1. Regras gerais

1. **Preservar marcações exatamente** (seção 5). O QA sinaliza (`tags`) o texto que perder, sobrar ou alterar uma marcação.
2. **O Commandant tem gênero neutro.** O jogo usa `【kuroname】` e as wikis tratam o Commandant como "they". Não usar adjetivo ou particípio com gênero referido ao Commandant nem a forma "(o/a)"; reescrever a frase:
   - "you're more foolish than any human" → ✗ "você é mais tolo…" → ✓ "você tem menos juízo do que qualquer humano"
   - "Are you tired?" → ✗ "Está cansado?" → ✓ "O cansaço bateu?"
   - "Welcome back, Commandant" → ✗ "Bem-vindo de volta" → ✓ "Que bom que voltou, Comandante"
   - "obrigado/obrigada" dito *ao* Commandant concorda com quem fala, não com o Commandant (ver regra 3).
3. **Concordância com quem fala**: "obrigado/obrigada" concorda com o falante (Lucia, Liv, Vera, Nanami… → "obrigada"; Lee, Kamui, Chrome, Watanabe… → "obrigado"). Conferir o nome em `Params[1]` (quem fala) antes de escolher.
4. **Nomes próprios ficam em inglês**: personagens, esquadrões (Gray Raven, Strike Hawk, Cerberus, Egret, Scarab…), frames (Lotus, Plume, Eclipse…), Babylonia, Kurono, Gestalt, Huaxu, Kowloong, Akdilek, Sagemachina, Tabula Akasha. Nomes de quem fala (`Params[1]`) não se traduzem, exceto descrições genéricas ("Child C" → "Criança C", "WGAA Member" → "Membro da WGAA").
5. **Tratamento**: falas entre personagens em PT-BR natural, com "você". Militares e formais (Lucia em missão, Hassen, Nikola) podem usar construções mais formais, sem "tu" nem "vós". Títulos: Commandant → **Comandante**; Captain → **Capitã/Capitão**; Miss X → **Srta. X** ou só o nome se soar natural; Mr. X → **Sr. X**; Lady X → **Lady X** (nobres de Akdilek) ou **Senhora X** (subordinados, ex.: "Lady Vanessa").
6. **Narração** (texto sem falante, entre `"` ou em itálico) em terceira pessoa, tempo verbal igual ao original (o jogo narra muito no presente).
7. Manter o tom: reticências e travessões do original (`—`) podem virar `...` ou `—`, mas não sumir; interjeições se adaptam ("Ugh" → "Argh", "Huh?" → "Hã?").


---

## 2. Glossário

O glossário segue o padrão comum aos jogos do projeto: as subseções 2.1 a 2.5 abaixo são geradas de
`glossario.json` por `python extrator/lotes.py glossario` (o `estado` também roda) e não se editam à mão.
No PGR, os nomes de personagens e de frames ficam em inglês; as regras próprias do jogo vêm depois da tabela.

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

230 termos (230 aprovados; os marcados com * são propostas, à espera do usuário). "(manter)" = fica em inglês.

**Tratamento e títulos**

| Inglês | PT-BR (usar) | Gênero | Notas | Contexto | Variantes (corrigir) |
|---|---|---|---|---|---|
| Chosen One | o Escolhido |  | título do Comandante em Begin Anew; decisão: manter | — | — |
| Commandant | Comandante |  |  | — | comandante (minúsculo como título) |
| Conductor | Regente | masc. | sem gênero nas falas diretas; "o Regente" em 3ª pessoa | Selena falando do jogador | — |
| Madam | Madame | fem. | forma de tratamento | com nome ou como apelido da personagem ("Madame Monzano", "a Madame"); só como tratamento = senhora | — |
| Sage | Sábia | fem. | capítulo 32: como os Despertos chamam a Nanami; "Sagemachina" fica | quando é a Nanami, para os Despertos; "Sábio" para outros (o Sábio Sem Nome) | — |
| The Merciful One | o Misericordioso |  | Ishmael; título no masculino; o pronome continua "ela" | — | a Misericordiosa |

**Personagens**

| Inglês | PT-BR (usar) | Gênero | Notas | Contexto | Variantes (corrigir) |
|---|---|---|---|---|---|
| Agent Zero | a Agente Zero | fem. | capítulo 31: Cradle, depois Chaos | quando é a personagem | — |
| Alpha | (manter) | fem. | irmã de Lucia | — | — |
| Arcana | (manter) | fem. | capítulo 32 | — | — |
| Asimov | (manter) | masc. | CTO de Babylonia | — | — |
| Backhaus | (manter) | masc. | companheiro do Esquadrão Oásis | — | — |
| Ballard | (manter) | masc. | instrutor de Watanabe, Generalíssimo do Oásis | — | — |
| Bianca | (manter) | fem. | Força Purificadora | — | — |
| Camu | (manter) | masc. | consciência agressiva dentro de Kamui | — | — |
| Cecily | (manter) | fem. | capítulo 25 | — | — |
| Changyu | (manter) | masc. | Akdilek | — | — |
| Chaofeng | (manter) | masc. | líder militar de Kowloong; "a Chaofeng" é a tripulação | — | — |
| Chrome | (manter) | masc. | capitão da Strike Hawk | — | — |
| Cinderelik | (manter) | fem. | capítulo 26 | — | — |
| Conductor | Condutor | masc. | The Night Train on Reunion e Godfall Revelation ("Condutor do Trem") | mecanoide que conduz o trem | — |
| Cradle | (manter) | fem. | garota de manto verde | quando é a personagem; "Berço" em títulos e lugares (Desfile do Berço) | — |
| Cyril | (manter) | masc. | desertor do Oásis | — | — |
| Dandelion | (manter) | fem. | capítulo 34: escritora | — | — |
| Dominik | (manter) | masc. | fundador do Projeto Gestalt; "they" = "eles" | — | — |
| Duheng | (manter) | fem. | conselheira de Kowloong no Parlamento | — | — |
| Echo | (manter) | fem. | Constructo da Utopia | quando é a personagem; "Eco" nos outros usos (Ressonância de Eco, Eco Feral) | — |
| Enora Lueya | (manter) | fem. | capítulo 34: Constructo ruiva vinda de outro "galho" do tempo | — | — |
| Etha | (manter) | fem. | capítulo 33: colega de Ishmael | — | — |
| Froggie | (manter) |  | sapo dos desenhos e pelúcias | — | Sapinho |
| Gabriel | (manter) | masc. | Ascendente arrogante | — | — |
| Gestalt | (manter) |  | IA central de Babylonia; o jogo a trata por "it"; "a Gestalt" | — | — |
| Haicma | (manter) | fem. | capítulo 32 | — | — |
| Hanying | (manter) | fem. | mecanoide que Pulao chama de "irmã" | — | — |
| Hassen | (manter) | masc. | presidente de Babylonia | — | — |
| Huaxu | (manter) | fem. | IA de Kowloong; "a Huaxu" | — | — |
| Ishmael | (manter) | fem. | "o Misericordioso" (título no masculino; pronome "ela") | — | — |
| Jamilah | (manter) | fem. | Akdilek; negociante | — | — |
| Jerry | (manter) | masc. | Abandonado | — | — |
| Jonathan | (manter) | masc. | capítulo 34: advogado do Governo Unido | — | — |
| Kamui | (manter) | masc. | Strike Hawk; animado (Camu é a consciência agressiva dentro dele) | — | — |
| Karenina | (manter) | fem. | Força de Engenharia | — | — |
| Korolev | (manter) | masc. | engenheiro da estação espacial | — | — |
| Kurono-San | (manter) | masc. | chefe do Grupo Kurono | — | — |
| Lamia | (manter) | fem. | Ascendente manipuladora | — | — |
| Landau | (manter) | masc. | criador da Gestalt | — | — |
| Lee | (manter) | masc. | atirador e técnico da Gray Raven; sarcástico; irmão de Murray | — | — |
| Leibowitz | (manter) | masc. | colega de Landau; "a Pioneer Leibowitz" é a nave | — | — |
| Lena | (manter) | fem. | capítulo 25 | — | — |
| Lesti | (manter) | fem. | Constructo do Tribunal de Controle | — | — |
| Lithos | (manter) | masc. | Ascendente a serviço de Vonnegut | — | — |
| Liv | (manter) | fem. | suporte e médica da Gray Raven; tímida e gentil | — | — |
| Lucia | (manter) | fem. | líder de campo da Gray Raven; calma, leal; irmã de Luna | — | — |
| Luna | (manter) | fem. | irmã de Lucia; Ascendente e Agente | — | — |
| Lustrous | (manter) | fem. | vice-diretora da Seção 1 | — | — |
| Luwei | (manter) | masc. | colega de Landau | — | — |
| Murray | (manter) | masc. | irmão de Lee | — | — |
| Nanami | (manter) | fem. | Constructo alegre; na verdade a primeira máquina desperta; às vezes fala de si na 3ª pessoa | — | — |
| Nigel | (manter) | masc. | subordinado de Ballard, "Escorpião" | — | — |
| Nikola | (manter) | masc. | comandante militar de Babylonia | — | — |
| Nithart | (manter) | fem. | assistente de Dominik | — | Nihart |
| No. 21 | (manter) | fem. |  | — | Nº 21 |
| Noctis | (manter) | masc. | Cerberus; brigão e orgulhoso | — | — |
| Paper Crane | Tsuru de Papel |  | capítulo 26 | — | — |
| Pulao | (manter) | fem. | líder da tripulação que leva o nome dela; apelido "Yoyo" | — | — |
| Qu | (manter) | fem. | Monarca de Kowloong ("Lady Qu") | — | — |
| Raheleh | (manter) | fem. | capítulo 33: professora de Ishmael | — | — |
| Roland | (manter) | masc. | Ascendente teatral | — | — |
| Schulz | (manter) | masc. | mecanoide nascido da "Consciência de Teste 04" | — | — |
| Selena | (manter) | fem. | Constructo da WGAA; no capítulo 34, sob o nome Iris | — | — |
| Shorthalt | (manter) | masc. | capítulo 26 | — | — |
| Sophia | (manter) | fem. | Akdilek | — | — |
| Suma | (manter) | fem. | Abandonada | — | — |
| Tall Guy | Grandalhão | masc. | Constructo do capítulo 27; também o robô da estação no 28 | — | — |
| Teddy | (manter) | fem. | vice-capitã da Força de Engenharia | — | — |
| Trailblazer | (manter) | masc. | capítulo 32: mecanoide da Igreja de Machina | quando é o mecanoide da Igreja de Machina; "Pioneiro" ou "Desbravador" nos outros usos | — |
| Trillard | (manter) | masc. | primeiro presidente do Governo Mundial | — | — |
| Vera | (manter) | fem. | capitã do Cerberus; sarcástica | — | — |
| Villier | (manter) | masc. | cientista de Kowloong, irmão de Qu (= Dai) | — | — |
| Vonnegut | (manter) | masc. | Agente | — | — |
| Wanshi | (manter) | masc. | Strike Hawk; preguiçoso e sonolento | — | — |
| Watanabe | (manter) | masc. | líder dos Abandonados | — | — |
| Zavier | (manter) | masc. | mecanoide aliado de Nanami | — | — |
| Zhishi | (manter) | fem. | soldada da Tripulação da Pulao, neta de Ma | — | — |
| Zong | (manter) | masc. | soldado do Oásis, Constructo | — | — |

**Facções, organizações e espécies**

| Inglês | PT-BR (usar) | Gênero | Notas | Contexto | Variantes (corrigir) |
|---|---|---|---|---|---|
| Agent | Agente |  | da Ascension Network | — | — |
| Arctic Route Union | União da Rota Ártica | fem. |  | — | União da Rota do Ártico |
| Ascendant | Ascendente |  | com maiúscula; plural Ascendentes | — | ascendentes |
| Ascension Network | Rede de Ascensão | fem. |  | — | dos Rede de Ascensão |
| Aurora Squad | Esquadrão Aurora | masc. | capítulo 25 | — | — |
| Cerberus | (manter) | masc. | esquadrão | — | — |
| Church of Machina | Igreja de Machina |  |  | — | — |
| Command Bureau | Gabinete de Comando | masc. |  | — | Bureau de Comando, Departamento de Comando |
| Control Court | Tribunal de Controle |  |  | — | — |
| Cosmos Technicians Union | União de Técnicos Cosmos | fem. |  | — | União de Técnicos da Cosmos, União dos Técnicos Cosmos |
| Dark Aries | (manter) | fem. | esquadrão | — | Áries Sombrio |
| Engineering Force | Força de Engenharia |  |  | — | — |
| Forsaken | Abandonados |  |  | — | Renegados |
| Four-Winged White Raven | Corvo Branco de Quatro Asas | masc. | civilização de Ishmael | — | Corvo Branco de Quatro Abas, Corvo Branco de Quatro Anais |
| Gray Raven | (manter) | fem. | esquadrão: "a Gray Raven", "o esquadrão Gray Raven" | — | — |
| Hetero-Hive Mother | Mãe da Heterocolmeia | fem. |  | — | Hetero-Colmeia |
| Kowloong Crew | Tripulação de Kowloong | fem. |  | — | — |
| Mechanoid | Mecanoide | masc. | sem acento (Acordo Ortográfico) | — | Mecanóide, Mecanóides |
| Norman Mining Corp | Mineradora Norman | fem. | a empresa, "a Mineradora Norman"; a família é "os Norman", nunca "normandos" | — | Corporação Norman Mining, Corporação de Mineração Norman, Norman Mining Corp |
| Nozzle | (manter) | masc. | inimigo; nome próprio | — | Bocal |
| Parliament | Parlamento |  |  | — | — |
| Pulao Crew | Tripulação da Pulao | fem. | nas lembranças, "Tripulação Pulao" | — | — |
| Purifying Force | Força Purificadora |  |  | — | Força de Purificação |
| Scavenger | Catador |  | plural Catadores | pessoa que vive de catar nas ruínas; "scavenger hunt" = caça ao tesouro | carniceiros, caxugas |
| Science Council | Conselho Científico |  |  | — | Conselho de Ciência(s) |
| Security Intelligence Bureau | Departamento de Inteligência e Segurança | masc. | capítulo 27 | — | — |
| squad | esquadrão |  |  | — | equipe (aceitável em fala informal) |
| Strike Hawk | (manter) | fem. | esquadrão | — | — |
| Support Force | Força de Apoio |  |  | — | — |
| Task Force | Força-Tarefa |  |  | — | — |
| Transcendant | Transcendente |  |  | — | transcendente |
| WGAA | (manter) |  |  | — | — |
| World Government | Governo Mundial |  |  | — | — |

**Lugares e naves**

| Inglês | PT-BR (usar) | Gênero | Notas | Contexto | Variantes (corrigir) |
|---|---|---|---|---|---|
| Atlantis | (manter) | fem. | reator; em inglês na história (capítulos 15 e 28) | quando é o reator; "Atlântida" em títulos (Elegia da Atlântida) | — |
| Aurora Bastion | Bastião Aurora | masc. | capítulo 25 | — | — |
| Babylonia | (manter) | fem. | estação orbital: "a Babylonia" | — | — |
| Bridge Across Dreams | Ponte Através dos Sonhos | fem. | capítulo 31: túnel que sai da Torre Hetero | — | Ponte entre os Sonhos |
| Clean Zone | Zona Limpa |  |  | — | zona limpa |
| Conservation Area | Área de Conservação |  |  | — | — |
| Constellia | (manter) | fem. | fica em inglês | — | Constelia, Constella |
| Cradle of Deep Blue | Berço do Azul Profundo | masc. |  | — | — |
| Dead Zone | Zona Morta |  |  | — | zona limpa |
| Fast City | (manter) | fem. | capítulo 34; sem artigo | — | Cidade Rápida |
| Golden Time Court | Corte do Tempo Dourado | fem. | capítulo 31, em Constellia | — | — |
| Great Tombstone | Grande Lápide | fem. | capítulos 32 e 33: monumento e assentamento | — | Grande Túmulo |
| Hetero Zone | Zona Hetero | fem. | floresta globular do capítulo 24 | — | Heterozona |
| Hetero-Tower | Torre Hetero |  |  | — | — |
| Hetero-Zone | Zona Hetero |  |  | — | — |
| Inver-Hetero Tower | Torre Inver-Hetero |  |  | — | — |
| Longinus Arsenal | Arsenal Longinus | masc. | capítulo 27 | — | — |
| New Oakley | (manter) | fem. | cidade do capítulo 27; fica em inglês | — | Nova Oakley, Novo Oakley |
| The Nighter | o Nighter | masc. | navio de Kowloong | — | O Noturno |
| Utopia | (manter) | fem. | filial da Kurono, sem artigo; "Protocolos de Utopia" | — | — |

**Conceitos do mundo**

| Inglês | PT-BR (usar) | Gênero | Notas | Contexto | Variantes (corrigir) |
|---|---|---|---|---|---|
| Aeon Reforged | Era Reforjada | fem. | título do capítulo 27 | — | — |
| Agent Zero | o Agente Zero | masc. | capítulo 30 | quando é só a memética contaminante | — |
| Chaos Contamination | Contaminação de Chaos | fem. |  | — | Contaminação do Caos |
| Co-Bot | (manter) |  |  | — | — |
| Construct | Constructo | masc. |  | só o substantivo; o verbo "to construct" = construir | Construct, Constructs |
| contaminating memetic | memética contaminante | fem. | capítulos 30 e 31 | — | — |
| Corrupted | Corrompidos |  |  | — | — |
| Curse Queller | Domador de Maldições | masc. |  | — | Maldito Queller |
| Deep M.I.N.D. | M.I.N.D. Profunda |  |  | — | — |
| Dragonbane | (manter) | fem. | arma de Pulao; "a Dragonbane" | — | — |
| Dream till the Timeless End | Sonhar até o Fim dos Tempos | masc. | título do capítulo 34 | — | — |
| EMP | PEM |  |  | — | — |
| Eternal Winter | Inverno Eterno | masc. | capítulo 32 | — | — |
| frame | (manter) | masc. | corpo do Construct | só o corpo do Constructo; quadro de animação ("dodge frames") = quadro; de foto = moldura; "time frame" = período; corpo humano ("thin frame") = corpo | quadro, moldura, chassi |
| Golden Age | Era de Ouro | fem. |  | — | do Era de Ouro, dos Era de Ouro |
| Gravity core | núcleo gravitacional |  |  | — | — |
| Great Evacuation | Grande Evacuação | fem. |  | — | — |
| heat death | morte térmica | fem. | capítulo 33 | — | Calor Morte |
| Hetero-Core | Heteronúcleo | masc. |  | — | Hetero-Núcleo |
| Hetero-Creature | Heterocriatura |  |  | — | criatura Hetero, Criaturas Hetero |
| Hetero-Humanoid | Hetero-Humanoide |  |  | — | — |
| Hetero-Sapiens | (manter) |  |  | — | — |
| Heteromer Crystal | Cristal de Heterômero | masc. |  | — | Cristal Heterômero |
| Heteromer Shard | Fragmento de Heterômero | masc. |  | — | Shard Héteromer, Héteromer Shard |
| High Wall | Muro Alto | masc. | nome de um final (capítulo 33) e apelido de um personagem | — | — |
| Inver-Device | Dispositivo Inver |  |  | — | dispositivos de Inver, Dispositivo Inver (minúsculas) |
| Iso-Device | Dispositivo Iso |  | grafia antiga | — | — |
| Keystaff | Bastão-Chave | masc. | arma da Ishmael | — | Cajado-Chave |
| Light Wall | Muralha de Luz | fem. | defesa de Kowloong | — | Parede de Luz, Muralha da Luz |
| Line Spacing | Espaçamento entre linhas | masc. | capítulo 34: contagem dos ciclos | — | Espaçamento de linha |
| link chamber | câmara de conexão |  |  | — | — |
| M.I.N.D. | (manter) | fem. |  | — | o M.I.N.D. |
| M.I.N.D. deviation | desvio de M.I.N.D. |  |  | — | M.I.N.D. de desvios |
| M.I.N.D. link | conexão de M.I.N.D. |  | também "M.I.N.D. connection" | — | — |
| Mind Beacon | Farol Mental |  |  | — | Beacon Mente, MÍNIMAS BEM-VINDO |
| Omega Core | Núcleo Ômega | masc. |  | — | Núcleo Ómega |
| Omega File | Arquivo Ômega |  |  | — | — |
| Omega Weapon | Arma Ômega |  |  | — | — |
| Omniframe | (manter) |  |  | — | — |
| Phantom Tracer | (manter) |  |  | — | — |
| Pinion | Asa | fem. | nome poético, no Revestimento "Asa Estígia" (Stygian Pinion) | asa ou pena de ave; a peça mecânica (engrenagem) = pinhão | Pinhão Estígio |
| Polaris Bond | Laço de Polaris | masc. | título do capítulo 28 | — | Ligação Polaris |
| Polyphage | Polífago |  |  | — | — |
| Post-Pandemic Age | Era Pós-Pandemia | fem. |  | — | Idade Pós-Pandemia, Idade Pós-Pandêmica |
| Project Ark | Projeto Arca | masc. | capítulo 28 | — | — |
| Project Eden | Projeto Éden | masc. |  | — | — |
| Project Herald | Projeto Arauto | masc. | capítulo 29 | — | Projeto Herald |
| Project Orient | Projeto Oriente | masc. |  | — | Projeto Orient |
| Project String | Projeto Corda | masc. | capítulo 31 | — | Projeto String |
| Project Winter | Projeto Inverno | masc. | capítulo 29 | — | — |
| Punishing Virus | Vírus Punishing |  | singular | — | os Vírus Punishing, aos Vírus Punishing |
| Red Tide | Maré Vermelha |  |  | — | Maré Corrupta ou Vermelha |
| River of Time | Rio do Tempo | masc. |  | — | — |
| Sagemachina | (manter) |  |  | — | Sátima |
| Shaper's Ripples | Ondulações do Artífice | fem. | título do capítulo 31 | — | Ondulações do Moldador |
| snow orchid | orquídea-da-neve | fem. | flor de Luna e Lucia | — | orquídea de neve, orquídea da neve |
| Spear of F.O.S. | Lança da F.O.S. |  |  | — | — |
| Stars Ensnared | Estrelas Aprisionadas | fem. | título do capítulo 30 | — | Estrelas Enredadas |
| Substance-0 | Substância-0 | fem. | capítulo 33: o Vírus Punishing na civilização de Ishmael | — | — |
| Tabula Akasha | (manter) | fem. |  | — | Tábua Akasha |
| The New Earth Codex | Códice da Nova Terra | masc. | capítulo 34 | — | Códex da Nova Terra |
| Time Prison | Prisão do Tempo | fem. | capítulo 34 | — | Prisão Temporal, Prisão Temporária |
| Uniframe | (manter) |  |  | — | — |
| Wither to Shine | Murchar para Brilhar | masc. | título do capítulo 33 | — | Definhar para Brilhar |
| zero-point reactor | reator de ponto zero |  |  | — | — |

**Modos, menus e sistemas**

| Inglês | PT-BR (usar) | Gênero | Notas | Contexto | Variantes (corrigir) |
|---|---|---|---|---|---|
| Corrupted Tide | Maré Corrompida | fem. |  | — | Maré corrompida |
| Phantom Pain Cage | Jaula da Dor Fantasma | fem. |  | — | — |

**Combate e efeitos**

| Inglês | PT-BR (usar) | Gênero | Notas | Contexto | Variantes (corrigir) |
|---|---|---|---|---|---|
| 3-Ping | (manter) | masc. | jogada com 3 orbes iguais (também 1-Ping e 2-Ping) | nome da jogada; o verbo "to ping" sobre o orbe = ativar (seção 12) | pingar, pingado, pingados |
| Berserk | Fúria | fem. | "Modo Fúria", "Forma Fúria" | estado de combate; não vale para "Berserker" (nome); em nome de arma ou inimigo = Furioso(a) ("Fusão Furiosa") | Modo Berserk, Forma Berserk |
| Core Passive | Núcleo Passivo | masc. |  | — | Passiva Central |
| Dodge Gauge | Barra de Esquiva | fem. |  | — | Medidor de Esquiva |
| Finishing Move | Golpe Final | masc. |  | — | Movimento de Finalização |
| Hypermatrix | Hipermatriz | fem. |  | — | Hipermatrix |
| Matrix | Matriz | fem. | plural: Matrizes | — | Matrix |
| Ping Skill | Habilidade de Ping | fem. |  | — | — |
| Signal Orb | Orbe de Sinal |  |  | — | — |
| Signature Energy | Energia de Assinatura | fem. |  | — | — |
| Signature Move | Golpe de Assinatura | masc. | ataque supremo, gasta Energia de Assinatura | "Signature" sozinho ou em rótulo ("Signature - X") = Assinatura | Movimento de Assinatura, Movimentos de Assinatura |
| Super Armor | Super Armadura | fem. |  | — | Superarmadura |
| Teleport | Teletransporte | masc. |  | substantivo; o verbo = teleportar-se | Teleporte |
| Ultima Slash | Corte Ultima | masc. |  | — | Corte Supremo |

**Cartas e classes**

| Inglês | PT-BR (usar) | Gênero | Notas | Contexto | Variantes (corrigir) |
|---|---|---|---|---|---|
| Amplifier | Amplificador | masc. | classe de personagem | — | — |
| Annihilator | Aniquilador | masc. | classe de personagem | — | — |
| Attacker | Atacante | masc. | classe de personagem | — | — |
| Breaker | Rompedor | masc. | classe de personagem | só a classe; em nome próprio, traduza pelo sentido ("Heaven Breaker" = Quebra-Céus) | Disjuntor, Omniframes Quebradores |
| Observer | Observador | masc. | classe de personagem | — | — |
| Overlinker | Interligador | masc. | classe de personagem | — | Overlinker, Overlinkers |
| Support | Suporte | masc. | classe de personagem | só a classe; ajuda ou reforço em geral = apoio ("Força de Apoio", "Reforços de Apoio") | — |
| Tank | Tanque | masc. | classe de personagem | só a classe; "Fish Tank" = aquário | — |
| Vanguard | Vanguarda | fem. | classe de personagem | só a classe; a tropa que vai à frente = vanguarda, em minúscula | — |

**Atributos**

| Inglês | PT-BR (usar) | Gênero | Notas | Contexto | Variantes (corrigir) |
|---|---|---|---|---|---|
| CRIT Rate | Taxa CRIT | fem. |  | — | Taxa de CRIT |

**Interface**

| Inglês | PT-BR (usar) | Gênero | Notas | Contexto | Variantes (corrigir) |
|---|---|---|---|---|---|
| Affection | Afinidade | fem. | o sistema de Afinidade | só o sistema; o sentimento, em diálogo = afeto, carinho | — |
| Stamina | Vigor | masc. | também no Dormitório | atributo ou energia do personagem; "Resistência" fica para Resistance | — |
<!-- glossario:fim -->

### 2.6. Regras próprias do PGR

Gênero dos esquadrões: "o esquadrão Gray Raven", "a Gray Raven" (forma já usada na tradução; manter), "a Strike Hawk", "o Cerberus" ("membro do Cerberus", "voltar ao Cerberus"; nunca "a Cerberus").

Babylonia vai sem artigo depois de preposição ("em Babylonia", "de Babylonia", "um Constructo de Babylonia") e concorda no feminino ("toda a Babylonia"); nunca "no/do Babylonia".


---

## 3. Cenário e premissa

- **Punishing Virus**: vírus que corrompe máquinas e transforma mecanoides em **Corrupted**, hostis à humanidade. Uma variante posterior gera a **Red Tide** (maré de líquido vermelho, espinhos e massas biológicas) e as **Hetero-Creatures** (Corrupted biológicos), que evoluem para Hetero-Sapiens/Hetero-Humanoids.
- **Babylonia**: estação espacial que virou refúgio dos sobreviventes; sede do governo (presidente **Hassen**, CTO **Asimov**, comandante **Nikola**). Abaixo dela, a Terra é o campo de batalha.
- **Constructs**: humanos cuja consciência (**M.I.N.D.**) foi transferida para corpos mecânicos (**frames**). O **Inver-Device** os protege do vírus usando-o como antígeno. Sobrecarga causa **M.I.N.D. deviation**.
- **Commandant**: humano que se conecta aos Constructs pelo **Mind Beacon**; protagonista, sem nome (usa `【kuroname】`) e sem gênero definido. Recusa tratar Constructs como descartáveis.
- **Ascendants**: seres que tiram poder do vírus pela **Ascension Network**; os **Agents** (Luna, Vonnegut, Cradle…) estão acima deles. O "filtering" da rede seleciona quem sobe.
- **Golden Age**: era pré-catástrofe da humanidade.
- **Gestalt**: IA central de Babylonia (tem "vontade" própria e, no fim, manipula eventos). **Huaxu**: IA de Kowloong.
- **Kurono**: organização de pesquisa/poder ligada ao Governo Mundial, por trás de projetos secretos (**Project Winter**, Cthylla, Echo).

### 3.1. Linha do tempo da história principal (resumo)

- **00 Prologue** — Lucia e o Commandant, feridos, tentam retomar a City 015. Liv e Lee chegam. Numa igreja surge **Alpha**, Construct ligada ao vírus, de movimentos idênticos aos de Lucia; poupa o grupo e "espera a escolha" de Lucia.
- **01 Graffiti Art** — grafites feitos com fluido de Construct atraem Corrupted; o culpado é **Nozzle** (antes **Anthony**), robô pintor "iluminado" pela **Sagemachina**. Celica ajuda. Asimov se recusa a explicar as anomalias de Alpha.
- **02 Journey of Torture** — a "**Iron Maiden**" é **Tifa**, única sobrevivente do esquadrão **Suzaku**, que virou Ascendant pelas mãos de **Roland** após a morte do seu commandant. **Vera** (Cerberus) revela a verdade; Lee leva um golpe no lugar de Liv; **Chrome** (Strike Hawk) resgata o grupo.
- **03 Final Exhibition** — numa mansão-museu, **Kamui** (Strike Hawk) encontra Roland; Kamui conhece Lucia, que não se lembra dele. Roland infecta Kamui.
- **04 Forgotten Sand** — deserto, verme de areia **Vassago**. **Watanabe**, líder dos **Forsaken** (ex-Constructs abandonados na Grande Evacuação), treinou com Lucia e Kamui no passado; sequestra Liv. Memórias de **Zack**, **Leon**, Copperfield e Emma.
- **05 Shattered Illusion** — instalação de pesquisa de M.I.N.D.; Lee usa o pingente do irmão **Murray**. Gabriel roubava consciências dos Forsaken; Liv as salva mas fica presa; o Commandant a resgata com o Mind Beacon. **Nanami** aparece.
- **06 Alloy Contamination** — Kamui tem outra consciência dentro de si (**Camu**). **Bianca** (Purifying Force) vem executar desertores; Vera quer executar Kamui; Chrome adia.
- **07 Inver-Collapse** — **Karenina**, parceira de Bianca, sobreaquece com a energia "**Tenebrion**". Nanami batiza o robô **Rohacchi**.
- **08 Consumed by Darkness** — Kamui e Camu fazem um acordo dentro da M.I.N.D. A Estação Espacial Internacional corrompida ataca Babylonia.
- **09 Fallen Star** — operação na estação; o núcleo gravitacional vira o **Punishing Heteromer**; **Ayla** busca **Selena**; Watanabe some ao perseguir o núcleo. **Jamilah** e **Sophia** (Akdilek) observam a queda.
- **10 Eternal Engine** — trem da **Akdilek Commercial Alliance**; aristocratas (**Aston**, **Ashlar**) querem o Hetero-Core; **Changyu** e Sophia são Constructs de Jamilah. Lee ganha o frame **Entropy**, Bianca o **Veritas**.
- **11 Nona Ouroboros** — o Commandant some e acorda no navio **Nighter** (Kowloong Chamber of Commerce); IA **Huaxu**, colares de controle; **Villier** se passa por **Qu**. **Murray** fez acordo com Villier.
- **12 Kowloong Metropolis** — cerco a **Kowloong**; Qu revela a **Tabula Akasha**; Lucia perde para Alpha, **Luna** (irmã de Lucia) a chama para ser Ascendant; Asimov dá a Lucia o frame **Plume** (com dados de Alpha), que apaga memórias. Fala final: "See you soon, Commandant."
- **13 Fake Ascension** — ataque de Huaxu/Gestalt a Babylonia; simulação **Spear of F.O.S.**; ruínas da **City 075** e a Red Tide. Revela-se o passado de Lucia: o ex-commandant **Ravenge** abandonou **Murol** e **Xun** e atirou nela; Babylonia apagou os registros; Lucia chegou a virar Ascendant. Gabriel trai Luna no **Polyphage Abyss**. **Lamia** se disfarçava de Murray.
- **14 Imprisoned Sight** — Commandant detido por Kurono; Chrome (frame **Glory**) enfrenta o Agent **Vonnegut**, **Cinderelik** e a criatura "**Mother**". Alpha mata Gabriel. Pista sobre o **Project Winter** (Ann e Rand).
- **15 The Last Spark** — Vera (frame **Garnet**) foge com o Commandant; cidade submersa **Atlantis** (reator de ponto zero); **Lustrous** e a origem de **Lamia**; **Omega File** (energia que absorve o vírus).
- **16 Evernight Beat** — **Pulia Forest Park**, **Hetero-Hive Mother**, Hetero-Sapiens, gêmeos não identificados; **Hans** se sacrifica com o **Longinus Arsenal**. Roland se disfarça de "Rolmo"; Zack se sacrifica.
- **17 The Surviving Lucem** — cidades caem; refugiados (**Stanley**, Shrek, **Fantine**, **Cosette**); esquadrão **Egret** (Vanessa, Bambinata). Liv vira portadora da Arma Ômega no frame **Empyrea**, salva a cidade e quase morre; volta ao Eclipse.
- **18 Her Last Bow** — história de Nanami como a primeira máquina a despertar (a Sagemachina) e da **Church of Machina**; futuros possíveis e o **Eternal Winter**.
- **19 A New Divide** — **Teddy** (Engineering Force, antes "Christina", irmã de **Leonardo Norman**); base lunar; Karenina destrói o motor de ponto zero; Luna recupera o poder de Agent.
- **20 Across the Ruined Sea** — **Chiko** (vice-capitã da Purifying Force) vira Hetero-Humanoid; culto **Scarlet Revelation**; Bianca assume a persona de "bruxa" (frame **Stigmata**).
- **21 Spiral of Chronos** — **Hetero-Tower**; Lee (frame **Hyperreal**) recusa os **Observers** e cria a **Clean Zone**.
- **22 Renaissance du Fantastique** — cidade **Constellia**; esquadrão **Iris Warbler** (Ayla, **Sica**, **Lena**); **Project Echo**.
- **23 Wintry Shackles** — novo filtering da Ascension Network; **Fort Winter**; **Lilith**; Project Cthylla.
- **24 Chaos Unsnarled** — Cerberus; **No. 21** e o robô **Buddy** (vira **Fenrir**).
- **25 Everglowing Justice** — frota **Utopia**; **Alisa**, **Cecily**; experimentos ilegais.
- **26 Cradle Parade** — clone do Commandant; Vonnegut = Kilgore Trout; o ovo/"Key" eclode como **Chaos**.
- **27 Aeon Reforged** — passado de Watanabe (**Shin**, **Ballard**); Watanabe assume os Forsaken e negocia a paz.
- **28 Polaris Bond** — Kowloong, **Zheng** e Qu; **Duheng** tenta matar Qu; Gestalt tem "memética contaminante".
- **29 Source Beacon** — sem resumo disponível.
- **30 Stars Ensnared** — **Agent Zero**, **Selene** (fragmento de Luna); Luna recupera o título de Agent; trégua com o Commandant.


---

## 4. Personagens e vozes

Quando a fonte não descreve a fala, a orientação vem do tom das falas originais no jogo.

| Personagem | Quem é | Como falar em PT-BR |
|---|---|---|
| **Commandant** | protagonista humano, líder da Gray Raven | gênero neutro; opções de diálogo curtas e diretas |
| **Lucia** | líder de campo da Gray Raven; calma, leal, autossacrificante; perdeu memórias; irmã de Luna; gosta de pelúcias de sapo | formal e contida em missão ("Permissão para engajar o inimigo"), afetuosa e sóbria fora; "obrigada" |
| **Lee** | atirador e técnico da Gray Raven; distante, sarcástico, direto; irmão de **Murray** (relação tensa) | frases secas e precisas, ironia ("Talvez seu QI não seja pior que o de um humano médio"); evitar gírias; "obrigado" |
| **Liv** | suporte/médica; tímida, gentil, teimosamente altruísta | hesitações ("N-não… não me olhe assim…"), encorajamento ("Vou me esforçar!"); "obrigada" |
| **Nanami** | Construct alegre e enigmática; na verdade a primeira máquina desperta (Sagemachina) | animada, brincalhona, fala de si na 3ª pessoa às vezes ("Nanami está numa missão importante!"); manter |
| **Kamui / Camu** | Strike Hawk; Kamui é animado e boa-praça; Camu é a consciência agressiva dentro dele | Kamui informal e expansivo; Camu áspero e ameaçador |
| **Chrome** | capitão da Strike Hawk; sério, responsável | formal, ponderado |
| **Wanshi** | Strike Hawk; preguiçoso, sonolento | arrastado, displicente |
| **Vera** | capitã do Cerberus; sarcástica, provocadora, temperamental | ácida, debochada; pode usar palavrão leve se o original usar |
| **Noctis / No. 21** | Cerberus; Noctis é brigão e orgulhoso; No. 21 é selvagem, fala pouco | Noctis bravateiro; No. 21 frases curtas |
| **Bianca** | Purifying Force; fria, rígida, depois "bruxa" | formal, disciplinada |
| **Karenina** | Engineering Force; impetuosa, competitiva | explosiva, informal |
| **Teddy** | vice-capitã da Engineering Force | — |
| **Watanabe** | líder dos Forsaken; cínico, prático | informal, irônico |
| **Hassen** | presidente de Babylonia | formal, político |
| **Asimov** | CTO; gênio, impaciente, reservado | técnico, seco |
| **Nikola** | comandante militar; duro | ordens curtas, formal |
| **Murray** | irmão de Lee; ambíguo, negocia com todos | educado e evasivo |
| **Luna / Alpha** | irmãs de Lucia; Ascendants/Agent | Luna altiva, distante; Alpha fria, lacônica |
| **Roland** | Ascendant; teatral, galanteador, ama "espetáculos" | floreado, irônico |
| **Gabriel** | Ascendant; arrogante, cruel | grandiloquente |
| **Lamia** | Ascendant; manipuladora | doce e venenosa |
| **Vonnegut** | Agent; filosofa sobre a humanidade | solene |
| **Qu** | Monarca de Kowloong; nobre, altiva | formal, régia ("Lady Qu" pelos súditos) |
| **Jamilah / Sophia / Changyu** | Akdilek; Jamilah negociante; Sophia leal; Changyu formal | Jamilah calculista; Changyu cortês |


---

## 5. Marcações

| Marcação | Exemplo | Regra |
|---|---|---|
| Cor e tamanho | `<color=#ffda58>…</color>`, `<size=60>…</size>` | manter a abertura, o conteúdo marcado e o fechamento; traduza o texto de dentro. Sem espaço dentro nem em volta da tag quando o original não tem (erro comum: `<size=60> para a Era de Ouro. </size>`) |
| Quebra de linha | `\n` | manter a quantidade; pode mudar de posição para a frase fluir |
| Variáveis | `{0}`, `{1}`, `%s`, `%d` | manter exatamente |
| Nome do jogador | `【kuroname】` | manter; o nome não tem gênero (regra 2 da seção 1) |
| Cores soltas e chaves | `#ffc259`, `Key` | não traduzir (seção 7) |

O PT leva as mesmas marcas do EN, em volta dos termos equivalentes. Não acrescente marcas vazias nem soltas
depois do ponto final para igualar a contagem (o QA acusa `marcas:enchimento`); reestruture a frase.


---

## 6. Tamanho e espaço

- O PGR não tem limite de bytes: o `aplicar.py` remonta as tabelas e os bundles com o texto do tamanho que for.
- Botões, rótulos e abas têm pouco espaço na tela: prefira formas curtas (seção 7).
- O QA sinaliza `tamanho` quando o PT fica muito maior ou menor que o EN (possível corte ou alucinação).


---

## 7. Interface

- Botões e rótulos curtos, com inicial maiúscula só na primeira palavra ("Em uso", "Atualização em andamento").
- Mensagens de confirmação no imperativo/infinitivo, como o jogo faz ("Confirmar?").
- Mensagens de erro do servidor (`codetext`, `rpcexceptioncodetext`) começam com o código numérico: manter o número e traduzir o resto.
- Não traduzir chaves (`Key`) nem cores (`#ffc259`).
- Missões e condições no imperativo ou infinitivo, como o jogo faz ("Conclua 3 vezes a fase 1-5" / "Concluir…").
- "Clear" = "Concluir/Conclua" (fase), nunca "Limpar"; "Unlocks …" = "Desbloqueia …"; "Lv." fica "Lv.".
- Siglas de atributos: ATK = ATQ, DEF = DEF, HP = PV, CRIT = CRIT, DMG = Dano. Ranks como estão (S-Rank = Rank S, SSS-Rank = Rank SSS).
- Números e variáveis como estão, na mesma ordem do EN (a memória reaproveita traduções que só mudam números).
- Item que é só nome próprio, código ou onomatopeia: repita o EN (fica marcado como mantido em inglês).
- Datas em português: "21 de março", "1º de abril", "10 de junho de 2160"; nunca "Março 21st".
- Ordinais com º/ª, antes do substantivo e concordando com ele: "3º Batalhão", "1ª Companhia de Engenharia", "25º andar". Séculos e ruas usam o número: "século 22", "Rua 38".
- Horas sem espaço depois dos dois-pontos ("7:30") e com "às" ("às 8:30"). Em contagem regressiva, "em 23:59:59" está certo.
- Termos de interface já usados no jogo: apêndice A. Os do glossário (seção 2) têm prioridade.


---

## 8. Erros recorrentes

Encontrados por amostragem nas traduções existentes:

1. **Termo inconsistente**: frame → quadro/moldura/chassi; Forsaken → Abandonados/Renegados; Science Council → 3 formas; Hetero-Creature → 3 formas. Seguir o glossário.
2. **Concordância**: "Bianca podiam", "os Vírus Punishing", "dos Rede de Ascensão", "Desejos fraturou".
3. **Sentido errado**: "Have you guys gone head-to-head with the Ascendants?" → "Já se deram bem com os ascendentes?" (correto: "Já enfrentaram os Ascendentes?"); "body-bending" → "dobrador de corpo"; "No sign of the Corrupted or Red Tide" → "Nenhum sinal da Maré Corrupta ou Vermelha"; "Sagemachina" → "Sátima"; "MIND BEACON" → "MÍNIMAS BEM-VINDO".
4. **Tradução literal/robótica**: "Linhas e filas de Constructos", "seus Dispositivo Inver", "Uniframe A habilidade não atende…".
5. **Frases cortadas ou com sentido perdido**: "Pode olhar para mim" (look it over for me = "dar uma olhada para mim").
6. **Marcação alterada**: espaços inseridos dentro de `<size>`/`<color>`.
7. **Gênero do Commandant** fixado no masculino ("mais tolo do que…").
8. **Outros já corrigidos em massa** (atenção ao traduzir): "Corrupted" deixado em inglês (~600) ou como "Corruptos"; "criaturas heterossexuais"/"criaturas hétero-…" por Heterocriaturas; "Sinalizador Mental"/"Beacon Mind" por Farol Mental; "Polifágico" por Polífago; "Tide Vermelho"/"Marinho Vermelho" por Maré Vermelha; "Forsaken" em inglês; M.I.N.D. no masculino (~1.450, agora "a M.I.N.D."); espaços em símbolos ("> > > >", "< NOME >", "( 65% )", "SDC- 39"); texto repetido em loop ("vermelho vermelho vermelho", "bip, bip, bip…").
   Também já corrigidos em massa: "Paper Crane" em inglês ou como "Garça de Papel" (Tsuru de Papel); "Pulao Crew" e "Kowloong Crew" em inglês ou como "equipe" (Tripulação da Pulao, Tripulação de Kowloong); "Core-Hetero"/"Núcleo Hetero" (Heteronúcleo); "berço de Deep Blue" (Berço do Azul Profundo); "Project Winter" (Projeto Inverno); grafia de Portugal ("Económica", "Ómega"); "Babylonia Constructo" (Constructo de Babylonia).
9. **Rubricas omitidas**: há falas com as rubricas cortadas entre parênteses ("(Steps forward) Good night." → "Boa noite."). Não é erro grave, mas ao revisar à mão vale recolocá-las.
10. **Linguagem neutra com "x" ou "e"** ("sozinhx", "amigues", "juntes", "elu"), vista nos tutoriais: nunca use, não existe no português oficial; o `importar` e a verificação do PR recusam. No plural misto, use o masculino ("vamos juntos"). Para o Comandante, reescreva sem marca de gênero ("sem mim", "por conta própria"); para outra personagem, use o gênero dela; no genérico, o masculino ("como se fôssemos amigos").


---

## 9. Onde consultar contexto

Quando uma fala for ambígua (gênero de quem fala, a quem se refere "frame", se é nome próprio etc.), use estas fontes antes de decidir.

### 9.1. Dentro deste projeto (fonte principal: o próprio texto do jogo)

| O quê | Onde | Para quê |
|---|---|---|
| A história, cena por cena, com EN e PT | `textos/historia/<grupo>/<capítulo>.json` (grupos na ordem do menu Arquivo > História: principal, oculta, Floating Record, extras, interlúdios, eventos…), `textos/historia/Afinidade/<personagem>.json`, `textos/historia/Outras/` e `Sem capitulo/` | Ler as falas antes e depois. Cada linha traz `_quem` (quem fala) e `_tipo` (301 fala, 302 opções, 304/307/309/310 narração e legendas) |
| Interface com EN e PT | `textos/interface/text.json` (tabelas `text`, `luatext`, `codetext`, `rpcexceptioncodetext`) e `textos/interface/telas/` (textos fixos das telas) | A chave da linha diz em que tela ou sistema o texto aparece |
| Itens, personagens, missões, combate, tutoriais, modos de jogo, arquivo | `textos/itens/`, `personagens/`, `missoes/`, `combate/`, `tutoriais/`, `modos/`, `arquivo/` | Ver como um termo já foi traduzido e manter a consistência |
| Legendas dos vídeos | `textos/legendas/*.tsv` | Cenas em vídeo (início, fim, texto) |
| Problemas sinalizados | `traducao/qa.json` (de `qa.py`), `contexto/varredura.json` (de `varredura.py`) | O que ainda precisa de revisão |
| Extração completa do jogo em inglês | `extracao/` (tabelas em CSV, `.lua`, textos) | Outros textos (descrições de itens, arquivos, e-mails) que ajudam a entender termos |

Como achar a cena de uma fala: procure o texto em inglês em `textos/historia` e leia o arquivo da cena.

```powershell
rg -F "texto da fala em inglês" textos/historia
```

Cada cena é um container `assets/temp/bytes/client/movie/movies/movie<id>.tab.bytes` dentro do arquivo do capítulo, com o nome da fase em `_nome`. O prefixo do id indica a origem: `zx` história principal, `hg` afinidade, `hd` e outros eventos. Os sufixos `ba`/`ea` costumam marcar início e fim da fase.

### 9.2. Fontes externas (feitas por fãs; em conflito, vale o texto do jogo)

- **Gray Ravens Wiki**: tem um resumo por capítulo (00–30) e perfis de personagens e frames.
  - https://grayravens.com/wiki/Story_Summary
  - https://grayravens.com/wiki/GRAY_RAVENS (esquadrão)
- **Punishing: Gray Raven Wiki (Fandom)**: personagens, glossário (*lore*) e transcrições de eventos. Bloqueia acesso automatizado (erro 402), então consulte pelo navegador.
  - https://punishing-gray-raven.fandom.com/
- **TV Tropes**: personagens e temas. Também bloqueia acesso automatizado (erro 403).
  - https://tvtropes.org/pmwiki/pmwiki.php/VideoGame/PunishingGrayRaven
- **Site oficial global** (notícias, apresentação de personagens e eventos):
  - https://pgr.kurogame.net/
- **Comunidade** (perguntas sobre *lore* e gênero ou papel de personagens secundários):
  - https://www.reddit.com/r/PunishingGrayRaven/
- **Vídeos de história** no YouTube: busque "PGR story" + nome do capítulo ou evento. Servem para ver a cena montada (quem está na tela, tom da fala).

As seções 3 e 4 deste guia já resumem o que foi coletado dessas fontes. Consulte-as primeiro.


---

## 10. Fluxo de trabalho: tradução por lotes

Antes de começar, leia as seções 1 (regras), 2 (glossário), 4 (vozes), 5 (marcações) e 7 (interface).

**Ambiente**

- Python 3.14 do venv da raiz (`../AGENTS.md`, seção Python), com `PYTHONIOENCODING=utf-8`; rode tudo a partir de `PGR/`.
- Não rode o jogo, não leia a memória dele e nunca mande textos para serviços externos de tradução.
- Só crie ou edite os `traducao/lotes/L####_pt.json` dos seus lotes. Não grave em `textos/` por fora do `lotes.py`
  enquanto houver lotes abertos; uma correção pontual pode ser feita editando a linha (só o PT) com a ferramenta
  de edição de arquivos.
- Não crie scripts nem listas no repositório: `lotes.py` e `qa.py` cobrem o fluxo (`../AGENTS.md`, "use as
  ferramentas").
- Grave o `_pt.json` com a ferramenta de escrita de arquivos, nunca pelo terminal (argumento, pipe, `echo`): o
  PowerShell troca acentos por `?`. O `importar` recusa lotes com texto corrompido.

**Passos** (repita do 2 ao 6 até cobrir sua parte)

1. `python extrator/lotes.py resumo`: traduzidos e pendentes por pasta.
2. `python extrator/lotes.py novo 120 <pasta>`: próximo lote, da pasta que lhe foi dada (ex.: `itens/`). Sem prefixo,
   segue a ordem dos arquivos de `textos/`.
   - A saída traz o nome do lote (`L0001`), `#glossário` (termos presentes), `## arquivo | tabela` e linhas
     `id|quem fala ou coluna|EN`.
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
7. Ao fim da sessão, `python extrator/qa.py`: auditoria geral (todos os tipos, mais os
   arquivos soltos). Leva minutos: rode em segundo plano.
8. `python extrator/lotes.py estado`: regrava no `ROADMAP.md` o bloco "Progresso", o progresso de cada
   etapa e o mapa por arquivo (✅ 🔄 ⬜ e %), a % nos READMEs e a seção 2 deste guia.
9. Envie por pull request (abaixo).

**Enviar: sempre por pull request**

A `main` publica direto para os jogadores. Quem contribui (pessoa ou agente) nunca commita nela, não envia
(`git push`) para ela e não faz merge: o trabalho vai num branch e entra por pull request, revisado por quem mantém
o projeto. Não é preciso fork. Passo a passo e o que entra no commit: `../CONTRIBUTING.md`, seção 6.

1. Antes do primeiro lote, crie o branch: `git switch -c traducao/<jogo>-<area>` (ex.: `traducao/pgr-itens`).
2. Antes de commitar, `git branch --show-current` tem de mostrar esse branch, não `main`.
3. Commite só `textos/` (e `contexto/por_linha/`, na revisão por contexto) e o que o `estado` regravou
   (o `qa.json` e os lotes ficam fora do git).
4. Rode `python ../common/verificar_pr.py`: é a mesma verificação que o PR roda no GitHub (EN intacto, formato,
   acentos, progresso do `ROADMAP.md`). Só envie com `ok`.
5. `git push -u origin <branch>` e `gh pr create --base main --fill`. Correções pedidas na revisão vão no mesmo
   branch. O `lotes.py importar` recusa a branch `main` e avisa se o branch está atrás da `origin/main`.

**Corrigir o que já foi traduzido**

- `python extrator/lotes.py revisar 100 --qa <tipo>` (ex.: `acento`, `misto`, `tags`, `comandante`, `glossario`, `variante`): lote com o EN e o PT atual dos textos
  sinalizados no último `qa.py`. Grave no `_pt.json` só os ids que mudam e siga os passos 4 e 5.
- `python extrator/lotes.py revisar 50 historia/ --busca REGEX`: o mesmo, por busca no EN ou no PT.
- Acentos corrompidos: `revisar 100 --qa acento --sugerir` já grava no `_pt.json` o que a ferramenta resolveu;
  confira e corrija à mão só o que ela listar.
- Termos do glossário: depois de mudar o `glossario.json` (seção 2.4), `revisar 100 --qa glossario` e `--qa variante`.
- `python extrator/lotes.py ver <prefixo ou chave> [--pendentes|--traduzidos] [--busca REGEX]`: só consulta
  (contexto, um termo, uma área).
- Falas da história com o contexto da cena: revisão por contexto (seção 11), que grava em
  `contexto/por_linha/` e entra com `lotes.py importar-por-linha`.

**Montar e publicar** (quem coordena)

1. `python extrator/aplicar.py "<pasta do jogo>"` (simulação) e depois com `--gravar`: monta `payload/` e
   `manifest.json` e grava `jogo` em `traducao.json`. Só os bundles que mudaram são remontados; a primeira vez
   (ou `--tudo`) leva uns 30 min: rode em segundo plano.
2. Confira `traducao.json` (a versão da tradução muda à mão).

Depois, publique conforme `../AGENTS.md`, seção Release (`release.py pacote` e `publicar`, catálogo assinado).

**Modelo**: use um modelo forte para falas da história e um menor para interface, rótulos e itens.

**Relatório final**, em poucas linhas: lotes feitos; quantos itens você traduziu e quantos a memória resolveu;
problemas que não conseguiu resolver.

---

## 11. Revisão por contexto

Revisa falas já traduzidas, um capítulo por vez, na ordem da história. Antes, leia as seções 1, 2 e 4 e os resumos dos capítulos anteriores em `contexto/resumos/`. Só crie arquivos em `contexto/por_linha/` para os capítulos que lhe foram dados.

**Revisar um capítulo é revisar tudo o que o jogo mostra nele**: as cenas e também as falas de batalha, os balões com retrato que aparecem durante as fases do capítulo (tabelas `fightmovietalknew` em `textos/combate/fight.json`). O `revisar.py capitulo` mostra as duas coisas; as falas de batalha vêm no fim, todas, agrupadas por fase.

Um capítulo principal que tem história oculta (`historia/02 Historia oculta/`, mesmo nome do capítulo) é revisado junto com ela: primeiro o principal, depois a oculta, que continua a mesma trama. As histórias extras ocultas (`06 Extra oculta`) seguem a extra de mesmo código. A correspondência está na tabela 4.1 do `ROADMAP.md`.

**Passos**

1. Capítulos com itens: `python extrator/revisar.py capitulos "historia/01"` (`[x]` = já revisado; `[~]` = cenas revisadas, falas de batalha ainda não).
2. Liste um capítulo: `python extrator/revisar.py capitulo "historia/01 Historia principal/002 01 Graffiti Art.json"`.
   - A saída vem agrupada por cena (`## cena — nome da fase`), na ordem da história. As linhas `·` são as falas vizinhas, só para contexto: `id|quem fala|EN || PT`.
   - As linhas `>` são os itens a decidir: `id|coluna|quem fala|EN || PT «tipo: nota»`.
   - `«sugestão: …»` é uma correção já proposta por outro agente e ainda não revisada: aceite, ajuste ou descarte.
   - No fim, `#gêneros` traz o gênero de cada falante (F/M). Para ler a cena inteira, abra o arquivo do capítulo em `textos/historia/`.
   - Depois vem `# Falas de batalha`, com `## batalha — fase <Id>` e uma linha `> tabela/Id|Text|quem fala|EN || PT` por fala. Revise **todas** elas, com o enredo do capítulo em mente: muitas são traduções antigas, com espaços sobrando dentro das marcas (`<size=33> Texto </size>`), frases palavra por palavra e nomes tratados como palavras soltas. Mantenha as marcas do EN, sem espaços a mais dentro delas.
3. Leia o capítulo inteiro (não só os itens) e grave `contexto/resumos/<grupo>/<capítulo>.md` com o enredo por fase, uma tabela de personagens (gênero, papel, voz) e notas de tradução, no formato dos resumos existentes.
4. Para cada item `>`, decida se o PT está errado **no contexto**; se estiver, escreva o PT corrigido inteiro. Erros claros nas linhas `·` também podem ser corrigidos (gênero, sujeito trocado, frase sem sentido, nome traduzido por engano, como "Nameless Sage" → "Salvamento Inominável"), na coluna mostrada (`Params[2]` para falas). Corrija também o que a leitura revelar e a varredura não pegou. Não reescreva por gosto.
5. Grave as correções em `contexto/por_linha/<mesmo caminho do capítulo>`:
   ```json
   {"moviehd01601ba": {"36": {"Params[2]": "O que está fazendo dormindo aqui, Comandante? Muito cansaço, imagino?"}}}
   ```
   As falas de batalha entram no mesmo arquivo, com a tabela no lugar da cena: `{"movietalk000006": {"1026010701": {"Text": "Ai!"}}}`.
   Grave o arquivo mesmo sem correções (`{}`): ele marca o capítulo como revisado. Num capítulo com falas de batalha, ele só conta como revisado por inteiro com uma chave `movietalk…` ou, se nenhuma fala de batalha precisar de correção, com `"_batalha": "revisada"`.

**Como decidir, por tipo**

- **comandante** (escolha do jogador ou fala de 【kuroname】 com gênero em 1ª pessoa) e **comandante_ouvinte** (adjetivo com gênero dirigido ao Comandante): reescreva sem gênero (regra 2 da seção 1):
  - "Obrigado" → "Agradeço", "Valeu" (tom informal) ou reestruture;
  - "Estou preocupado com você" → "Fiquei com medo por você" / "Você me preocupa";
  - "Está ferido?" → "Você se machucou?"; "Está cansado?" → "Precisa descansar?";
  - "Estou pronto" → "Tudo pronto" / "Vamos lá".
  Se o adjetivo se refere a outra pessoa, está certo.
- **genero_falante**: se a palavra com gênero se refere a quem fala, concorde com o gênero dele (F → "obrigada", "sozinha"). Se ela se refere ao Comandante, regra neutra; a outro personagem, concorde com ele.
- **genero_terceiro**: concorde com o gênero do personagem citado. Se o adjetivo se refere a outra coisa ("a voz de Asimov parece abafada"), está certo.
- **tu**: use "você", salvo fala arcaica intencional (tom bíblico, ritual).
- **frame_ela**: "frame" é masculino; o pronome é "ele/dele" (ou reestruture). Se "ela" se refere a uma personagem, está certo.

**Depois da revisão** (quem coordena): confere o arquivo, roda `python extrator/varredura.py` e leva as correções para `textos/` com `python extrator/lotes.py importar-por-linha "contexto/por_linha/<capítulo>"`. Depois, `python extrator/qa.py "historia/<grupo>/"` e corrige o que o QA apontar nas falas alteradas.

**Relatório final**: capítulos cobertos, quantas correções gravou (itens sinalizados e extras) e padrões recorrentes que valeria corrigir de forma automática.


---

## 12. Decisões do usuário

Decisões de estilo e de termos tomadas pelo usuário. Os termos aprovados ficam no glossário (seção 2, `status`
`"aprovado"`); registre aqui as decisões que não cabem numa linha do glossário.

1. "o Escolhido" (título do Comandante no evento Begin Anew) fica como está.
2. "The Merciful One" é sempre "o Misericordioso" (título no masculino; o pronome de Ishmael continua "ela").
3. Esquadrões: "o esquadrão Gray Raven", "a Gray Raven" (seção 2.6).
4. Pendentes: "Iron Maiden" (hoje "Donzela de Ferro"; ficar em inglês como os outros nomes próprios?) e títulos
   compostos com nome ("Capitão Gunnar", mantidos traduzidos).
5. **Ping.** Não é a latência da rede: é gastar orbes para usar a habilidade deles.
   - Nome da jogada ou do sistema: fica "Ping" ("3-Ping", "Habilidade de Ping", "Barra de Pings").
   - Verbo sobre o orbe ("ping a Red Orb", "orbs pinged"): **ativar** ("ativar um Orbe Vermelho", "orbes ativados").
     Nunca "pingar" nem "tocar". Se a frase também tiver "trigger", use "acionar" para ele ("ativar orbes aciona...").
   - "Tap" é o toque na tela: "Toque em Orbe Vermelho".
6. **Classes** sempre em português: Atacante, Tanque, Suporte, Amplificador, Vanguarda, Aniquilador, Observador,
   Rompedor (Breaker) e Interligador (Overlinker). Nomes próprios com "Breaker" (Heaven Breaker) não são a classe.
7. **"the commandant"** no meio da frase leva artigo: "o/do/ao Comandante" ("causa 3 de Dano ao Comandante"). O
   artigo não libera adjetivo com gênero: a regra 2 da seção 1 continua valendo.
8. **Nomes de Revestimentos** iguais aos de `personagens/fashion.json`, em todos os arquivos. Nomes de personagem ou
   de frame que aparecem nas mesmas listas (BLACK★ROCK SHOOTER, Daybreak) ficam em inglês.
9. **Nomes fixos.** BLACK★ROCK SHOOTER (franquia) fica sempre em inglês; Heaven Breaker (chefe) é "Quebra-Céus";
   Berserk Fusion (arma) é "Fusão Furiosa".
10. **Contexto antes do glossário.** Uma palavra pode ter mais de um sentido ("Pinion" é asa, não a peça mecânica). O campo
    `contexto` do glossário (coluna "Contexto") diz quando a tradução vale; leia a frase antes de aplicá-la.
11. **"Signature - X"** (rótulo de habilidade) é "Assinatura - X"; o nome da habilidade fica como já estiver.
12. **Gênero dos personagens.** Vale o da coluna "Gênero" do glossário, também em artigos e adjetivos ("a pequena Luna",
    "onde está o Wanshi"). Huaxu é "a Huaxu". Gestalt não tem gênero no inglês ("it"); em português, use "a Gestalt".
13. **Norman Mining Corp** é "a Mineradora Norman". A família continua "os Norman", nunca "normandos".
14. **Sage** é "a Sábia" quando é a Nanami (Despertos e Igreja de Machina), com artigo e concordância no feminino. O mago
    dos eventos ("Nameless Sage") é "o Sábio Sem Nome", no masculino.
15. **Keystaff** (arma da Ishmael) é "o Bastão-Chave". **High Wall** é "Muro Alto", também como apelido de personagem.


---

## Apêndice A. Glossário de interface

Termos de interface já usados no jogo, com o número de ocorrências quando o levantamento foi feito. Use as mesmas formas; os termos da seção 2 têm prioridade. "(manter)" = fica em inglês.

Nomes que apareciam de várias formas e agora têm uma só: "Full-Realm Support" = Suporte de Domínio Total; "Camp Support" = Suporte do Acampamento; "Return Support" = Apoio ao Retorno; "Support Skill Component" = Componente de Habilidade de Apoio; "Pioneers of Peril" = Pioneiros do Perigo; "Breakers Resurfaced" = Quebradores Ressurgidos; "Twilight Matrix" = Matriz do Crepúsculo; "Mirrorflow Matrix" = Matriz do Fluxo Espelhado.

| EN | PT | ocorrências |
|---|---|---|
| Complete | Concluir | 228 |
| Tap Basic Attack | Toque em Ataque Básico | 129 |
| Use | Usar | 123 |
| Lucia | (manter) | 105 |
| Advance | Avançar | 98 |
| Tap Signature | Toque em Assinatura | 84 |
| Kamui | (manter) | 83 |
| Basic Attack | Ataque Básico | 77 |
| Vera | (manter) | 72 |
| Interlude | Interlúdio | 70 |
| Liv | (manter) | 69 |
| Babylonia | (manter) | 60 |
| Core Passive | Núcleo Passivo | 60 |
| Normal | (manter) | 58 |
| Overclock | (manter) | 58 |
| Special Dispatch | Despacho Especial | 55 |
| Adaptation Fitting | Adaptação | 54 |
| Tap Red Orb | Toque em Orbe Vermelho | 54 |
| Circuit Connect | Conexão do Circuito | 52 |
| Physical DMG | Dano Físico | 52 |
| Adelyde | (manter) | 48 |
| Get | Obter | 46 |
| Gray Raven | (manter) | 46 |
| Ultima Awaken | Ultima Despertar | 45 |
| Blue Orb | Orbe Azul | 45 |
| Tap Yellow Orb | Toque em Orbe Amarelo | 43 |
| Lee | (manter) | 42 |
| Luna | (manter) | 42 |
| Teddy | (manter) | 42 |
| Alpha | (manter) | 41 |
| Obtained | Obtido | 40 |
| Dawning Diary | Diário da Alvorada | 39 |
| Tap Blue Orb | Toque em Orbe Azul | 38 |
| Heartfelt Letter | Carta sincera | 36 |
| Watanabe | (manter) | 35 |
| Yellow Orb | Orbe Amarelo | 35 |
| Ayla | (manter) | 34 |
| Wanshi | (manter) | 33 |
| Fragrant Whispers | Sussurros Perfumados | 32 |
| Nirvatia | (manter) | 32 |
| Map | Mapa | 32 |
| Ping Red Orb | Ping Orbe Vermelho | 32 |
| Red Orb | Orbe Vermelho | 30 |
| Crimson Abyss | Abismo Carmesim | 29 |
| Leia | (manter) | 29 |
| Ping Blue Orb | Ping Orbe Azul | 29 |
| Affectionate Melody | Melodia Afetuosa | 28 |
| Signature Move | Golpe de Assinatura | 28 |
| Camu | (manter) | 26 |
| Jetavie | (manter) | 26 |
| Simulated Siege | Cerco Simulado | 25 |
| Total Cheer Points | Total de pontos de torcida | 25 |
| Corrupted | Corrompido | 25 |
| Babel Tower | Torre de Babel | 24 |
| Radiant Comradery | Camaradagem Radiante | 24 |
| Simulacrum Submersion | Submersão em Simulacro | 24 |
| Decor Blueprint | Projeto de decoração | 24 |
| Level | Nível | 23 |
| Signal Orbs | Orbes de Sinal | 23 |
| Ping Yellow Orb | Ping Orbe Amarelo | 23 |
| Tap Dodge | Toque em Esquivar | 23 |
| Rank | Patente | 21 |
| Primal Projection | Projeção Primordial | 21 |
| Kurono | (manter) | 20 |
| Signal Orb | Orbe de Sinal | 20 |
| Noan | (manter) | 19 |
| Main Story | História principal | 18 |
| Solitary Longings | Desejos Solitários | 18 |
| Shrouded Requiem | Réquiem Encoberto | 18 |
| Chrome | (manter) | 17 |
| Gabriel | (manter) | 17 |
| Story Stage | Palco da história | 17 |
| Shop | Loja | 17 |
| Memory Rescue | Resgate de memória | 16 |
| Path of Buried Wishes | Caminho dos Desejos Enterrados | 16 |
| Candle Light | Luz de vela | 16 |
| Threads of Destiny | Fios do Destino | 15 |
| Normal Story | História Normal | 14 |
| Limit Break | Quebra de Limite | 14 |
| Simulated Battlefield | Campo de Batalha Simulado | 14 |
| Moon Eater | Comedor de Lua | 14 |
| Surviving Samsara | Sobrevivendo ao Samsara | 14 |
| Lloyd | (manter) | 14 |
| Jagienka | (manter) | 14 |
| Tainted Moonrise | Nascer da Lua contaminado | 13 |
| Blazing Simulacrum | Simulacro Flamejante | 13 |
| Stellar Witching Hour | Hora da Bruxa Estelar | 13 |
| War Zone | Zona de Guerra | 12 |
| Phantom Pain Cage | Jaula da Dor Fantasma | 12 |
| Solitary Dream | Sonho Solitário | 12 |
| Norman Revival Plan | Plano de Renascimento Normando | 12 |
| Set | Conjunto | 12 |
| Simulated Trial | Teste Simulado | 12 |
| Halting Lasers | Lasers parados | 12 |
| New Mine | Nova Mina | 11 |
| Omniframe | (manter) | 11 |
| Polyphage Core | Núcleo Polífago | 11 |
| Behind the Curtain | Atrás da Cortina | 11 |
| Untold Naraka | Naraka incontável | 11 |
| Dream of Stagnant Cycle | Sonho com Ciclo Estagnado | 11 |
| Tidal Wishes | Desejos da Maré | 11 |
| Pterygota Queen | Rainha Pterigota | 11 |
| Corrupted Battlefront | Frente de Batalha Corrompida | 11 |
| Tip | Dica | 11 |
| Release Basic Attack | Liberar Ataque Básico | 11 |
| Tap QTE | Toque em QTE | 11 |
| New Life | Nova Vida | 11 |
| Thunderbolt Manual | Manual do Thunderbolt | 10 |
| Shape of Thunder | Forma de Trovão | 10 |
| Her Merciful Gaze | Seu olhar misericordioso | 10 |
| Path of Unclouded Hearts | Caminho dos Corações Desnudos | 10 |
| Joint Warfare | Guerra Conjunta | 10 |
| Clear Stage | Limpar fase | 10 |
| Auto Clear | Conclusão automática | 10 |
| Desperado Clash | Confronto Desesperado | 10 |
| Kurumi Tokisaki | (manter) | 10 |
| Skills | Habilidades | 10 |
| Kowloong | (manter) | 10 |
| Deep Dive | Aprofundamento | 10 |
| Extra DMG Reduction | Extra Dano Redução | 10 |
| Condensing Tides | Marés Condensadas | 10 |
| Yesterday Once More | Ontem mais uma vez | 10 |
| Neon Dynamite | Dinamite Neon | 9 |
| Love's Dawn | Amanhecer do Amor | 9 |
| Night Sonata | Sonata Noturna | 9 |
| Border Pact | Pacto de Fronteira | 9 |
| Lingering Stars | Estrelas Persistentes | 9 |
| Magpie's Fortune | Fortuna da pega | 9 |
| Mirage Blades | Lâminas Miragem | 9 |
| Cat Grab | Agarrar Gato | 9 |
| Guild War | Guerra de Guildas | 9 |
| Deep Realm Endgame II | Fim do Jogo do Reino Profundo II | 9 |
| Operation Guardians | Operação Guardiões | 9 |
| Strike Hawk | Golpe do Falcão | 9 |
| Serum Bundle | Pacote de Soro | 9 |
| Quick Upgrade | Aprimoramento Rápido | 9 |
| Gray Raven Commandant | Gray Raven Comandante | 9 |
| Floating Record | Registro Flutuante | 8 |
| Silent Night | Noite Silenciosa | 8 |
| Celica | (manter) | 8 |
| Nightfall Finale | Final do anoitecer | 8 |
| Sea of Stars | Mar de Estrelas | 8 |
| Chessboard Realms | Reinos do tabuleiro de xadrez | 8 |
| Base Point Neutralization I | Neutralização do ponto base I | 8 |
| Base Point Neutralization III | Neutralização do Ponto Base III | 8 |
| Deep Realm Endgame I | Fim do jogo do Reino Profundo | 8 |
| Insatiable Research | Pesquisa Insaciável | 8 |
| Command Bureau | Gabinete de Comando | 8 |
| Life's Luminance | Brilho da Vida | 8 |
| Uniframe | (manter) | 8 |
| Trailblazer | Desbravador | 8 |
| Awakening Tundra | Despertando Tundra | 8 |
| Image Guide | Guia de imagens | 8 |
| Event Mission | Missão do Evento | 8 |
| Gestalt | (manter) | 8 |
| Assault Mode | Modo de assalto | 8 |
