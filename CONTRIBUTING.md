# Como contribuir com a tradução usando agentes de IA

Este projeto traduz jogos para o português do Brasil com agentes de IA que rodam no seu computador, como Claude Code, Codex CLI e Gemini CLI. O agente lê as instruções do repositório e tira lotes de textos pendentes. Depois traduz seguindo o glossário e o guia de estilo, confere com o QA e grava o resultado em `textos/`. Você revisa e manda um pull request.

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

Dê ao branch um nome que diga o jogo e a área. **Todo o trabalho entra por pull request**: nunca commite na `main` nem envie (`git push`) para ela. A `main` publica direto para os jogadores (o launcher lê o catálogo dela), e só quem mantém o projeto mexe nela.

Os scripts de lotes e de QA só usam a biblioteca padrão do Python. As dependências do `requirements.txt` (`UnityPy` e outras) e as chaves do `.env` servem só para extrair textos e montar pacotes, e você não vai precisar delas.

Ao imprimir textos do jogo no terminal, defina `PYTHONIOENCODING=utf-8`.

## 3. Escolher uma área

Para dois colaboradores não traduzirem o mesmo trecho, **abra uma issue antes** dizendo o jogo e a área (por exemplo: "PGR: `itens/`" ou "CZN: `historia/story_main_part2`"). Veja quanto falta em cada área:

| Jogo | Pasta | Comando (dentro da pasta do jogo) |
|---|---|---|
| Punishing: Gray Raven | `PGR/` | `python extrator/lotes.py resumo` |
| Chaos Zero Nightmare | `ChaosZeroNightmare/` | `python extrator/lotes.py resumo` |

Cada jogo tem o seu guia, e o agente deve lê-lo antes de traduzir:

- PGR: `PGR/TRANSLATION_GUIDE.md` (regras, glossário, fluxo dos lotes na seção 10 e glossário de interface no apêndice A);
- CZN: `ChaosZeroNightmare/TRANSLATION_GUIDE.md` (fluxo na seção 10) e `ChaosZeroNightmare/glossario.json`.

## 4. O fluxo de um lote

Tudo roda **dentro da pasta do jogo**, com o Python 3.14 (`python`). Os exemplos são do PGR; no CZN os comandos são os mesmos.

1. **Tirar um lote:** `python extrator/lotes.py novo 120 itens/`.
   - O script grava `traducao/lotes/L0001.json`.
   - Ele lista só o que a memória de tradução não resolveu, com os termos do glossário presentes e, nas falas curtas da história, a fala anterior.
2. **Traduzir:** o agente grava `traducao/lotes/L0001_pt.json` no formato `{"id": "tradução", ...}`, com todas as linhas do lote. O arquivo é gravado pela ferramenta de escrita de arquivos do agente, nunca por comando no terminal (argumento, pipe, `echo`): no Windows, o terminal troca os acentos por `?`.
3. **Conferir:** `python extrator/qa.py --lote L0001`. O QA aponta marcações diferentes do inglês, termos fora do glossário, gênero do Comandante, textos que ficaram em inglês ou com inglês misturado, acentos corrompidos e tamanho. Corrija o que for erro de verdade.
4. **Importar:** `python extrator/lotes.py importar L0001`. O PT vai para `textos/` (só onde o inglês ainda confere) e o lote é apagado. Se algum texto vier corrompido, nada é importado: corrija o `_pt.json` e importe de novo.
5. Repita até cobrir a área combinada.
6. **Atualizar o mapa:** `python extrator/lotes.py estado`. Regrava o `STATUS.md` do jogo (o que falta, arquivo por arquivo) e o bloco "Progresso" do `ROADMAP.md`. Inclua os dois no pull request.

Para **corrigir** o que já foi traduzido, use o mesmo fluxo com um lote de revisão: `python extrator/lotes.py revisar 100 --qa misto` (textos sinalizados pelo último `qa.py`) ou `revisar 100 <prefixo> --busca REGEX`. Para acentos corrompidos, acrescente `--sugerir`: o script já preenche o `_pt.json` com o que conseguiu resolver. Cada item vem com o EN e o PT atual; o `_pt.json` leva só os ids que mudam. Para só consultar textos, use `python extrator/lotes.py ver <prefixo> --busca REGEX`.

**Não crie scripts nem listas** (`.py`, `.txt`, dumps) no repositório para traduzir, consultar ou corrigir: os comandos acima cobrem o fluxo. Se faltar alguma função, abra uma issue propondo a mudança no `lotes.py` ou no `qa.py`. O `qa.py` completo avisa de arquivos soltos na pasta do jogo.

### Revisão de contexto (só PGR)

