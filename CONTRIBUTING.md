# Como contribuir com a tradução usando agentes de IA

Este projeto traduz jogos para o português do Brasil com agentes de IA que rodam no seu computador, como Claude Code, Codex CLI e Gemini CLI. Para começar rápido: escolha uma área (seção 3), abra uma issue e cole no agente o modelo de pedido da seção 5. O agente lê as instruções do repositório e tira lotes de textos pendentes. Depois traduz seguindo o glossário e o guia de estilo, confere com o QA e grava o resultado em `textos/`. Você revisa e manda um pull request.

Você **não precisa** ter o jogo instalado, nem das chaves de cifra, nem compilar o launcher. A montagem dos pacotes e os releases ficam com quem mantém o projeto.

## 1. O que você precisa

- Git e uma conta no GitHub.
- Python 3.14, o mesmo para todos os jogos. Para traduzir lotes não há dependências extras; o `requirements.txt` só é preciso para extrair textos e montar pacotes.
- Um agente de IA de linha de comando que leia arquivos e rode comandos na pasta do projeto. Ele encontra as instruções sozinho:
  - `AGENTS.md`, lido pela maioria dos agentes;
  - `CLAUDE.md`, lido pelo Claude Code.

Não use serviços de tradução automática (Google Tradutor, DeepL, APIs de tradução etc.). O texto tem de ser traduzido pelo agente, com o glossário e o contexto do projeto. Tradutores automáticos ignoram tudo isso e quebram as marcações do jogo.

## 2. Preparar o repositório

Clone o repositório principal (não é preciso fazer fork) e crie um branch para o seu trabalho:

```powershell
git clone https://github.com/Fallcon947/traducoes-jogos-pt-br-ia.git
```

```powershell
cd traducoes-jogos-pt-br-ia
```

```powershell
git switch -c traducao/pgr-itens
```

Se você já tem o repositório clonado, comece cada trabalho novo da `main` atualizada: `git fetch origin` e `git switch -c traducao/<jogo>-<area> origin/main`.

Dê ao branch um nome que diga o jogo e a área. **Todo o trabalho entra por pull request**: nunca commite na `main` nem envie (`git push`) para ela. A `main` publica direto para os jogadores (o launcher lê o catálogo dela), e só quem mantém o projeto mexe nela.

Os scripts de lotes e de QA só usam a biblioteca padrão do Python. As dependências do `requirements.txt` (`UnityPy` e outras) e as chaves do `.env` servem só para extrair textos e montar pacotes, e você não vai precisar delas.

Ao imprimir textos do jogo no terminal, defina `PYTHONIOENCODING=utf-8`.

## 3. Escolher uma área

O `ROADMAP.md` de cada jogo diz o que falta e em que ordem. As partes são as mesmas nos dois jogos:

- **Progresso**, no topo: a % de cada área;
- **as etapas**, em ordem de prioridade: cada uma traz os caminhos de `textos/` que cobre, a % já traduzida, o consumo estimado de tokens ([pouco] a [muito alto]) e as observações para quem traduz;
- **Mapa por arquivo**, no fim: os arquivos com pendências de cada área (no PGR, também as tabelas), os maiores primeiro.

