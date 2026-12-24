# AGENTS.md — Tradução PT-BR de Chaos Zero Nightmare (CZN)

Instruções para agentes (IA ou pessoas) que forem continuar a tradução, a revisão ou o pacote deste jogo.

Esta pasta (`ChaosZeroNightmare/`) faz parte do projeto multijogo **Traduções PT-BR** (veja `../AGENTS.md`). Todos os caminhos abaixo são relativos a ela; rode os scripts a partir dela (`python extrator/...`). O launcher fica em `../launcher/` (`--jogo czn`).

O jogo não tem português oficial. O manifest lista `lang_pt`, mas os cinco pacotes de idioma com 6,64 MB idênticos são apenas marcadores vazios. A tradução substitui o inglês: no jogo, o idioma fica em inglês.

## Idioma e escopo

- Responda e documente em **português do Brasil**. Termos técnicos, comandos e identificadores ficam no original.
- Escopo: interface, história (`story.db`), cenas e tabelas. Os textos legados (`textos/legado/`, chaves `enact@`) não se traduzem.
- Antes de traduzir ou revisar, leia **`TRANSLATION_GUIDE.md`**, na estrutura padrão (`../AGENTS.md`, "Guia de tradução"): regras (seção 1), glossário (2), cenário (3), personagens e vozes (4), marcações (5), tamanho (6), interface (7), erros recorrentes (8), onde consultar contexto (9), fluxo dos lotes (10), revisão por contexto (11) e decisões do usuário (12).

## Regras de tradução (resumo; detalhes no guia)

1. Preservar exatamente as marcações (`<...>`, `{...}`, `#xx#`, `[c]`/`[fc]`/`[/]`, `%s`, `$palavra-chave$`, em que só o texto entre `$` se traduz). O QA sinaliza e o montador recusa o texto que perder, sobrar ou alterar uma marcação.
2. **O protagonista pode ser homem ou mulher.** Captain → **Comandante**; nada de adjetivo ou particípio com gênero referido a ele, nem "(a)" ou "o/a", inclusive nas falas do próprio protagonista.
3. Concordância com quem fala (terceira coluna de `historia/` e `cenas/`).
4. Nomes próprios como no inglês (personagens, lugares, marcas, a nave Nightmare).
5. O `text.db` não pode crescer (veja "Tamanho" abaixo): prefira formas curtas na interface.

## Como o jogo guarda os textos

O jogo usa Cocos Creator / "Yuna engine", com bytecode JS em `.jbin`. Os recursos ficam em `bin/appdata/cznlive/gameres/`.

### `manifest.ssra`

Cabeçalho `SSRA`, versão 4, com o número do build. Campos do cabeçalho:

| Offset | Tipo | Campo |
|---|---|---|
| 12 | `I` | `part_count` |
| 16 | `I` | `file_count` |
| 24 | `I` | `names_off` |
| 0x30 | `Q` | `files_off` |

Tabela de partes a partir de 0x40, com 32 bytes por entrada: `<IHH` (idx, grp, _) seguido de `<QQQ` (payload_end, total, xxh64).

Registro de arquivo, 40 bytes:

| Offset | Tipo | Campo |
|---|---|---|
| +0 | 8 bytes | hash do caminho (`xxh64("text/en/text.db")`) |
| +8 | `Q` | offset |
| +16 | `<II` | comp, dec |
| +28 | `I` | offset do nome |
| +32 | `<HH` | método, grupo |

Os campos +24 e +36 são zero. Não há hash de conteúdo por arquivo.

### `chunks/*.ssrc`

- Frames zstd alinhados a 16 bytes.
- Rodapé `'SSRC'`, idx, XXH64 do payload.
- `manifest.ssra.etag` guarda o XXH64 e o tamanho do manifest (linhas 3 e 4).

### `text/en/text.db`

Fica no grupo 5, como último arquivo de `lang_en_b03_0.ssrc` (depois vêm 8 bytes zero e o rodapé).

Cifra: XOR com chave interna de 256 bytes, fora do repositório (variável `CZN_CHAVE_XOR` no `.env` da raiz, 512 dígitos hexadecimais). A fase para EN é 253 e o texto decifrado começa com `PLPcK`.

Estrutura:

- cabeçalho de 43 bytes, com `hash_count` no offset 21 (sem campo de tamanho);
- tabela de hash de 5 bytes por balde;
- entradas `<IBBIBI` (tot, flags, keylen, vallen, next_hi, next_lo) + chave + valor.

São 231.338 entradas: 115.667 com texto (valor `<chave>\0<texto>\0`), 115.669 índices `\t\t<n>` → chave (o n segue a ordem física) e os metadados `\tcols` e `\trows`. Guarda interface, tabelas, cenas e legado (~6,7 MB de texto).

### `db/*@story.db`

27 bancos com os roteiros da história. **A história principal não está no `text.db`.**

- São tabelas PLPcK: `\tcols`, `\trows`, nomes das colunas em `\t0`, `\t1`..., índices `\t\t<n>`. Cada linha é `<id da cena>\0\0<JSON>\0`.
- O JSON é a lista de falas da cena: `yuna_key` (único no banco), `text_type` (`CAPTION`, `CHOICE`, `LOCATION`, `CHAPTER`...), `talker` (quem fala, em coreano), `face`, `name` (nome provisório, em coreano) e o texto em todos os idiomas: `text` (coreano), `text_en`, `text_ja`, `text_zht`, `text_zhs`, `text_de`/`fr`/`es`/`th` e `text_pt` (quase todos vazios).
- São 77.623 falas e 3,9 MB de EN. Cada banco tem tamanho fixo, mas guarda ~4,4 MB de coreano, 5,0 MB de japonês e 7,7 MB de chinês: esvaziar os idiomas que não usamos libera espaço para o PT.
- `ssra.json_story(obj)` serializa o JSON exatamente como o original: separadores padrão, UTF-8 cru, mas U+3000, U+00A0 e U+200B escapados como `\uXXXX`.

### Outros textos por idioma (ainda não traduzidos)

Legendas `subtitle/en/*.srt`; imagens `banner/lobby/en/*.sct`, `event/en/`, `disaster/en/` e `effect/en/`; `local/collapse_text/en/`; `voice_text/en/`. **TAP TO START** é a imagem `czn_touch_to_start`, não texto.

### Fontes de letra

`font_main.ttf` e `font_lobby.ttf` têm todos os acentos do português. `font_tutorial.ttf` não tem nenhum: será preciso trocar a fonte ou evitar acentos nos tutoriais.

### Telas e quebra de linha

Cada tela escolhe como quebra a linha: por palavra ou na letra que não cabe, cortando palavras no meio ("supero / u"). O inglês sofre do mesmo jeito.

- `telas.json` diz em que tela aparece cada grupo de textos (prefixo da chave) e como ela quebra: `"quebra": "palavra"` ou `"letra"`. Para os grupos `"letra"`, o montador (`quebra.py`) põe `<br>` antes da palavra que não caberia, medindo com a `font_main.ttf` do jogo. As quebras entram só no pacote: não as escreva em `textos/`.
- **Como achar os valores:** a tela é um `wnd/<tela>.csb` (Cocos, FlatBuffers), com o nome, a letra e a largura de cada caixa; o código fica em `bin/arm64l/main.jbin` (bytecode do V8), onde os nomes continuam legíveis. No trecho de cada módulo (termina em `<módulo>.js.map`) aparecem a tela, a tabela de textos e o modo: `CHARACTER_WRAP` é por letra, `WORD_WRAP` é por palavra. `applyWrapModeForLocale` escolhe pela região do idioma.
- **Confirmado:** `narrative_snippet@desc` (registros do Caos), por letra, 900 de largura com letra 24 = 37,5 vezes o tamanho da letra. Uma captura do jogo deu entre 37,40 e 37,47.
- **A conferir com captura:** `overlay_popup_story_log` (histórico da história, caixas de 920 a 1110) cita `CHARACTER_WRAP`, e `tutorial_guide` (caixas de 440 e 550) cita os dois modos. O histórico usa os mesmos textos das falas: uma quebra feita para ele apareceria também na caixa de diálogo, então ele não entra em `telas.json`.
- Só inclua um grupo `"letra"` se os textos dele aparecem numa única tela, ou se todas têm a mesma largura.

### Tamanho

Regras confirmadas no jogo (veja "Histórico dos testes"):