Além de traduzir pendências, dá para revisar falas já traduzidas capítulo a capítulo, de olho em gênero, sujeito trocado e nomes traduzidos por engano. O passo a passo está na seção 11 do `PGR/TRANSLATION_GUIDE.md`.

As correções vão para `PGR/contexto/por_linha/` e entram com `python extrator/lotes.py importar-por-linha <arquivo>`.

## 5. Exemplos de pedido ao agente

Abra o agente na raiz do repositório e peça, por exemplo:

> Leia o `PGR/TRANSLATION_GUIDE.md`. Traduza as pendências de `itens/` em lotes de 120, seguindo o fluxo da seção 10: tire o lote, traduza, rode o QA, corrija o que for sinalizado e importe. Pare quando `lotes.py resumo` mostrar `itens/` sem pendências. No fim, rode `lotes.py estado`, commite no branch `traducao/pgr-itens` e abra um pull request para a `main`, sem commitar nem enviar nada para a `main`.

> Leia o `ChaosZeroNightmare/TRANSLATION_GUIDE.md`. Traduza `historia/story_main_part2` em lotes de 200 com `python extrator/lotes.py`, mantendo a voz dos personagens descrita no guia. Rode o QA de cada lote antes de importar.

> Leia a seção 11 do `PGR/TRANSLATION_GUIDE.md` e revise os capítulos 13 e 14 da história principal, gravando as correções em `contexto/por_linha/`.

Dicas:

- **Lotes de 100 a 300 linhas** funcionam bem. Lotes grandes demais fazem o agente pular linhas ou perder o estilo.
- **Peça uma área de cada vez** e confira o resultado antes de pedir a próxima.
- **Leia uma amostra** do que foi importado (`git diff textos/`). Os agentes erram com mais frequência em gênero, tom dos personagens e nomes próprios, que ficam em inglês: personagens, frames, lugares e eventos.

## 6. Mandar o pull request

1. Confira o branch: `git branch --show-current` tem de mostrar o seu (ex.: `traducao/pgr-itens`), nunca `main`. Se você commitou na `main` por engano, leve o commit para um branch novo antes de enviar (`git switch -c traducao/<area>`, depois `git branch -f main origin/main`).
2. Confira se não sobrou lote aberto (`traducao/lotes/`, fora do git) nem arquivo solto (`git status`).
3. Coloque no commit só:
   - `textos/` (e, na revisão de contexto, `contexto/por_linha/`);
   - os arquivos que o `lotes.py estado` regrava: `STATUS.md`, `ROADMAP.md`, os `README.md` e a seção 2 do `TRANSLATION_GUIDE.md`.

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

5. O GitHub roda a verificação do PR sozinho (testes e textos: EN intacto, formato, acentos, `STATUS.md`). Se ela ficar vermelha, abra o resumo da verificação no PR, corrija no mesmo branch e envie de novo. Os avisos do QA aparecem no mesmo resumo e não bloqueiam.

6. Para corrigir o que o revisor pedir, commite no mesmo branch e envie de novo: o PR se atualiza sozinho.

O PR é revisado por amostragem. Depois que ele entra, quem mantém o projeto monta o pacote, testa no jogo e publica a versão nova pelo launcher.

**Para o agente:** ao terminar, ele faz o commit no branch e abre o PR, e não faz merge nem envia nada para a `main`. Diga isso no pedido se o agente costuma commitar sozinho (veja os exemplos da seção 5).

## 7. Regras que valem para todos

- **Não rode o jogo para testar nem leia a memória dele.** O PGR usa o anti-cheat ACE e o CZN tem proteção própria. Os testes no jogo ficam com quem mantém o projeto.
- **Não instale nem execute ferramentas de terceiros** para extrair ou modificar os arquivos dos jogos.
- **Não ponha no repositório** arquivos do jogo, chaves, caminhos da sua máquina, nomes ou e-mails.
- **Não edite `textos/` à mão** com lotes abertos: o `importar` confere o inglês e pode recusar o que mudou.
- **Nada vai direto para a `main`:** trabalhe num branch e mande um pull request (seção 6). A `main` é protegida no GitHub, e o `lotes.py importar` recusa gravar nela.
- **Comece cada trabalho novo de um branch novo,** criado da `main` atualizada (`git fetch origin` e `git switch -c traducao/<jogo>-<area> origin/main`). Um branch que já entrou na `main` não serve para o próximo PR: os lotes avisam quando o branch está atrás da `origin/main`.
- **Respeite as decisões dos guias** (glossário, nomes em inglês, Comandante com gênero neutro), mesmo que você prefira outra forma. Para propor uma mudança de padrão, abra uma issue.

Dúvidas e sugestões: abra uma issue no repositório.