| Jogo | Roadmap | Mapa do que falta |
|---|---|---|
| Punishing: Gray Raven | [`PGR/ROADMAP.md`](PGR/ROADMAP.md) | [mapa por arquivo e por tabela](PGR/ROADMAP.md#mapa-por-arquivo) |
| Chaos Zero Nightmare | [`ChaosZeroNightmare/ROADMAP.md`](ChaosZeroNightmare/ROADMAP.md) | [mapa por arquivo](ChaosZeroNightmare/ROADMAP.md#mapa-por-arquivo) |

Escolha uma etapa com ⬜ ou 🔄 e, no mapa, os arquivos dela. O caminho de cada arquivo (ex.: `modos/theatre5.json`) é o prefixo que vai no pedido ao agente e no `lotes.py novo`. Prefira as etapas de cima e, numa etapa **[muito alto]**, peça um arquivo ou um grupo pequeno de arquivos por vez. Na tela, `python extrator/lotes.py resumo --arquivos` (dentro da pasta do jogo) mostra o mesmo.

Para dois colaboradores não traduzirem o mesmo trecho, **abra uma issue antes** dizendo o jogo, a etapa e os arquivos (por exemplo: "PGR, etapa 4: revisão do capítulo 13" ou "CZN, etapa 4: revisão de `part2/06`").

Cada jogo tem o seu guia, e o agente deve lê-lo antes de traduzir:

- PGR: `PGR/TRANSLATION_GUIDE.md` (regras, glossário, fluxo dos lotes na seção 10 e glossário de interface no apêndice A);
- CZN: `ChaosZeroNightmare/TRANSLATION_GUIDE.md` (fluxo na seção 10) e `ChaosZeroNightmare/glossario.json`.

## 4. O fluxo de um lote

Tudo roda **dentro da pasta do jogo**, com o Python 3.14 (`python`). Os exemplos são do PGR; no CZN os comandos são os mesmos.

1. **Tirar um lote:** `python extrator/lotes.py novo 120 itens/`.
   - O script grava `traducao/lotes/L0001.json`.
   - Ele lista só o que a memória de tradução não resolveu, com os termos do glossário presentes e, nas falas curtas da história, a fala anterior. Um texto repetido no lote aparece uma vez só, com `(×N)`: o agente traduz uma vez, e o `importar` copia a tradução para as repetições. Textos só de pontuação ("...", "!?") já saem com a tradução igual ao original e não são listados.
2. **Traduzir:** o agente grava `traducao/lotes/L0001_pt.json` no formato `{"id": "tradução", ...}`, com todas as linhas do lote. O arquivo é gravado pela ferramenta de escrita de arquivos do agente, nunca por comando no terminal (argumento, pipe, `echo`): no Windows, o terminal troca os acentos por `?`.
3. **Conferir:** `python extrator/qa.py --lote L0001`. O QA aponta marcações diferentes do inglês, termos fora do glossário, gênero do Comandante, textos que ficaram em inglês ou com inglês misturado, acentos corrompidos e tamanho. Corrija o que for erro de verdade.
4. **Importar:** `python extrator/lotes.py importar L0001`. O PT vai para `textos/` (só onde o inglês ainda confere) e o lote é apagado. Se algum texto vier corrompido, nada é importado: corrija o `_pt.json` e importe de novo.
5. Repita até cobrir a área combinada.
6. **Atualizar o mapa:** `python extrator/lotes.py estado`. Regrava no `ROADMAP.md` do jogo o progresso (geral e de cada etapa) e o mapa do que falta, arquivo por arquivo. Inclua o `ROADMAP.md` e os `README.md` que ele mudar no pull request.

Para **corrigir** o que já foi traduzido, use o mesmo fluxo com um lote de revisão: `python extrator/lotes.py revisar 100 --qa misto` (textos sinalizados pelo último `qa.py`) ou `revisar 100 <prefixo> --busca REGEX`. Para acentos corrompidos, acrescente `--sugerir`: o script já preenche o `_pt.json` com o que conseguiu resolver. Cada item vem com o EN e o PT atual; o `_pt.json` leva só os ids que mudam. Para só consultar textos, use `python extrator/lotes.py ver <prefixo> --busca REGEX`.

**Não crie scripts nem listas** (`.py`, `.txt`, dumps) no repositório para traduzir, consultar ou corrigir: os comandos acima cobrem o fluxo. Se faltar alguma função, abra uma issue propondo a mudança no `lotes.py` ou no `qa.py`. O `qa.py` completo avisa de arquivos soltos na pasta do jogo.

### Revisão de contexto (só PGR)

Além de traduzir pendências, dá para revisar falas já traduzidas capítulo a capítulo, de olho em gênero, sujeito trocado e nomes traduzidos por engano. O passo a passo está na seção 11 do `PGR/TRANSLATION_GUIDE.md`.

As correções vão para `PGR/contexto/por_linha/` e entram com `python extrator/lotes.py importar-por-linha <arquivo>`.

## 5. Pedidos ao agente

Abra o agente na raiz do repositório. O agente já lê o `AGENTS.md` (ou o `CLAUDE.md`) sozinho; o pedido só precisa dizer o que fazer, onde parar e como entregar. Um bom pedido tem sempre:

1. **o jogo, a etapa do roadmap e a área**, com o prefixo de `textos/` tirado do mapa por arquivo (o mesmo da issue que você abriu);
2. **o branch**, criado a partir da `main` atualizada;
3. **o guia** a ler antes de começar;
4. **o tamanho dos lotes** e o fluxo (lote → tradução → QA → importar);
5. **quando parar** (área sem pendências, ou um número de lotes);
6. **a entrega**: `estado`, `verificar_pr.py` com `ok`, commit no branch e pull request, sem tocar na `main`;
7. **o que relatar no fim**: quantos textos, avisos do QA que ficaram, dúvidas e termos novos.

### Modelo: traduzir uma área

Troque o que está entre `< >`:

> Vamos traduzir `<prefixo, ex.: personagens/audio.json>` do `<PGR | ChaosZeroNightmare>`, da etapa `<N>` do roadmap.
>
> 1. Rode `git fetch origin` e crie o branch `traducao/<jogo>-<area>` a partir da `origin/main`. Não trabalhe na `main`.
> 2. Leia o `AGENTS.md` e o `TRANSLATION_GUIDE.md` da pasta do jogo, principalmente as regras gerais (seção 1), o glossário (seção 2), as vozes dos personagens (seção 4), as marcações (seção 5) e o fluxo dos lotes (seção 10). No `ROADMAP.md` do jogo, leia a etapa `<N>` (observações e prioridades dela) e, no "Mapa por arquivo", a área do prefixo; não precisa ler o mapa inteiro.
> 3. Dentro da pasta do jogo, traduza em lotes de `<150>`: `python extrator/lotes.py novo <150> <prefixo>`, grave o `traducao/lotes/L####_pt.json` com a sua ferramenta de escrita de arquivos (nunca pelo terminal), rode `python extrator/qa.py --lote L####`, corrija o que for erro de verdade e importe com `python extrator/lotes.py importar L####`.
> 4. Para contexto de uma fala, use `python extrator/lotes.py ver`; não crie scripts nem arquivos avulsos.
> 5. Pare quando `python extrator/lotes.py ver <prefixo> --pendentes` mostrar `# 0 texto(s)` `<ou: depois de N lotes>`.
> 6. No fim, rode `python extrator/lotes.py estado` e `python ../common/verificar_pr.py` (só siga com `ok`), commite no branch e abra o pull request para a `main` com `gh pr create --base main --fill`, preenchendo o modelo da descrição, com `Closes #<número da issue>` para ela fechar no merge. Não faça merge nem envie nada para a `main`.
> 7. Me diga quantos textos traduziu, a % da etapa depois do `estado`, os avisos do QA que deixou de propósito (e por quê), as falas em que ficou em dúvida e os termos que não estavam no glossário.

### Variações curtas

Corrigir o que o QA aponta (no mesmo branch de um trabalho seu, ou num branch novo `traducao/<jogo>-revisao-<tipo>`):

> No `<jogo>`, rode `python extrator/qa.py` e corrija os textos do tipo `<misto | acento | glossario | concordancia | variante | ordinal | europeu | hora | tags>` com `python extrator/lotes.py revisar 100 --qa <tipo>` (com `--sugerir`, se for `acento`). No `_pt.json`, grave só os ids que mudam. Siga o fluxo de entrega do modelo acima (passos 6 e 7).

Revisão por contexto (só PGR, seção 11 do guia):

> Leia a seção 11 do `PGR/TRANSLATION_GUIDE.md` e revise os capítulos `<13 e 14>` da história principal: gênero de quem fala, Comandante neutro, sujeito trocado e nomes traduzidos por engano. Grave as correções em `PGR/contexto/por_linha/`, importe com `python extrator/lotes.py importar-por-linha <arquivo>` e siga o fluxo de entrega do modelo acima.

### Modelo: propor a tradução de um jogo novo

Um jogo novo exige o jogo instalado e passa por quem mantém o projeto: **abra uma issue antes** com o nome do jogo, a plataforma (Steam, STOVE...) e a versão. O trabalho vai em etapas, cada uma num pull request, e a primeira é só pesquisa:

> Quero propor a tradução de `<nome do jogo>` (`<plataforma>`, versão `<x>`). A pasta de instalação já está no `.env` da raiz, na variável `<SIGLA>_JOGO`.
>
> Regras: leia o `AGENTS.md` da raiz ("Estrutura de cada jogo", "Como adicionar um jogo" e "Restrições"). Só leia a pasta do jogo: não altere nada nela, não rode o jogo, não leia a memória do processo e não instale nem execute ferramentas de terceiros (código de terceiros, só para leitura). Chaves e caminhos da minha máquina vão no `.env`, nunca no repositório. Trabalhe no branch `traducao/<sigla>-pesquisa`, criado a partir da `origin/main`.
>
> Etapa 1, só pesquisa (ainda sem extrator nem textos): descubra onde e como o jogo guarda os textos em inglês (formato dos arquivos, compressão ou cifra, como os textos se ligam às telas e às falas), como ler a versão instalada e o que precisaria ser regravado para trocar os textos. Use como referência o `PGR/AGENTS.md` e o `ChaosZeroNightmare/AGENTS.md` (seções "Como o jogo guarda os textos", "Estado atual" e o histórico dos testes). Crie a pasta `<Jogo>/` só com o `AGENTS.md` (seções do padrão, com o que você descobriu na de "como o jogo guarda os textos" e o que falta descobrir no "Estado atual") e o `ROADMAP.md` com as etapas, nas partes padrão ("Roadmap" no `AGENTS.md` da raiz; use o `ChaosZeroNightmare/ROADMAP.md` como modelo). Me mostre o plano antes de abrir o pull request.

As etapas seguintes saem do roadmap aprovado, uma por pull request: o extrator e `textos/` com os quatro documentos e o adaptador dos lotes (`lotes.py` e `qa.py` sobre `common/`); depois o montador do pacote e a entrada no launcher. Cada uma segue o passo a passo de "Como adicionar um jogo" no `AGENTS.md`.

### Dicas

- **Lotes de 100 a 300 linhas** funcionam bem. Lotes grandes demais fazem o agente pular linhas ou perder o estilo.
- **Peça uma área de cada vez**, na ordem das etapas do roadmap, e confira o resultado antes de pedir a próxima. Para áreas grandes, um modelo mais forte nas falas da história e um menor em interface e itens.
- **Leia uma amostra** do que foi importado (`git diff textos/`). Os agentes erram com mais frequência em gênero, tom dos personagens e nomes próprios, que ficam em inglês: personagens, frames, lugares e eventos.
- **Se o agente parar no meio**, peça para continuar do último lote: os lotes abertos aparecem no `lotes.py resumo` e não se repetem.

## 6. Mandar o pull request

1. Confira o branch: `git branch --show-current` tem de mostrar o seu (ex.: `traducao/pgr-itens`), nunca `main`. Se você commitou na `main` por engano, leve o commit para um branch novo antes de enviar (`git switch -c traducao/<area>`, depois `git branch -f main origin/main`).
2. Confira se não sobrou lote aberto (`traducao/lotes/`, fora do git) nem arquivo solto (`git status`).
3. Coloque no commit só:
   - `textos/` (e, na revisão de contexto, `contexto/por_linha/`);
   - os arquivos que o `lotes.py estado` regrava: `ROADMAP.md`, os `README.md` e a seção 2 do `TRANSLATION_GUIDE.md`.

   O `qa.json` e os lotes ficam fora do git. Antes de commitar, rode a mesma verificação que o PR roda no
   GitHub, da pasta do jogo, e só siga com `ok`:

   ```powershell
   python ../common/verificar_pr.py
   ```

4. Commite e envie o branch, e abra o PR para a `main`:

   ```powershell
   git push -u origin traducao/pgr-itens
   ```

   ```powershell
   gh pr create --base main --fill
   ```

   Sem o `gh`, abra o PR pelo link que o `git push` mostra. A descrição já vem com um modelo: diga o jogo, a área, o agente usado e quantos lotes foram feitos, e marque o que conferiu.

5. O GitHub roda a verificação do PR sozinho (testes e textos: EN intacto, formato, acentos, progresso do `ROADMAP.md`). Se ela ficar vermelha, abra o resumo da verificação no PR, corrija no mesmo branch e envie de novo. Os avisos do QA aparecem no mesmo resumo e não bloqueiam.

6. Para corrigir o que o revisor pedir, commite no mesmo branch e envie de novo: o PR se atualiza sozinho.

O PR é revisado por amostragem. Depois que ele entra, quem mantém o projeto monta o pacote, testa no jogo e publica a versão nova pelo launcher.

**Para o agente:** ao terminar, ele faz o commit no branch e abre o PR, e não faz merge nem envia nada para a `main`. O modelo de pedido da seção 5 já diz isso.

## 7. Regras que valem para todos

- **Não rode o jogo para testar nem leia a memória dele.** O PGR usa o anti-cheat ACE e o CZN tem proteção própria. Os testes no jogo ficam com quem mantém o projeto.
- **Não instale nem execute ferramentas de terceiros** para extrair ou modificar os arquivos dos jogos.
- **Não ponha no repositório** arquivos do jogo, chaves, caminhos da sua máquina, nomes ou e-mails.
- **Não edite `textos/` à mão** com lotes abertos: o `importar` confere o inglês e pode recusar o que mudou.
- **Nada vai direto para a `main`:** trabalhe num branch e mande um pull request (seção 6). A `main` é protegida no GitHub, e o `lotes.py importar` recusa gravar nela.
- **Comece cada trabalho novo de um branch novo,** criado da `main` atualizada (`git fetch origin` e `git switch -c traducao/<jogo>-<area> origin/main`). Um branch que já entrou na `main` não serve para o próximo PR: os lotes avisam quando o branch está atrás da `origin/main`.
- **Respeite as decisões dos guias** (glossário, nomes em inglês, Comandante com gênero neutro), mesmo que você prefira outra forma. Para propor uma mudança de padrão, abra uma issue.

Dúvidas e sugestões: abra uma issue no repositório.
