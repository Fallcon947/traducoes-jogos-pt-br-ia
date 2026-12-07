# Guia de tradução PT-BR — Punishing: Gray Raven

Referência para traduzir e revisar as falas da história e os textos de interface.
Montado a partir de:

- resumos de capítulos da wiki de fãs grayravens.com (Story_Summary, caps. 00–30; o cap. 29 não tem resumo em texto);
- perfis de personagem da grayravens.com (Lucia: Lotus, Lee: Palefire, Liv: Eclipse);
- análise das falas já traduzidas (escolhas de termos e erros recorrentes).

O TV Tropes (403) e a wiki da Fandom (402) bloquearam acesso automatizado e não foram usados.
A wiki é feita por fãs: em caso de conflito, vale o texto do jogo.

---

## 1. Regras gerais

1. **Preservar marcações exatamente**: `<color=#...>…</color>`, `<size=..>…</size>`, `\n`, `{0}`, `{1}`, `%s`, `%d`, `【kuroname】` (nome do jogador). Não pôr espaço dentro nem em volta das tags quando o original não tem (erro comum: `<size=60> para a Era de Ouro. </size>`).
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

## 2. Glossário padronizado

Escolha única por termo. Ao revisar, trocar as variantes pela forma da coluna PT-BR.

| Inglês | PT-BR (usar) | Variantes encontradas (corrigir) |
|---|---|---|
| Commandant | Comandante | comandante (minúsculo como título) |
| Construct | Constructo (o) | — |
| frame (corpo do Construct) | frame (o) | quadro, moldura, chassi |
| Uniframe / Omniframe | Uniframe / Omniframe | — |
| Punishing Virus | Vírus Punishing (singular) | "os Vírus Punishing", "aos Vírus Punishing" |
| Corrupted | Corrompidos | — |
| Ascendant(s) | Ascendente(s) (maiúscula) | ascendentes |
| Ascension Network | Rede de Ascensão (a) | "dos Rede de Ascensão" |
| Agent (da Ascension Network) | Agente | — |
| Transcendant | Transcendente | transcendente |
| M.I.N.D. | M.I.N.D. (a) | "o M.I.N.D." |
| M.I.N.D. deviation | desvio de M.I.N.D. | "M.I.N.D. de desvios" |
| M.I.N.D. link / connection | conexão de M.I.N.D. | — |
| Deep M.I.N.D. | M.I.N.D. Profunda | — |
| Mind Beacon | Farol Mental | Beacon Mente, "MÍNIMAS BEM-VINDO" |
| Inver-Device | Dispositivo Inver | dispositivos de Inver, Dispositivo Inver (minúsculas) |
| Iso-Device (grafia antiga) | Dispositivo Iso | — |
| Hetero-Creature | Heterocriatura | criatura Hetero, Criaturas Hetero |
| Hetero-Sapiens / Hetero-Humanoid | Hetero-Sapiens / Hetero-Humanoide | — |
| Hetero-Zone / Hetero-Tower | Zona Hetero / Torre Hetero | — |
| Inver-Hetero Tower | Torre Inver-Hetero | — |
| Red Tide | Maré Vermelha | "Maré Corrupta ou Vermelha" |
| Clean Zone / Dead Zone | Zona Limpa / Zona Morta | zona limpa |
| Conservation Area | Área de Conservação | — |
| Golden Age | Era de Ouro (a) | "do Era de Ouro", "dos Era de Ouro" |
| Task Force | Força-Tarefa | — |
| Purifying Force | Força Purificadora | Força de Purificação |
| Engineering Force | Força de Engenharia | — |
| Support Force | Força de Apoio | — |
| Science Council | Conselho Científico | Conselho de Ciência(s) |
| Parliament / Control Court | Parlamento / Tribunal de Controle | — |
| World Government | Governo Mundial | — |
| WGAA | WGAA | — |
| Forsaken | Abandonados | Renegados |
| The Merciful One (Ishmael) | o Misericordioso (título no masculino; o pronome continua "ela") | a Misericordiosa |
| Chosen One (título do Comandante em Begin Anew) | o Escolhido (decisão: manter) | — |
| Scavenger | Catador(es) | carniceiros, caxugas |
| Church of Machina | Igreja de Machina | — |
| Sagemachina | Sagemachina | "Sátima" |
| Omega Weapon / Omega File | Arma Ômega / Arquivo Ômega | — |
| Signal Orb | Orbe de Sinal | — |
| Gravity core / zero-point reactor | núcleo gravitacional / reator de ponto zero | — |
| Spear of F.O.S. | Lança da F.O.S. | — |
| Polyphage | Polífago | — |
| Phantom Tracer | Phantom Tracer | — |
| EMP | PEM | — |
| Co-Bot | Co-Bot | — |
| link chamber | câmara de conexão | — |
| squad | esquadrão | equipe (aceitável em fala informal) |

