# Guia de tradução PT-BR — Chaos Zero Nightmare

Referência para traduzir e revisar os textos do CZN (história, cenas, interface e tabelas).
Formato dos textos, extração e montagem do pacote: `AGENTS.md`. Ferramentas: seção 8.

> Glossário aprovado e tom definido pelo usuário em 06/12/2026 (seção 9).

---

## 1. Regras gerais

1. **Preservar as marcações exatamente** (seção 3). O QA sinaliza e o montador recusa o texto que perder,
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
   (veja a coluna "quem fala" no lote e a seção 5). Para o protagonista, use formas neutras ("valeu",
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

O glossário fica em `ChaosZeroNightmare/glossario.json` (formato comum, `common/glossario.py`). Cada termo
tem `termo`, `traducao`, `categoria`, `genero`, `notas` e `status`:

- `status: "proposta"`: tradução sugerida a partir da frequência no jogo, ainda não aprovada pelo usuário;
  troque para `"aprovado"` ao confirmar (ou corrija a tradução);
- `traduzir: false`: nome próprio mantido em inglês;
- `maiusculas: true`: só casa com a grafia exata (para palavras comuns que também são termos, como
  "Order", "Void", "Story", "Health").

O lote mostra, na linha `#glossário`, os termos presentes nos textos dele. O QA sinaliza o texto em que o
termo do EN não aparece com a tradução padronizada no PT.

Principais termos (lista completa no JSON; os confirmados no jogo vieram do teste C):

| Inglês | PT-BR | Observação |
|---|---|---|
| Captain | Comandante | protagonista, gênero neutro |
| Chaos | Caos | confirmado no teste C |
| Combatant | Combatente | confirmado no teste C |
| Rescue | Resgate | gacha; confirmado no teste C |
| Ark City | Cidade Ark | confirmado no teste C |
| Story / Simulation | História / Simulação | confirmados no teste C |
| Partner | Parceiro | |
| Epiphany | Epifania | |
| Save Data | Dados Salvos | mecânica do deck |
| Distortion / Nebula | Distorção / Nebulosa | |
| Instinct, Passion, Justice, Order, Void | Instinto, Paixão, Justiça, Ordem, Vazio | atributos |
| Attack Card / Skill Card | Carta de Ataque / Carta de Habilidade | |
| Exhaust / Retain / Unique | Exaurir / Reter / Única | palavras-chave de carta |
| Draw / Discard | Comprar / Descartar | |
| Shield / Health | Escudo / Vida | |

---

## 3. Marcações

| Marcação | Exemplo | Regra |
|---|---|---|
| Cor e estilo | `<color_orange>30</>`, `<#AFF04F>…</>`, `<u>…</u>`, `<i>`, `<cc>` | manter a abertura, o conteúdo marcado e o fechamento `</>`; traduza o texto de dentro |
| Quebra de linha | `<br>` | manter a quantidade; pode mudar de posição para a frase fluir |
| Efeitos | `<$shake>…</$shake>`, `<$wave>…</$wave>` | manter |
| Variáveis | `{0}`, `{1}`, `{id}`, `{cal}…{/}`, `{닉네임}` | manter exatamente, inclusive o `{닉네임}` em coreano (nome do jogador) |
| Aspas codificadas | `#sq#`, `#dq#`, `#tv#` | manter (são aspas e símbolos que o jogo troca) |
| Contadores | `#bind_count#`, `#bind_max_count#` | manter |
| Palavras-chave de carta | `$Shield$`, `$Draw$`, `$Exhaust$`, `$activate$`, `$X$` (415 tipos) | **não traduzir o que está entre `$`**: o jogo troca pela palavra-chave da tabela; traduza só o texto em volta |
| Códigos curtos | `[c]`, `[fc]`, `[/]` | manter |
| Termos entre colchetes | `[Basic Card Upgrade]`, `[Goal]` | traduzir o texto (não é marcação) e seguir o glossário |

Termos sublinhados (`<u>Dirge Bullet</u>`) são nomes de cartas e efeitos: traduza do mesmo jeito em todo o
jogo. Quando o nome aparecer no glossário, siga o glossário.

---

## 4. Tamanho e espaço

- **`text.db` (interface, tabelas, cenas)**: o arquivo não pode crescer. A tradução usa a folga dos textos
  legados (~917 KB). O QA mostra quanto do espaço o PT já usa; acima de 100%, é preciso encurtar textos.
  Em botões e menus (`interface/ui_*`), prefira formas curtas: o QA sinaliza PT com mais de 1,6x os bytes do EN.
- **História (`story.db`)**: há folga de sobra (os outros idiomas das falas traduzidas são esvaziados).
  Traduza com naturalidade, sem cortar conteúdo.
- Acentos ocupam 2 bytes cada; isso já entra na conta do QA.

---

## 5. Personagens e vozes

Quem mais fala na história e nas cenas (coluna "quem fala" dos textos): Renoa, Arabella, Rossweisse, Dahlia,
Rei, Hilde, Olga, Heidemarie, Tenebria, Tiphera, Blazebell, Yuki, Mika, Beryl, Narja, Elaine, Luke, Owen, Fei,
Nine, Sereniel, Orlea, Anika, Tressa, Rita, Lucas, Chizuru, Adelheid, Amir, Haru, Diana, Khalipe, Veronica,
Luche, Judas e Hugo.

A voz de cada um (formal, gírias, tiques verbais) deve ser anotada aqui conforme a tradução avançar: ao
traduzir a primeira cena importante de um personagem, registre uma linha com o jeito de falar escolhido,
para os lotes seguintes manterem a mesma voz.

| Personagem | Gênero | Voz (a preencher) |
|---|---|---|
| Protagonista (Comandante) | neutro | falas e escolhas sem marcar gênero |
| Renoa | | |
| Arabella | | |
| Rossweisse | | |

---

## 6. Interface

- Botões e títulos curtos: infinitivo ou substantivo ("Confirm" → "Confirmar", "Settings" → "Configurações").
- Mesma tradução para a mesma palavra em toda a interface (a memória dos lotes repete o PT de textos EN
  idênticos já traduzidos).
- "TAP TO START" é imagem, não texto: não muda pela tradução.
- Mensagens de erro (`interface/erros.json`) claras e diretas.

---

## 7. Onde consultar contexto

- **Quem fala**: terceira coluna das linhas de `textos/historia/` e `textos/cenas/` (também no lote).
- **Cena inteira**: abra o arquivo em `textos/historia/` (falas na ordem da cena) ou `textos/cenas/`.
- **Fala anterior**: o lote mostra «antes: …» nas falas curtas.
- Rótulos especiais de quem fala: `[capítulo]`, `[local]`, `[resumo]`, `[botão]`, `[fim]`, "Narração",
  "(escolha)" = opção do jogador, "(pensamento)" = monólogo interno. Nomes não resolvidos aparecem em coreano
  entre aspas.
- Em conflito com fontes externas, vale o texto do jogo.

---

## 8. Fluxo de trabalho

Comandos a partir de `ChaosZeroNightmare/`, com o Python do projeto (`python`, 3.14):

1. `python extrator/lotes.py resumo`: traduzidos e pendentes por pasta (`--arquivos` detalha por arquivo).
2. `python extrator/lotes.py novo 300 [prefixo]`: próximo lote. Sem prefixo, segue a prioridade:
   interface (`ui_*` primeiro), história principal, outras histórias, cenas, tabelas.
   Traduza para `traducao/lotes/L0001_pt.json` = `{id: PT}`, gravado com a ferramenta de escrita de arquivos
   (nunca pelo terminal: o PowerShell troca acentos por `?`).
3. `python extrator/qa.py --lote L0001`: revise o que for sinalizado (`traducao/qa.json`).
4. `python extrator/lotes.py importar L0001`: grava o PT em `textos/`. Recusa o lote se algum PT vier corrompido.
5. `python extrator/qa.py`: auditoria geral, espaço do `text.db`, formato de `textos/` e arquivos soltos.
6. `python extrator/lotes.py estado`: regrava `STATUS.md` (mapa por arquivo, ✅ 🔄 ⬜ e %) e o bloco
   "Progresso" do `ROADMAP.md`. Rode ao fim de cada sessão de lotes.
7. `python extrator/montar.py "<pasta do jogo>"`: gera o pacote; atualize o SHA no launcher e recompile.

Para corrigir o que já foi traduzido:

- `python extrator/lotes.py revisar 100 --qa misto` (ou `acento`, `cifrao`, `glossario`...): lote com o EN e o PT
  atual dos textos sinalizados no último `qa.py`. Grave no `_pt.json` só os ids que mudam e importe.
- `python extrator/lotes.py revisar 50 interface/ --busca "Agentee"` ou `--chaves k1,k2`: o mesmo, por busca ou chave.
- `python extrator/lotes.py ver interface/friendship --traduzidos`: só consulta (contexto, termos, uma área).

Não crie scripts nem listas nesta pasta para traduzir, consultar ou corrigir: os comandos acima cobrem o fluxo
(veja `../AGENTS.md`, "use as ferramentas"). Não grave em `textos/` por fora do `lotes.py`; uma correção pontual
pode ser feita editando a linha com a ferramenta de edição de arquivos.

Nunca mande textos para serviços externos de tradução.

---

## 9. Decisões do usuário (06/12/2026)

1. **Glossário aprovado** (135 termos, todos `aprovado`). Escolhas discutidas: Captain → **Comandante**;
   Save Data → **Dados Salvos**; Sortie → **Incursão**; Counseling → **Aconselhamento**; Epiphany →
   **Epifania**; palavras-chave de carta → **Exaurir** (Pilha de Exaustão), **Reter**, **Única**, **Pressa**,
   **Amarra**. Mudanças futuras: edite `glossario.json` e registre aqui.
2. **Tom misto**: neutro na narração e na interface ("estou", "para"); nas falas, coloquial moderado conforme a
   personagem ("tô", "pra", "né" para quem fala solto; formal para militares e nobres). Registre a voz de cada
   personagem na seção 5.