- **O `text.db` precisa manter exatamente o tamanho descompactado original** (`dec`), e o volume, o tamanho original. Muda no manifest só o XXH64 do volume (e o etag). O frame recomprimido (zstd 19) é completado com um frame "skippable" (`\x50\x2a\x4d\x18` + tamanho).
- O português ocupa cerca de 15–25% mais bytes que o inglês. A folga do `text.db` vai como espaços num texto legado; se o PT não couber, os 17.549 textos legados são esvaziados (~917 KB); se ainda faltar, o montador para e diz quantos bytes.
- Nos `story.db`, o PT vai para `text_en`; ja/zht/zhs das falas traduzidas ficam vazios (~12,4 MB de folga), e cada registro é completado com espaços antes do `]` final do JSON.
- Alternativa estudada: usar o espaço de um idioma maior (ja: 24.796.992 bytes; ko 24.245.556; en 23.770.365; zht 23.104.465; os placeholders, 13.366.225). Falta conferir as fontes do japonês.

## Arquitetura do projeto

O fluxo: **`textos/`** (EN + PT de cada texto, por categoria) → **lotes** para o que falta (memória, glossário e QA) → **`montar.py`** grava o PT nos arquivos do jogo, por trechos (`payload/` + `manifest.json`) → o **launcher** instala no jogo. Depois de uma atualização do jogo, **`extrair_textos.py`** renova o EN de `textos/`.

### Pasta `ChaosZeroNightmare/`

| Caminho | Função |
|---|---|
| `traducao.json` | Versão da tradução e último build traduzido (`build 210`, lido do cabeçalho do `manifest.ssra`). `montar.py` atualiza `jogo`; o launcher compara com o build instalado (veja `../AGENTS.md`) |
| `manifest.json` | Arquivos do pacote, com `ranges` (trechos) para os volumes. Gerado por `montar.py`. O launcher só aceita o manifest com o SHA-256 fixo no código |
| `pacote.json` | Resumo gerado por `montar.py`: textos por banco, folga, volumes alterados |
| `telas.json` | Em que tela aparece cada grupo de textos e como ela quebra a linha (seção "Telas e quebra de linha") |
| `glossario.json` | Glossário (formato comum, `../common/glossario.py`): 295 termos, 136 aprovados pelo usuário e o resto em proposta. É a fonte: edite à mão, rode `lotes.py glossario` para regravar a seção 2 do guia e registre as decisões na seção 12 |
| `AGENTS.md` | Este arquivo: formato do jogo, pastas, scripts, fluxo e estado |
| `TRANSLATION_GUIDE.md` | Guia de tradução, nas 12 seções padrão |
| `README.md` | Notas para quem usa o pacote (vai no ZIP do release como `LEIA-ME.md`) |
| `ROADMAP.md` | Etapas em ordem de prioridade, o progresso de cada uma e o mapa por arquivo (as partes de progresso são geradas por `lotes.py estado`) |

### `textos/` — a fonte da tradução

Cada arquivo é um JSON plano `{chave: [EN, PT]}`, na ordem do jogo, uma linha por texto. Em `historia/` e `cenas/` há um 3º item, **quem fala** (informativo, não vai para o jogo). PT `null` = falta traduzir; PT igual ao EN = mantido em inglês de propósito. Só o PT se edita à mão. Os grupos com menos de 30 textos vão para `<categoria>/_outros.json`. `python extrator/lotes.py formatar` conserta o formato.

| Pasta | Fonte e chaves | Arquivos | Textos | EN |
|---|---|---|---|---|
| `historia/` | `story.db`: um arquivo por banco (`story_main_part4.json`…), chave = `yuna_key` | 27 | 77.623 | 3.932 KB |
| `cenas/` | `text.db`: cenas `<cap>s<NN>...@...` por capítulo (`402s01.json`) — encontros e eventos do mapa | 34 | 15.609 | 946 KB |
| `tabelas/` | `text.db`: `<tabela>@campo@id` pela 1ª palavra (`card`, `item`, `tooltip`...) | 106 | 69.833 | 3.875 KB |
| `interface/` | `text.db`: chaves sem `@` (`ui_<tela>`, `err:` → `erros.json`) | 94 | 12.677 | 777 KB |
| `legado/` | `text.db`: `enact@<uk_NNN>@...` — **não usados** pelo jogo | 24 | 17.549 | 947 KB |

