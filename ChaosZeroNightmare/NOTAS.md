# Chaos Zero Nightmare — notas da pesquisa

Estado: **testes C e D confirmados no jogo (06/12/2026): o português aparece no lobby (`text.db`) e nas falas
da história (`story.db`). Tradução não iniciada.** O launcher tem a entrada "Chaos Zero Nightmare" (`--jogo czn`), que aparece quando houver pacote.

O jogo não tem português oficial. O manifest lista `lang_pt`, mas os cinco pacotes de idioma com 6,64 MB
idênticos são apenas marcadores vazios.

## Cuidados

- Só leia a pasta do jogo (variável `CZN_JOGO`, definida no ambiente ou no `.env` da raiz; veja `.env.example`). Nunca escreva nela direto: quem aplica é o launcher.
- O jogo tem proteção (`ssr-stove-shield.exe`, pasta `custodia/`), então há risco para a conta. Não leia a memória do processo.
- Antes do primeiro pacote, faça um teste mínimo no jogo (o usuário testa): troque poucas linhas da interface
  e confirme que o jogo aceita o campo `dec` alterado no registro do manifest.

## Motor e empacotamento

O jogo usa Cocos Creator / "Yuna engine", com bytecode JS em `.jbin`.
Os recursos ficam em `bin/appdata/cznlive/gameres/`.

### `manifest.ssra`

Cabeçalho `SSRA`, versão 4, build 196. Campos do cabeçalho:

| Offset | Tipo | Campo |
|---|---|---|
| 12 | `I` | `part_count` |
| 16 | `I` | `file_count` |
| 24 | `I` | `names_off` |
| 0x30 | `Q` | `files_off` |

Tabela de partes a partir de 0x40, com 32 bytes por entrada: `<IHH` (idx, grp, _) seguido de
`<QQQ` (payload_end, total, xxh64).

Registro de arquivo, 40 bytes:

| Offset | Tipo | Campo |
|---|---|---|
| +0 | 8 bytes | hash do caminho |
| +8 | `Q` | offset |
| +16 | `<II` | comp, dec |
| +28 | `I` | offset do nome |
| +32 | `<HH` | método, grupo |

Não há hash de conteúdo por arquivo.

### `chunks/*.ssrc`

- Frames zstd alinhados a 16 bytes.
- Rodapé `'SSRC'`, idx, XXH64 do payload.
- `manifest.ssra.etag` guarda o XXH64 e o tamanho do manifest (linhas 3 e 4).

## `text/en/text.db`

Fica no grupo 5. É o último arquivo de `lang_en_b03_0.ssrc`:

- offset local 440128;
- comp 16.227.112, dec 23.770.365;
- depois vêm 8 bytes zero e o rodapé.

Cifra: XOR com chave interna de 256 bytes, fora do repositório (variável `CZN_CHAVE_XOR` no `.env` da raiz, 512 dígitos hexadecimais). A fase para EN é 253 e o texto
decifrado começa com `PLPcK`.

Estrutura:

- cabeçalho de 43 bytes, com `hash_count` no offset 21;
- tabela de hash de 5 bytes por balde;
- entradas `<IBBIBI` (tot, flags, keylen, vallen, next_hi, next_lo) + chave + valor;
- o valor é `<id>\0<texto>\0`.

São 231.338 entradas, 115.669 com texto, cerca de 6,7 MB de texto.

Viabilidade:

- Reconstruir sem mudanças dá um arquivo idêntico byte a byte (`czn_simular.py`).
- Recomprimir no nível 19 ou 22 dá 0,69 do tamanho original.
- Com +25% ou +40% de texto acentuado, o frame ainda cabe no espaço original, sobrando de 2,6 a 3,7 MB.
- A técnica conhecida (`referencias/ssra_zhcn.py`) muda só o XXH64 do volume. Ela completa o volume com um
  frame zstd "skippable" (`\x50\x2a\x4d\x18` + tamanho), para manter o tamanho exato, e atualiza o etag.

## Fontes