Gênero dos esquadrões: "o esquadrão Gray Raven", "a Gray Raven" (forma já usada na tradução; manter), "a Strike Hawk", "o Cerberus".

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

---

## 4. Linha do tempo da história principal (resumo)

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

## 5. Personagens e vozes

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

## 6. Erros recorrentes (alvo da revisão)

Encontrados por amostragem nas traduções existentes:

1. **Termo inconsistente**: frame → quadro/moldura/chassi; Forsaken → Abandonados/Renegados; Science Council → 3 formas; Hetero-Creature → 3 formas. Seguir o glossário.
2. **Concordância**: "Bianca podiam", "os Vírus Punishing", "dos Rede de Ascensão", "Desejos fraturou".
3. **Sentido errado**: "Have you guys gone head-to-head with the Ascendants?" → "Já se deram bem com os ascendentes?" (correto: "Já enfrentaram os Ascendentes?"); "body-bending" → "dobrador de corpo"; "No sign of the Corrupted or Red Tide" → "Nenhum sinal da Maré Corrupta ou Vermelha"; "Sagemachina" → "Sátima"; "MIND BEACON" → "MÍNIMAS BEM-VINDO".
4. **Tradução literal/robótica**: "Linhas e filas de Constructos", "seus Dispositivo Inver", "Uniframe A habilidade não atende…".
5. **Frases cortadas ou com sentido perdido**: "Pode olhar para mim" (look it over for me = "dar uma olhada para mim").
6. **Marcação alterada**: espaços inseridos dentro de `<size>`/`<color>`.
7. **Gênero do Commandant** fixado no masculino ("mais tolo do que…").
8. **Outros já corrigidos em massa** (atenção ao traduzir): "Corrupted" deixado em inglês (~600) ou como "Corruptos"; "criaturas heterossexuais"/"criaturas hétero-…" por Heterocriaturas; "Sinalizador Mental"/"Beacon Mind" por Farol Mental; "Polifágico" por Polífago; "Tide Vermelho"/"Marinho Vermelho" por Maré Vermelha; "Forsaken" em inglês; M.I.N.D. no masculino (~1.450, agora "a M.I.N.D."); espaços em símbolos ("> > > >", "< NOME >", "( 65% )", "SDC- 39"); texto repetido em loop ("vermelho vermelho vermelho", "bip, bip, bip…").
9. **Rubricas omitidas**: há falas com as rubricas cortadas entre parênteses ("(Steps forward) Good night." → "Boa noite."). Não é erro grave, mas ao revisar à mão vale recolocá-las.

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
- Termos de interface já usados no jogo: apêndice A. Os do glossário (seção 2) têm prioridade.

---

## 8. Onde consultar contexto

Quando uma fala for ambígua (gênero de quem fala, a quem se refere "frame", se é nome próprio etc.), use estas fontes antes de decidir.

### 8.1 Dentro deste projeto (fonte principal: o próprio texto do jogo)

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

### 8.2 Fontes externas (feitas por fãs; em conflito, vale o texto do jogo)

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

As seções 3 a 5 deste guia já resumem o que foi coletado dessas fontes. Consulte-as primeiro.

---

## 9. Fluxo de trabalho: tradução por lotes

Antes de começar, leia as seções 1 (regras), 2 (glossário), 5 (vozes) e 7 (interface).

**Ambiente**

- Python 3.14 do venv da raiz (veja `../AGENTS.md`, seção Python), com `PYTHONIOENCODING=utf-8`; rode tudo a partir de `PGR/`.
- Não rode o jogo, não leia a memória dele e não use serviços externos de tradução.
- Só crie ou edite os `traducao/lotes/L####_pt.json` dos seus lotes. Não edite `textos/` à mão enquanto houver lotes abertos.
- Não crie scripts nem listas no repositório: `lotes.py` (`novo`, `revisar`, `ver`, `importar`) e `qa.py` cobrem o fluxo (`../AGENTS.md`, "use as ferramentas").
- Grave o `_pt.json` com a ferramenta de escrita de arquivos, nunca pelo terminal (argumento, pipe, `echo`): o PowerShell troca acentos por `?`. O `importar` recusa lotes com texto corrompido.

**Passos** (repita até cobrir sua parte)

