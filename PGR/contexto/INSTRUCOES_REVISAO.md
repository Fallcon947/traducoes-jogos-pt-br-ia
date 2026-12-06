# Instruções para agentes: revisão por contexto da história

Projeto: tradução PT-BR de Punishing: Gray Raven (pasta `PGR/` do repositório). Responda em português do Brasil.

## Antes de começar

Leia em `GUIA_TRADUCAO.md`: seção 1 (regras), 2 (glossário) e 5 (vozes dos personagens).

## Ambiente

- Python: o 3.14 do projeto (venv da raiz; veja `../AGENTS.md`, seção Python), com `PYTHONIOENCODING=utf-8`, rodando a partir da raiz do projeto.
- Não rode o jogo e não use serviços externos de tradução.
- Só crie arquivos em `contexto/por_linha/` para os capítulos que lhe foram dados. Não mexa em outros arquivos.

## Fluxo (um capítulo por vez, na ordem da história)

1. Veja os capítulos com itens: `python extrator/revisar.py capitulos "historia/01"` (`[x]` = já revisado).
2. Liste um capítulo: `python extrator/revisar.py capitulo "historia/01 Historia principal/002 01 Graffiti Art.json"`.
   - A saída vem agrupada por cena (`## cena — nome da fase`), na ordem da história. As linhas `·` são as falas vizinhas, só para contexto: `id|quem fala|EN || PT`.
   - As linhas `>` são os itens a decidir: `id|coluna|quem fala|EN || PT «tipo: nota»`.
   - `«sugestão: …»` é uma correção já proposta por outro agente e ainda não revisada: aceite, ajuste ou descarte.
   - No fim, `#gêneros` traz o gênero de cada falante (F/M).
   - Para ler a cena inteira, abra o arquivo do capítulo em `textos/historia/`.
3. Para cada item `>`, decida se o PT está errado **no contexto**. Se estiver, escreva o PT corrigido inteiro.
4. **Erros claros nas linhas `·`** também podem ser corrigidos: gênero, sujeito trocado, frase sem sentido, nome traduzido por engano (ex.: "Nameless Sage" virou "Salvamento Inominável"). Use a coluna mostrada (`Params[2]` para falas). Não reescreva por gosto: só corrija erros reais.
5. Grave as correções em `contexto/por_linha/<mesmo caminho do capítulo>` (ex.: `contexto/por_linha/historia/01 Historia principal/002 01 Graffiti Art.json`), no formato:
   ```json
   {"moviehd01601ba": {"36": {"Params[2]": "O que está fazendo dormindo aqui, Comandante? Muito cansaço, imagino?"}}}
   ```
   Grave o arquivo mesmo sem correções (`{}`): ele marca o capítulo como revisado. O JSON precisa ser válido.
6. Siga para o próximo capítulo da sua faixa.

## Como decidir (por tipo)

- **comandante** (escolha do jogador ou fala de 【kuroname】 com gênero em 1ª pessoa) e **comandante_ouvinte** (adjetivo com gênero dirigido ao Comandante): o Comandante tem **gênero neutro**. Reescreva sem gênero:
  - "Obrigado" → "Agradeço", "Valeu" (tom informal) ou reestruture ("Fico grata/o" também não serve);
  - "Estou preocupado com você" → "Fiquei com medo por você" / "Você me preocupa";
  - "Está ferido?" → "Você se machucou?";
  - "Está cansado?" → "Precisa descansar?" / "Bateu o cansaço?";
  - "Estou pronto" → "Tudo pronto" / "Vamos lá".
  Se o adjetivo se refere a outra pessoa (não ao Comandante), está certo: não mude.
- **genero_falante**: a palavra com gênero se refere **a quem fala**? Então concorde com o gênero de quem fala (F → "obrigada", "sozinha", "eu mesma"). Se ela se refere a quem ouve ou a um terceiro, confira quem é:
  - se for o Comandante, aplique a regra neutra;
  - se for outro personagem, concorde com o gênero dele;
  - se estiver certo, deixe como está.
- **genero_terceiro**: concorde o adjetivo com o gênero do personagem citado. Se o adjetivo se refere a outra coisa ("a voz de Asimov parece abafada"), está certo.
- **tu**: use "você" (padrão do projeto), salvo fala arcaica intencional (ex.: tom bíblico, ritual).
- **frame_ela**: "frame" é masculino; o pronome que se refere ao frame deve ser "ele/dele" (ou reestruture). Se "ela" se refere a uma personagem, está certo.

## Regras gerais

- Preserve exatamente as tags e os placeholders (`<color=…>`, `{0}`, `【kuroname】`, `\n`). Dentro do JSON, `\n` literal do jogo vira `\\n`.
- Mantenha o tom do personagem (seção 5 do guia) e o glossário.
- Nomes próprios ficam em inglês.

## Depois da revisão

**Resumo do capítulo:** antes de corrigir, leia o capítulo inteiro (não só os itens) e grave `contexto/resumos/<grupo>/<capítulo>.md` com o enredo por fase, uma tabela de personagens (gênero, papel, voz) e notas de tradução, no formato dos resumos já existentes. Antes de começar um bloco, leia os resumos dos capítulos anteriores. Corrija também o que a leitura revelar e a varredura não pegou (Comandante com gênero na narração, termos fora do glossário).

Quem coordena confere o arquivo e o leva para `textos/` com `python extrator/lotes.py importar-por-linha "contexto/por_linha/<capítulo>"`. Antes, rode `python extrator/varredura.py` para atualizar a lista de itens. Depois de importar o bloco, rode `python extrator/qa.py "historia/<grupo>/"` e corrija o que o QA apontar nas falas alteradas (tags, placeholders, glossário).

## Relatório final

Em poucas linhas: capítulos cobertos, quantas correções gravou (itens sinalizados e extras) e padrões recorrentes que valeria corrigir de forma automática.