- `font_main.ttf` e `font_lobby.ttf` têm todos os acentos do português.
- `font_tutorial.ttf` não tem nenhum: será preciso trocar a fonte ou evitar acentos nos tutoriais.

## Ferramentas da comunidade

Servem só para leitura e referência; não foram executadas.

- NineS11942/ChaosZero-Toolkit (MIT): patch de chinês simplificado KO→ZHT.
- yporoc/ChaosZeroNightmare-Toolkit-Extra (GPLv3): formato ssra. Cópias em `referencias/`.
- akioukun/Chaos-Zero-Nightmare-ASSet-Ripper.

## Scripts (`extrator/`)

São scripts de pesquisa e precisam de Python 3.14 (o do projeto, que traz `compression.zstd`).
Rode-os a partir de uma pasta de trabalho (por exemplo `ChaosZeroNightmare/trabalho/`): eles leem e gravam
`text_en.db` e `en03/` no diretório atual. O caminho do jogo está fixo em `G` no topo de cada script.

| Script | O que faz |
|---|---|
| `czn_lang.py` / `czn_scan.py` / `czn_frames.py` / `czn_dump.py` | Varrem volumes e frames, procurando palavras-chave. |
| `czn_extrair.py <saida> <nome>...` | Extrai arquivos do pacote pelo nome. |
| `czn_db.py` | Decifração do `text.db` para `text_en.db` (chave em `CZN_CHAVE_XOR`). |
| `czn_avaliar.py` | Lê o manifest e mede a folga de compressão. |
| `czn_registro.py` | Mostra o registro de 40 bytes do `text.db` e testa hashes. |
| `czn_simular.py` | Reconstrói o db e simula textos mais longos. |

## Ferramentas de tradução

Regras, glossário e fluxo completo: `GUIA_TRADUCAO.md`.

| Arquivo | O que faz |
|---|---|
| `glossario.json` | 135 termos (formato comum, `common/glossario.py`), aprovados pelo usuário em 06/12/2026 |
| `extrator/lotes.py` | `resumo`, `estado` (`ESTADO.md` e bloco do `ROADMAP.md`), `novo <qtd> [prefixo]`, `revisar <qtd> [prefixo] --qa TIPO\|--busca REGEX\|--chaves [--sugerir]`, `ver <prefixo ou chave>`, `importar L0001` (recusa PT corrompido), `formatar`; ignora o legado; memória repete PT de EN idêntico e resolve textos sem nada a traduzir |
| `extrator/qa.py` | marcações, glossário, gênero do protagonista, tamanho, inglês, repetição, `$palavra-chave$` com verbo repetido; acento corrompido, inglês misturado e marcas duplicadas (`../common/integridade.py`); `--lote L0001`; mostra o espaço usado no `text.db`, arquivos de `textos/` fora do formato e arquivos soltos |

Testado numa cópia de `textos/`: lote da interface e da história, QA do lote, importação e resumo.

## Pacote da tradução (`montar.py`)

```powershell
cd ChaosZeroNightmare; python extrator/montar.py   # usa CZN_JOGO; ou passe a pasta do jogo como argumento
```

- Lê o PT de `textos/` (só os textos com PT diferente do EN) e gera em `ChaosZeroNightmare/` o `manifest.json`,
  o `payload/` e um `pacote.json` com o resumo. Apaga só o `payload/` antigo.
- Depois, troque `ManifestSha256` de `Jogos.CZN` no launcher pelo SHA-256 impresso e recompile. A entrada
  "Chaos Zero Nightmare" (`--jogo czn`) só aparece no launcher quando existe `ChaosZeroNightmare/manifest.json`.
- `text.db`: interface, tabelas e cenas. A folga vai como espaços num texto legado. Se o PT não couber, os
  17.549 textos legados (`enact@`) são esvaziados (~917 KB); se ainda faltar, o script para e diz quantos bytes.