1. Tire um lote de pendências da pasta que lhe foi dada: `python extrator/lotes.py novo 120 itens/`.
   - A saída traz o nome do lote (`L0001`), `#glossário` (termos presentes), `## arquivo | tabela` e linhas `id|quem fala ou coluna|EN`.
   - O que a memória de tradução já resolve não aparece (fica gravado no próprio lote).
2. Traduza **todas** as linhas listadas e grave `traducao/lotes/L0001_pt.json` com o objeto `{"id": "tradução", ...}` (JSON válido; o `\n` literal do jogo vira `\\n`).
3. QA do lote: `python extrator/qa.py --lote L0001`. Grava `traducao/qa.json` e imprime contagens; leia só as linhas sinalizadas e corrija o que for erro de verdade.
4. Importe: `python extrator/lotes.py importar L0001`.
5. Repita. `python extrator/lotes.py resumo` mostra quanto falta em cada pasta.
6. Ao terminar a sessão, `python extrator/lotes.py estado` atualiza o `STATUS.md` e o bloco "Progresso" do `ROADMAP.md`.

Marcas: o PT leva as mesmas marcas do EN, em volta dos termos equivalentes. Não acrescente marcas vazias nem soltas depois do ponto final para igualar a contagem (o QA acusa `marcas:enchimento`); reestruture a frase.

Para corrigir textos já traduzidos: `python extrator/qa.py`, depois `python extrator/lotes.py revisar 100 --qa <tipo>` (ex.: `acento`, `misto`) ou `revisar 100 <prefixo> --busca REGEX` (para acentos, acrescente `--sugerir`). O lote mostra o EN e o PT atual; grave no `_pt.json` só os ids que mudam e siga os passos 3 e 4. Para só consultar: `python extrator/lotes.py ver <prefixo> --busca REGEX`.

Use um modelo forte para falas da história e um menor para erros, rótulos e itens.

**Relatório final**, em poucas linhas: lotes feitos; quantos itens você traduziu e quantos a memória resolveu; problemas que não conseguiu resolver.

---

## 10. Revisão por contexto da história

Revisa falas já traduzidas, um capítulo por vez, na ordem da história. Antes, leia as seções 1, 2 e 5 e os resumos dos capítulos anteriores em `contexto/resumos/`. Só crie arquivos em `contexto/por_linha/` para os capítulos que lhe foram dados.

**Passos**

1. Capítulos com itens: `python extrator/revisar.py capitulos "historia/01"` (`[x]` = já revisado).
2. Liste um capítulo: `python extrator/revisar.py capitulo "historia/01 Historia principal/002 01 Graffiti Art.json"`.
   - A saída vem agrupada por cena (`## cena — nome da fase`), na ordem da história. As linhas `·` são as falas vizinhas, só para contexto: `id|quem fala|EN || PT`.
   - As linhas `>` são os itens a decidir: `id|coluna|quem fala|EN || PT «tipo: nota»`.
   - `«sugestão: …»` é uma correção já proposta por outro agente e ainda não revisada: aceite, ajuste ou descarte.
   - No fim, `#gêneros` traz o gênero de cada falante (F/M). Para ler a cena inteira, abra o arquivo do capítulo em `textos/historia/`.
3. Leia o capítulo inteiro (não só os itens) e grave `contexto/resumos/<grupo>/<capítulo>.md` com o enredo por fase, uma tabela de personagens (gênero, papel, voz) e notas de tradução, no formato dos resumos existentes.
4. Para cada item `>`, decida se o PT está errado **no contexto**; se estiver, escreva o PT corrigido inteiro. Erros claros nas linhas `·` também podem ser corrigidos (gênero, sujeito trocado, frase sem sentido, nome traduzido por engano, como "Nameless Sage" → "Salvamento Inominável"), na coluna mostrada (`Params[2]` para falas). Corrija também o que a leitura revelar e a varredura não pegou. Não reescreva por gosto.
5. Grave as correções em `contexto/por_linha/<mesmo caminho do capítulo>`:
   ```json
   {"moviehd01601ba": {"36": {"Params[2]": "O que está fazendo dormindo aqui, Comandante? Muito cansaço, imagino?"}}}
   ```
   Grave o arquivo mesmo sem correções (`{}`): ele marca o capítulo como revisado.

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

## Apêndice A. Glossário de interface

Termos de interface já usados no jogo, com o número de ocorrências quando o levantamento foi feito. Use as mesmas formas; os termos da seção 2 têm prioridade. "(manter)" = fica em inglês.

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
| Signature Move | Movimento de Assinatura | 28 |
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
| Corrupted Battlefront | Frente de batalha corrompida | 11 |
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