**Quem fala em `historia/`:** o `talker` em coreano é resolvido pelo `actor@name@<coreano>` do `text.db` (`textos.falante`).

- Variações: roupa ou época ("수영복 올가" → Olga), figurantes ("해적 A" → Pirate A), falas em grupo (`Rei + Haru`), entre parênteses/chaves = pensamento.
- Rótulos fixos: `Protagonista`, `Protagonista (escolha)`, `Protagonista (pensamento)`, `Narração`, `[capítulo]`, `[local]`.
- Cobertura: 98,8%. Os demais ficam em coreano entre aspas ou vazios.

**Quem fala em `cenas/`:** cada fala aparece num roteiro `enact/*.sract` (JSON de ações com `"yuna": "<chave>[#nx#<chave>...]"`).

- O tipo da ação diz se é narração (`narration`) ou fala (`balloon`, `balloon2`, `mini_speech`).
- Quem fala vem do `target: p_<id>` ou do `file_name: face_character_<id>`, resolvido, nesta ordem, por `actor.db` (coluna `spine`), `monster@name@<id>_NN` do `text.db` e `model_define.db` (nome em coreano).
- Cobertura: 93,5% em inglês, mais 2% só em coreano. `@sm_*` = `[resumo]`, `@sbl_*` = `[botão]`.

**Legado (`enact@...`):** os roteiros `.sract` e `.setting` citam as chaves novas (`904s0108c@s3o_10_1`), nunca `enact@...`. Nenhum dos 1.855 bancos `.db` nem o código (`main.jbin`) contém `enact@`; os textos são versões antigas das mesmas cenas. No teste D, nenhum "[L]" apareceu. Falta olhar tutoriais, eventos e encontros antes de contar com os ~917 KB.

### Outras pastas

| Pasta | Função |
|---|---|
| `payload/objects/<sha256>` | Trechos traduzidos que o launcher grava no jogo (gerados por `montar.py`; fora do git) |
| `traducao/` | `lotes/` (lotes abertos) e `qa.json`, os dois fora do git; `mudancas.json` (PT antigo de textos cujo EN mudou) e `removidos.json` (chaves que sumiram do jogo) |
| `extracao/` | `info.json`: build, volume, tamanhos e SHA-256 das fontes da última extração |
| `referencias/` | Código de terceiros, só para leitura (fora do git) |
| `contexto/` | Revisão por contexto da história (guia, seção 11): `resumos/<parte>/<capítulo>.md` (enredo, personagens e notas de cada capítulo) e `revisao/<parte>/<capítulo>.json` (`{chave: PT corrigido}`, importado por `lotes.py importar-revisao`; o arquivo marca o capítulo como revisado) |

### Scripts (`extrator/`)

**Formato do jogo**

| Arquivo | Função |
|---|---|
| `config_jogo.py` | Pasta do jogo: argumento ou `CZN_JOGO` (`../common/ambiente.py`) |
| `ssra.py` | Biblioteca do formato: XXH64 próprio (conferido contra o etag e o rodapé do volume), leitura do manifest, `TextDB` (parse e remontagem idêntica), frame zstd + "skippable" até o tamanho exato, remontagem do volume, etag, `json_story`, `ler_original` (lê o original do backup do launcher quando o arquivo do jogo é o traduzido) |
| `extrair_textos.py` | `extrair_textos.py "<jogo>" [--gravar]` (~1,5 min): extrai o EN para `textos/`, preserva o PT (veja "Depois de uma atualização") e confere a ida e volta do `text.db` byte a byte |
| `textos.py` | Biblioteca de `textos/`: caminhos, agrupamento das chaves em arquivos, leitura e gravação, `falante` |

**Tradução**