- `story.db`: o PT vai para `text_en`. Nas falas traduzidas, ja/zht/zhs ficam vazios; se um registro ainda
  não comportar, esvazia os das outras falas do registro e, por fim, o coreano. Só entram os bancos com PT.
- Conferências: o EN de cada texto traduzido tem de ser o EN atual do jogo (senão, reextraia); as marcações
  (`<...>`, `{...}`, `#xx#`, `[c]`/`[fc]`/`[/]`, `%s`) do PT têm de bater com as do EN (`--ignorar-qa` pula).
- Opções: `--textos <pasta>` (outra pasta de textos) e `--saida <pasta>` (para testar sem tocar no pacote).
- Testado com PT de amostra (2 textos de lobby e as 2.644 falas de `story_main_part1`): aplicado em memória
  sobre os arquivos do jogo, todos os PT foram lidos de volta; QA e esvaziamento do legado também testados.
- `extrator/pacote.py`: motor comum ao montador e aos testes (`gerar`, `reescrever_story`, `story_dbs`).

## Montador e testes mínimos

- `extrator/ssra.py`: biblioteca do formato. Inclui XXH64 próprio, conferido contra o etag e o rodapé do volume;
  leitura do manifest; `TextDB` (parse e remontagem idêntica); frame zstd + frame "skippable" até o tamanho exato;
  remontagem do volume; etag.
- `extrator/montar_teste.py "<jogo>" [C|D]` gera `teste_<X>/` no formato do launcher: `manifest.json`,
  `payload/` e `teste.json` com os hashes e o que mudou. O script relê o resultado como o jogo leria. O D leva
  cerca de 10 min (XXH64 em Python puro sobre 19 volumes); o C, cerca de 20 s.
- O montador aceita vários arquivos em vários volumes: cada arquivo tem uma função `plain -> plain` do mesmo
  tamanho; o frame novo ocupa o espaço do antigo; cada volume alterado ganha um XXH64 novo no manifest.
- **Gravação por trechos.** Os volumes têm 190–300 MB. Para não levar GBs no pacote, o `manifest.json` aceita
  entradas com `ranges` (`offset`, `size`, `blob`, `original_sha256`, `patched_sha256`): o launcher confere o
  arquivo inteiro (`baseline_sha256`), guarda só os trechos originais em
  `.CZN_PTBR_Backup/original/<caminho>.range-<offset>`, grava os trechos novos no lugar e confere o
  `patched_sha256`. A restauração grava os trechos originais de volta e confere o hash original.
  `ssra.ler_original` remonta o original a partir desses trechos. Os trechos de um volume são o frame de cada
  arquivo alterado e os 8 bytes finais do rodapé (XXH64).
- `ssra.json_story(obj)` serializa o JSON dos `story.db` exatamente como o original: separadores padrão, UTF-8 cru,
  mas U+3000, U+00A0 e U+200B escapados como `\uXXXX`. Ida e volta exata nos 2.947 registros dos 27 bancos.
- O registro do arquivo no manifest só tem o XXH64 do caminho (`xxh64("text/en/text.db")`), offset, comp,
  dec, método e grupo. Os campos +24 e +36 são zero. Não há hash do conteúdo.

### Resultados (06/12/2026)

| Teste | O que mudou | Resultado no jogo |
|---|---|---|
| A | 9 textos (título, rótulos de versão, categorias das opções) com os mesmos bytes do inglês | Nenhuma mudança visível. Não se sabe se os textos trocados chegaram a aparecer na tela. |
| B | os mesmos 9 textos mais longos; `dec` do registro 23.770.365 → 23.770.453 | O jogo carregou, mas mostrou **as chaves no lugar de todos os textos** ("ui lobby btn mission"). |

Conclusões do B:

- O jogo leu o volume novo.
- Conferi offline: o `text.db` do B está íntegro (todas as 231.338 chaves são achadas pelas cadeias de hash, nos
  mesmos baldes; só os 9 valores mudaram) e o cabeçalho do db não tem campo de tamanho.
- A falha vem portanto do **tamanho descompactado diferente do original**. A hipótese mais provável é que o jogo
  usa o `dec` original de outra fonte, como um índice em cache.
- **Regra: o `text.db` precisa manter exatamente o tamanho original** (o patch chinês da comunidade também exige isso).

Teste C (06/12/2026): **funcionou.**

- Trocou 17 textos mais longos, da tela de título e do lobby (os que apareceram como chaves no B).
- O `text.db` ficou no tamanho exato: o montador cortou os bytes extras do fim de um texto de lore sem tags
  (`archive_list_desc_nihilum_04_01`, 79 bytes).
- No launcher era "Chaos Zero Nightmare · teste C" (`--jogo czn-c`), com backup em `<jogo>\.CZN_PTBR_Backup`.
  O pacote do C pode ser refeito com `montar_teste.py "<jogo>" C`.
- O lobby mostrou "[C] História", "[C] Comando Operacional", "[C] Simulação", "[C] Caos", "[C] Cidade Ark",
  "[C] Combatentes" e "[C] Resgate". Acentos (ó, ç, ã) corretos e o texto mais longo coube no layout.
- O jogo não reparou nem baixou os arquivos de novo.
- **TAP TO START não mudou.** `ui_intro_touch_to_start` é a única chave com esse texto, então a tela de título
  deve aparecer antes do `text.db` ser carregado (texto embutido no `.jbin`/loader ou imagem). Fica como
  pendência de baixa prioridade.
- Confirmado: a técnica funciona com **volume e `text.db` no tamanho exato do original**, mudando no manifest só
  o XXH64 do volume (e o etag).
- Há também recursos com texto por idioma fora do `text.db`, que podem ser traduzidos depois:
  - legendas `subtitle/en/*.srt`;
  - imagens `banner/lobby/en/*.sct`, `event/en/`, `disaster/en/` e `effect/en/`;
  - `local/collapse_text/en/`;
  - `voice_text/en/`.

### Teste D (06/12/2026): funcionou

No launcher era "Chaos Zero Nightmare · teste D" (`--jogo czn-d`; refazer com `montar_teste.py "<jogo>" D`). Pacote de 57 MB: manifest, etag e 47 trechos
em 19 volumes (`lang_en_b03_0` com o `text.db` e 18 `base_bNN_0` com os 27 `story.db`).

| O que mudou | O que confere | Resultado esperado |
|---|---|---|
| As 17.549 chaves `enact@` viram "[L]"; os 917.222 bytes liberados viram espaços em `enact@uk_905_s01_01a@balloon_0` | Se o legado é usado | Nenhum "[L]" na tela |
| Menus do lobby com "[D]" (as 17 chaves do teste C) | Se o `text.db` foi aplicado | "[D] História" etc. |
| Toda fala com `text_en` dos 27 `story.db` (77.623) ganha "[D] "; `text_ja/zht/zhs` dessas falas ficam vazios; cada registro é completado com espaços antes do `]` final do JSON e mantém o tamanho | Se o jogo aceita `story.db` alterado e lê `text_en` | Falas da história com "[D] " |

Conferido offline: numa cópia dos 19 volumes, o launcher aplicou, o jogo leria os textos novos (volumes,
manifest e etag conferem) e a restauração devolveu todos os arquivos idênticos aos originais. No jogo real,
só o `--verify` (leitura): compatível.

Resultado no jogo:

- **Lobby:** todos os menus das 17 chaves com "[D]" (História, Comando Operacional, Simulação, Caos, Cidade
  Ark, Combatentes, Resgate, Evento, Atividades, Parceiros, Armazém, Conquistas, Arquivo, Loja). "Arkhianon
  Supply" e "Unigram" ficaram em inglês porque não estavam no teste.
- **História:** as falas aparecem com "[D] " (ex.: "[D] The mayor's office announced this incident...").
  Confirmado: o jogo aceita `story.db` alterados nos volumes `base_*`, lê `text_en`, e não precisa de
  `text_ja/zht/zhs`. O JSON completado com espaços é aceito.