| Arquivo | Função |
|---|---|
| `lotes.py` | Adaptador do CZN para o motor comum (`../common/lotes.py`): formato plano de `textos/`, ordem de prioridade (`ORDEM`) e o legado fora (`IGNORAR`). Comandos: `resumo`, `estado` (progresso e mapa no `ROADMAP.md`), `glossario`, `novo <qtd> [prefixo]`, `revisar <qtd> [prefixo] --qa TIPO\|--busca REGEX\|--chaves [--sugerir]`, `ver <prefixo ou chave>`, `importar L0001` (recusa PT corrompido e a branch `main`), `importar-revisao <arquivo>` (correções da revisão por contexto), `formatar`; a memória repete o PT de EN idêntico, resolve textos sem nada a traduzir e, quando um texto só difere de outro já traduzido nos números, reaproveita a tradução (só se o PT mantém os números na ordem do EN; os dígitos de cores e marcas não contam) |
| `revisar.py` | Revisão por contexto da história: `capitulos [parte]` (unidades de revisão, sinais e o que já foi revisado), `capitulo <parte>/<capítulo> [--episodio EE]` (main, subs e textos de apoio de `tabelas/story.json` na ordem do jogo, com os sinais da varredura: gênero do Comandante, de quem fala, "tu", fala desalinhada) e `sinais [parte] [--tipo]` |
| `qa.py` | Checagens próprias do CZN (marcações, gênero do protagonista, `longo` na interface, `$palavra-chave$` deixada em inglês) sobre o motor de `../common/qa.py` (glossário, tamanho, inglês, repetição, integridade); `--lote L0001`; mostra o espaço usado no `text.db`, arquivos de `textos/` fora do formato e arquivos soltos |

**Pacote**

| Arquivo | Função |
|---|---|
| `montar.py` | `montar.py ["<jogo>"] [--textos <pasta>] [--saida <pasta>] [--ignorar-qa]`: lê o PT de `textos/` (só os textos com PT diferente do EN), grava `manifest.json`, `payload/`, `pacote.json` e o build em `traducao.json`. Confere que o EN de cada texto traduzido é o EN atual do jogo (senão, reextraia) e que as marcações do PT batem com as do EN |
| `quebra.py` | Quebras de linha para as telas que cortam palavras, conforme `telas.json`; usado por `montar.py` ("Telas e quebra de linha") |
| `pacote.py` | Motor comum ao montador e aos testes (`gerar`, `reescrever_story`, `story_dbs`) |
| `montar_teste.py` | `montar_teste.py "<jogo>" [C\|D]`: refaz os pacotes de teste em `teste_<X>/` (o D leva ~10 min) |

**Pesquisa** (leem e gravam `text_en.db` e `en03/` no diretório atual; rode-os numa pasta de trabalho fora do git)

| Arquivo | Função |
|---|---|
| `czn_lang.py`, `czn_scan.py`, `czn_frames.py`, `czn_dump.py` | Varrem volumes e frames, procurando palavras-chave |
| `czn_extrair.py <saida> <nome>...` | Extrai arquivos do pacote pelo nome |
| `czn_db.py` | Decifra o `text.db` para `text_en.db` (chave em `CZN_CHAVE_XOR`) |
| `czn_avaliar.py` | Lê o manifest e mede a folga de compressão |
| `czn_registro.py` | Mostra o registro de 40 bytes do `text.db` e testa hashes |
| `czn_simular.py` | Reconstrói o db (idêntico byte a byte) e simula textos mais longos |

## Fluxo para publicar uma nova versão

1. Traduza ou corrija em `textos/` por lotes (passo a passo na seção 10 do `TRANSLATION_GUIDE.md`) ou, numa correção pontual, editando só o PT.
   - Depois de importar: `python extrator/lotes.py estado` regrava o progresso e o mapa por arquivo no `ROADMAP.md`.
   - Não crie scripts nem listas temporárias no repositório (`../AGENTS.md`, "use as ferramentas").
2. `python extrator/qa.py` e revise `traducao/qa.json`.
3. `python extrator/montar.py` (usa `CZN_JOGO`, ou passe a pasta do jogo).
4. Registre a mudança no `README.md` e publique pelo `../launcher/release.py` (`preparar czn --versao <nova>`, `pacote czn`, `publicar czn`; `../AGENTS.md`, seção Release). Não é preciso mexer no launcher: ele aceita o pacote pelo catálogo assinado.