- A gravação por trechos funcionou no jogo real (aplicar pelo launcher). O jogo não reparou nem baixou os arquivos.
- **Legado:** nenhum "[L]" relatado no que foi visto. Isso reforça que `enact@` não é usado, mas ainda falta olhar
  tutoriais, eventos e encontros antes de contar com os ~917 KB.

## Consequência para a tradução completa

O português ocupa cerca de 15–25% mais bytes que o inglês, e o `text.db` não pode crescer. Opções:

1. Usar o espaço de outro idioma maior e pedir que o jogo seja configurado nele. O `dec` de cada idioma:

   | Idioma | `dec` |
   |---|---|
   | ja | 24.796.992 |
   | ko | 24.245.556 |
   | en | 23.770.365 |
   | zht | 23.104.465 |
   | th, de, fr, es, pt | 13.366.225 (placeholders) |

   O ja dá cerca de 1 MB a mais que o en. Falta conferir se as fontes do japonês têm os acentos e se dá para
   completar até o tamanho exato (por exemplo com espaços num texto não usado).
2. Ganhar espaço encurtando textos e removendo o que não aparece no jogo.
3. Combinar as duas coisas.

## Textos (`textos/`)

`python extrator/extrair_textos.py "<jogo>" [--gravar]` (cerca de 1,5 min) extrai o EN para `textos/`.
Sem `--gravar`, só simula.

**Leitura dos originais.** `ssra.ler_original` lê o original do backup do launcher quando o arquivo do jogo é o
que o launcher instalou. Assim a extração e o montador nunca tomam o PT por EN, mesmo com uma tradução aplicada.

### Fontes

**`text/en/text.db`** (interface, tabelas, cenas e legado). São 231.338 entradas:

- 115.667 com texto (valor `<chave>\0<texto>\0`);
- 115.669 índices `\t\t<n>` → chave (o n segue a ordem física);
- os metadados `\tcols` e `\trows`.

**`db/*@story.db`** (27 bancos): os roteiros da história.

- São tabelas PLPcK: `\tcols`, `\trows`, nomes das colunas em `\t0`, `\t1`..., índices `\t\t<n>`. Cada linha é
  `<id da cena>\0\0<JSON>\0`.
- O JSON é a lista de falas da cena. Os campos principais são `yuna_key` (único no banco), `text_type`
  (`CAPTION`, `CHOICE`, `LOCATION`, `CHAPTER`...), `talker` (quem fala, em coreano), `face`, `name` (nome
  provisório, em coreano) e o texto em todos os idiomas: `text` (coreano), `text_en`, `text_ja`, `text_zht`,
  `text_zhs`, `text_de`/`fr`/`es`/`th` e `text_pt` (quase todos vazios).
- **A história principal não está no `text.db`**: ela vem destes bancos. São 77.623 falas e 3,9 MB de EN.
  Cada banco tem o seu tamanho fixo, mas guarda o texto em vários idiomas: há ~4,4 MB de coreano, 5,0 MB de
  japonês e 7,7 MB de chinês. Esvaziar os idiomas que não usamos libera muito espaço para o PT.

### Formato

Cada arquivo é um JSON plano `{chave: [EN, PT]}`, na ordem do jogo, uma linha por texto. Em `historia/` e
`cenas/` há um 3º item, **quem fala** (informativo, não vai para o jogo). Como no PGR, PT `null` = falta
traduzir e PT igual ao EN = mantido em inglês de propósito. Só o PT se edita à mão. Os grupos com menos de
30 textos vão para `<categoria>/_outros.json`.