**Gravação por trechos.** Os volumes têm 190–300 MB. Para não levar GBs no pacote, as entradas do `manifest.json` têm `ranges` (`offset`, `size`, `blob`, `original_sha256`, `patched_sha256`): o launcher confere o arquivo inteiro (`baseline_sha256`), guarda só os trechos originais em `.CZN_PTBR_Backup/original/<caminho>.range-<offset>`, grava os trechos novos e confere o `patched_sha256`. A restauração grava os trechos originais de volta. Os trechos de um volume são o frame de cada arquivo alterado e os 8 bytes finais do rodapé (XXH64). Quando o jogo atualiza por cima da tradução, o launcher (v1.2+) refaz o backup dos trechos a partir dos arquivos novos.

**Depois de uma atualização do jogo:** `python extrator/extrair_textos.py "<jogo>" --gravar`. Quando o EN não mudou, o PT continua; quando mudou, o PT volta a `null` e o antigo vai para `traducao/mudancas.json`; as chaves que sumiram vão para `traducao/removidos.json`. Traduza o que voltou a ficar pendente e siga do passo 2.

## Restrições

- **Não testar no jogo nem ler a memória do processo:** o jogo tem proteção (`ssr-stove-shield.exe`, pasta `custodia/`), com risco para a conta. Quem testa é o usuário.
- Só leia a pasta do jogo (`CZN_JOGO`, no ambiente ou no `.env` da raiz). Nunca escreva nela: quem aplica é o launcher.
- Ferramentas da comunidade servem só para leitura e referência; não foram executadas: NineS11942/ChaosZero-Toolkit (MIT, patch KO→ZHT), yporoc/ChaosZeroNightmare-Toolkit-Extra (GPLv3, formato ssra; cópias em `referencias/`) e akioukun/Chaos-Zero-Nightmare-ASSet-Ripper.
- Não crie backups no projeto: use o git.

## Estado atual (build 230; publicada a v0.10, do build 210)

- Todos os 182.473 textos do build 230 estão traduzidos: interface, cenas, histórias (partes 1 a 7) e tabelas. A versão publicada, v0.10, é do build 210 e tem 71,5% dos textos. A parte 1 da história principal foi revisada por contexto na v0.8 (guia, seção 11); a revisão das demais são as etapas 4 e 5 do `ROADMAP.md`.
- Glossário inteiro (com uma entrada por sentido) e tom aprovados pelo usuário (seção 12 do guia).
- Pendências técnicas: TAP TO START (imagem), fonte dos tutoriais sem acentos, legado ainda não confirmado em todas as telas, textos fora do `text.db` e dos `story.db`.

## Histórico dos testes no jogo (06/12/2026)

| Teste | O que mudou | Resultado no jogo |
|---|---|---|
| A | 9 textos (título, rótulos de versão, categorias das opções) com os mesmos bytes do inglês | Nenhuma mudança visível |
| B | os mesmos 9 textos mais longos; `dec` do registro 23.770.365 → 23.770.453 | O jogo carregou, mas mostrou **as chaves no lugar de todos os textos** ("ui lobby btn mission") |
| C | 17 textos mais longos do título e do lobby, com o `text.db` no tamanho exato (bytes extras cortados do fim de um texto de lore) | **Funcionou**: "[C] História", "[C] Comando Operacional"... com acentos corretos; o jogo não reparou nem baixou os arquivos |
| D | 47 trechos em 19 volumes: legado → "[L]" (917.222 bytes liberados viram espaços), 17 menus com "[D]", as 77.623 falas dos `story.db` com "[D] " e ja/zht/zhs vazios | **Funcionou**: menus e falas com "[D]", nenhum "[L]" visto; a gravação por trechos funcionou pelo launcher |

Conclusões:

- B: o `text.db` estava íntegro (todas as chaves achadas, nos mesmos baldes); a falha vem do **tamanho descompactado diferente do original**. O jogo provavelmente usa o `dec` original de outra fonte (o patch chinês da comunidade também exige o tamanho exato).
- C: a técnica funciona com volume e `text.db` no tamanho exato, mudando só o XXH64 do volume e o etag. TAP TO START não mudou porque é imagem.
- D: o jogo aceita `story.db` alterados nos volumes `base_*`, lê `text_en` e não precisa de `text_ja/zht/zhs`; o JSON completado com espaços é aceito. Conferido também offline: numa cópia dos 19 volumes, o launcher aplicou e a restauração devolveu os originais idênticos.