| Pasta | Fonte e chaves | Arquivos | Textos | EN |
|---|---|---|---|---|
| `historia/` | `story.db`: um arquivo por banco (`story_main_part4.json`…), chave = `yuna_key` | 27 | 77.623 | 3.932 KB |
| `cenas/` | `text.db`: cenas `<cap>s<NN>...@...` por capítulo (`402s01.json`) — encontros e eventos do mapa | 34 | 15.609 | 946 KB |
| `tabelas/` | `text.db`: `<tabela>@campo@id` pela 1ª palavra (`card`, `item`, `tooltip`...) | 106 | 69.833 | 3.875 KB |
| `interface/` | `text.db`: chaves sem `@` (`ui_<tela>`, `err:` → `erros.json`) | 94 | 12.676 | 777 KB |
| `legado/` | `text.db`: `enact@<uk_NNN>@...` — provavelmente **não usados** (veja abaixo) | 24 | 17.549 | 947 KB |

### Quem fala

**`historia/`:** o `talker` em coreano é resolvido pelo `actor@name@<coreano>` do `text.db` (`textos.falante`).

- Variações: roupa ou época ("수영복 올가" → Olga), figurantes ("해적 A" → Pirate A), falas em grupo
  (`Rei + Haru`), entre parênteses/chaves = pensamento.
- Rótulos fixos: `Protagonista`, `Protagonista (escolha)`, `Protagonista (pensamento)`, `Narração`,
  `[capítulo]`, `[local]`.
- Cobertura: 98,8%. Os demais ficam em coreano entre aspas ou vazios.

**`cenas/`:** cada fala aparece num roteiro `enact/*.sract` (JSON de ações com `"yuna": "<chave>[#nx#<chave>...]"`).

- O tipo da ação diz se é narração (`narration`) ou fala (`balloon`, `balloon2`, `mini_speech`).
- Quem fala vem do `target: p_<id>` ou do `file_name: face_character_<id>`. O id é resolvido, nesta ordem, por:
  1. `actor.db` (coluna `spine`);
  2. `monster@name@<id>_NN` do `text.db`;
  3. `model_define.db` (nome em coreano).
- Cobertura: 93,5% em inglês, mais 2% só em coreano. `@sm_*` = `[resumo]`, `@sbl_*` = `[botão]`.

### Legado (`enact@...`)

Os roteiros `.sract` e `.setting` dos encontros citam as chaves novas (`904s0108c@s3o_10_1`, `904s0108c@sm_1`),
nunca `enact@...`. Nenhum dos 1.855 bancos `.db` nem o código (`main.jbin`) contém `enact@`. Os textos são
versões antigas das mesmas cenas: um terço tem texto idêntico ao de alguma cena.

- Conclusão provisória: **não traduzir** e, se um teste confirmar, encurtar esses textos para ganhar ~950 KB
  de espaço no `text.db`.

### Reextração e conferência

Depois de uma atualização do jogo:

- quando o EN não mudou, o PT continua;
- quando o EN mudou, o PT volta a `null` e o antigo vai para `traducao/mudancas.json`;
- as chaves que sumiram vão para `traducao/removidos.json`;
- `extracao/info.json` guarda build, volume, tamanhos e SHA-256 das fontes.
- `traducao.json` guarda a versão da tradução (`0.1`) e o último build traduzido (`build 196`). `montar.py` grava o build ao gerar o pacote em `ChaosZeroNightmare/`; o launcher lê o build instalado do cabeçalho do `manifest.ssra` e compara os dois.

**Ida e volta.** O extrator confere que remontar o `text.db` com o EN extraído reproduz o original byte a byte.

**TAP TO START** é a imagem `czn_touch_to_start` (aparece no código), não texto. Por isso não mudou no teste C.

## Próximos passos

1. Estratégia de tamanho: nos `story.db`, esvaziar `text_ja/zht/zhs` dá ~12,4 MB de folga (o PT cabe com
   sobra; confirmado no teste D). No `text.db`: legado encurtado (~917 KB, falta confirmar em mais telas) +
   encurtamentos.
2. ~~Montador completo~~: feito (`montar.py`, ver "Pacote da tradução").
3. ~~Preparação da tradução~~: feita (`GUIA_TRADUCAO.md`, `glossario.json`, `lotes.py`, `qa.py`).
4. Glossário e tom aprovados (seção 9 do guia). Etapas seguintes da tradução: `ROADMAP.md`.
