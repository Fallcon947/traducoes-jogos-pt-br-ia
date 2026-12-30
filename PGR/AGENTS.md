# AGENTS.md — Tradução PT-BR de Punishing: Gray Raven (PGR)

Instruções para agentes (IA ou pessoas) que forem continuar a tradução ou a revisão deste pacote.

Esta pasta (`PGR/`) faz parte do projeto multijogo **Traduções PT-BR** (veja `../AGENTS.md`). Todos os caminhos abaixo são relativos a `PGR/`; rode os scripts a partir dela (`python extrator/...`). O launcher fica em `../launcher/`.

## Idioma e escopo

- Responda e documente em **português do Brasil**. Termos técnicos, comandos e identificadores ficam no original.
- Escopo da tradução: todo texto exibido no jogo (história, interface, itens, personagens, modos, combate). As colunas que se traduzem fora das cenas e da interface estão em `traducao/alvos.json`; colunas internas (anotações, parâmetros, chaves) ficam de fora.
- Antes de traduzir ou revisar, leia **`TRANSLATION_GUIDE.md`**, na estrutura padrão (`../AGENTS.md`, "Guia de tradução"): regras (seção 1), glossário (2), cenário (3), personagens e vozes (4), marcações (5), tamanho (6), interface (7), erros recorrentes (8), onde consultar contexto (9), fluxo dos lotes (10), revisão por contexto (11) e decisões do usuário (12).

## Regras de tradução (resumo; detalhes no guia)

1. Preservar exatamente as tags e os placeholders: `<color=…>`, `<size=…>`, `<b>`, `<i>`, `{0}`, `%s`, `%d`, `【kuroname】`, `<phonetic=…>` (traduzir também o valor do atributo). Não pôr espaços dentro ou em volta das tags.
2. `\n` literal no texto do jogo vira `"\\n"` no JSON.
3. **O Comandante tem gênero neutro.** Não use "(a)" nem adjetivos ou particípios com gênero referidos ao Comandante; reescreva a frase.
4. Concordância com quem fala: confira `_quem` (quem fala) para escolher "obrigado/obrigada" etc.
5. Nomes próprios em inglês (personagens, esquadrões, frames, lugares). Nomes de quem fala não se traduzem, exceto rótulos genéricos ("Child C" → "Criança C").
6. Glossário principal: Comandante; Constructo; **o frame** (masculino); **o Vírus Punishing** (singular); Corrompidos; Ascendente(s); a Rede de Ascensão; Transcendente; **a M.I.N.D.**; desvio de M.I.N.D.; Farol Mental; Dispositivo Inver; Heterocriatura; Maré Vermelha; Zona Limpa; **a Era de Ouro**; Força-Tarefa; Força Purificadora; Força de Engenharia; Força de Apoio; Conselho Científico; Abandonados (Forsaken); Catadores; Igreja de Machina; Arma Ômega; Agente.
7. "frame" que não é o corpo de um Constructo (moldura de foto, janela, porta, avatar) continua **moldura**.
8. Códigos de erro do servidor: manter o número, traduzir o resto ("20215020 A fase não existe").

## Como o jogo guarda os textos

- Bundles `.uab` em `PGR_Data/StreamingAssets/`: 32 bytes de prefixo Kuro (`HARUINKUROGAME`), depois UnityFS (Unity 2022.3.52f1c1) com LZ4HC.
- Flags `0x1243` indicam cifra **UnityCN**; a chave fica fora do repositório, na variável `PGR_CHAVE_UNITYCN` (`.env` da raiz). A cifra só atinge os bytes de controle das sequências LZ4 nos blocos com flag `0x100`.
- TextAssets em `assets/temp/bytes/...*.tab.bytes` são tabelas binárias (colunas tipadas, LEB128, pool de strings). As tabelas não têm assinatura; outros textos não UTF-8 têm uma assinatura RSA de 128 bytes no início e os `.lua` usam XOR.
- Textos fixos das telas ficam no campo `m_Text` de MonoBehaviours dos bundles de prefabs.
- Um bundle pode existir em `document/matrix/` (baixado) e em `resource/matrix/` (de fábrica). O jogo usa a de `document/` quando o SHA-1 do original é o do índice; senão, a de `resource/`. Traduzir a outra cópia não muda nada na tela. Quando os dois originais são iguais, basta uma das cópias, e muitas instalações não têm a de `document/`: o `aplicar.py` põe as duas no pacote, com a de `resource/` como `source` (`copias_de_fabrica`), e o launcher cria a que faltar. Um bundle que não está em nenhum dos índices (`document/matrix/index`, `resource/matrix/InPkgIndex`) é sobra de versão antiga no disco, muitas vezes reposta pelo próprio launcher: fica fora do pacote (`no_indice`), porque outra instalação não o tem e recusaria o pacote inteiro. Bundles de texto principais:

| Bundle | Conteúdo |
|---|---|
| `document/matrix/5503bea57ac0c089.uab` | História: `client/movie/movies/*.tab.bytes` (4.160 cenas) |
| `document/matrix/07b0625a2f70e795.uab` | Interface: `client/text/text` e `luatext` |
| `document/matrix/02f838de0589d267.uab` | Interface: `share/text/codetext` e `rpcexceptioncodetext` |

- Colunas traduzíveis das cenas (`Type`/coluna): 301/`Params[2]` (fala; `Params[1]` = quem fala), 302/`Params[1,3,5]` (opções), 304/0, 307/0, 309/0-1, 310/0, 109/1, 107/0,1,3,4, 102/0,1.
- **Cenas no formato novo (desde a 7.0.0).** As cenas novas ficam em `client/movie/drama/datas/<id>.bytes` (45 na 7.0.0: `hd058*`, `hg171*`, `zx072*`, no bundle `d2e04fe9b53160c7.uab`, sem CRC), não em `client/movie/movies/`. Formato: u16 versão (14), u16 quantidade de textos, os textos em UTF-8 terminados em zero e, depois, uma parte binária com as ações da cena, que aponta para os textos **pela posição na lista** (cerca de 12 mil referências por posição numa cena; nenhum tamanho ou deslocamento em bytes da lista). A lista mistura falas, nomes de quem fala, caminhos de recursos (`Assets/...`, que não se traduzem) e a mesma fala com e sem rich text. `textos.ler_drama` lê a lista e `ler_tabela` a entrega como uma tabela `Id` (posição) / `Text`; as cenas entram em `textos/historia/` pelo mesmo mapa de capítulos (`movie<id>` no `storydetail`). O `aplicar.py` grava o PT reescrevendo só a lista (`textos.gravar_drama`), com a parte binária intacta. **Quem fala** vem da parte binária (`textos.quem_drama`): depois da lista vêm os nós da cena, cada um com cabeçalho u16 tipo, u16 número, u16 número do próximo e 4 bytes, e os textos são apontados por u16 = posição na lista + 1 (0 = nenhum). O nó 307 mostra uma fala (u16 quem fala, u16 texto, u32 Id da voz em `share/audio/cv.csv`; quem 0 = narração), o 303 é a fala do próprio Comandante (u8, u16 texto) e o 803 uma opção de escolha (u16 texto). O `atualizar.py` grava `_quem` e `_tipo` como nas cenas antigas: `301` com `_quem` (vazio = narração), `302` para o que o Comandante diz ou escolhe e `nome` para os nomes de quem fala; uma fala repetida dita por mais de um personagem leva os nomes separados por ` / `. Na 7.0.0: 9.661 falas com quem fala, 837 do Comandante, 357 nomes e 134 sem nó conhecido (letreiros e efeitos de tela).
- **Legendas gravadas nos vídeos.** Parte dos vídeos `.usm` (CRI) traz a legenda em texto, em blocos `@SBT`: uma trilha por idioma (0 japonês, 1 chinês simplificado, 2 inglês, 3 chinês tradicional, 4 coreano), cada fala com início e duração em quadros. O player do jogo as mostra no rótulo `SubtitlesText`. O nome do `.usm` no disco é um hash; o `matrixmanifest` diz qual vídeo ele é (`External/Video<...>/<nome>.usm`) e a `VideoConfig`, os `Id` e o título. `legendas_video.py` extrai o inglês para `textos/videos/legendas.json` (só vídeos com `Id` na `VideoConfig` ou na `BigWorldVideoConfig` e sem legenda transcrita em `textos/legendas/`) e o `aplicar.py` gera dele um `PGR-PTBR/Legendas/<Id>.tsv` por vídeo com alguma fala traduzida. O nosso script do player esconde o `SubtitlesText` enquanto mostra a nossa legenda, para o inglês não aparecer junto. Os vídeos do mundo aberto (`bigworldvideoconfig`, Ids a partir de 100001, 9 com legenda) tocam também nos painéis de prévia `xuibigworldpreviewvideo` e `xuibigworldpreviewfullscreenvideo` (mesmo bundle do player, sem CRC): as nossas versões deles, em `recursos/`, leem o mesmo TSV e põem a legenda no lugar e com a fonte do `SubtitlesText` do vídeo, escondido enquanto isso.
- **Legendas desenhadas nos vídeos.** Outros vídeos trazem o inglês desenhado na própria imagem, sem `@SBT`. A imagem do `.usm` é cifrada com a máscara de vídeo da CRI; a chave do PGR é a mesma do áudio (`0x00DF4ED46995B1BC`, listada no `hca_keys.h` do vgmstream). Os vídeos novos são VP9 em blocos IVF (o primeiro bloco traz o cabeçalho `DKIF` e o primeiro quadro; cada quadro tem 12 bytes de cabeçalho IVF) e os antigos, H.264 sem cabeçalho. O tempo de cada bloco `@SFV` não é `tempo/taxa`: a taxa é quadros por segundo × 100 (3000, 6000, 2500), e o passo do tempo por quadro varia com ela (100 a 30 fps, 50 a 60 fps, 120 a 25 fps). `legendas_desenhadas.py` decifra e decodifica os vídeos (PyAV), lê a faixa de baixo com o OCR do Windows e grava as falas em `textos/videos/desenhadas.json`, no formato de `legendas.json`; o `aplicar.py` gera os TSV dos dois arquivos. Na história da 7.0.0, essas legendas aparecem pelo vigia do `xluavideomanager` (veja "Script do player de vídeo"), e o inglês desenhado continua visível.
- **Vídeos e legendas.** Os vídeos (`.usm`) ficam na tabela `client/video/videoconfig` (mais `bigworldvideoconfig` e `concertvideoconfig`), com `Id`, título e caminho do vídeo. O jogo não traz legenda em texto para eles: a fala está no áudio ou gravada na imagem, em inglês. As legendas em PT são nossas: um `textos/legendas/<Id>.tsv` por vídeo, que o player de `recursos/xuivideoplayer.lua.bytes` mostra pelo relógio do vídeo, lendo `PGR-PTBR/Legendas/`. O nome do arquivo é o **`Id` da `VideoConfig`, não o número do `.usm`**: a cena "Accept" usa `Movie10008.usm`, mas o arquivo é `10010.tsv`, e com o número do vídeo a legenda não aparece. Para achar o `Id`, procure o `.usm` na coluna `VideoUrlPc` de `extracao/.../videoconfig.csv`.
- **Bundles conferidos por CRC (desde a 7.0.0).** O `matrixmanifest` (bundle sem extensão `37ec7ceb97560217` em `document/matrix/` e `resource/matrix/`, container `assets/temp/matrix/matrixmanifest.bytes`, MessagePack `[nomes, assets, crcs, ...]`, com `crcs[i]` do bundle `nomes[i]`) guarda um CRC por bundle; 0 = não confere, e o do próprio manifesto é 0. Um bundle com CRC remontado faz o jogo travar em "Initializing game" (log: `XBundle Load failed (BadCrc)`). O algoritmo do CRC não é conhecido (não é o crc32 do zlib nem o CRC32C, de nenhuma das formas do arquivo). Por isso o `aplicar.py` traduz esses bundles normalmente e põe no pacote o `matrixmanifest` com o CRC deles zerado (`zerar_crcs`: troca no lugar, com o 0 na mesma largura, porque o MessagePack reempacotado não volta idêntico). Na 7.0.0 são 2 dos nossos: `share/fight/fightevent` e `share/fight/fightmovietalknew` (cerca de 12 mil textos). Se o jogo travar ao iniciar depois de uma atualização, confira o log e esta regra primeiro. Foi o caso do patch de recursos de 20/12/2026: ele trocou o `matrixmanifest`, e o bundle de combate traduzido falhou no CRC (v1.9.2 corrige).
- **Cópias antigas em `document/matrix`.** Restaurar pelo launcher repõe do backup bundles que a 7.0.0 tirou de `document/` (ficam com o SHA-1 diferente do índice do jogo, e o jogo usa a versão de `resource/`). O `extrair_textos.py` ignora essas cópias quando há a de `resource/`, e o `aplicar.py` deixa fora um original que não confere com o índice.
- **Script do player de vídeo.** `recursos/xuivideoplayer.lua.bytes` substitui o script do jogo inteiro: a cada versão nova do jogo, refaça-o sobre o `xuivideoplayer.lua` extraído, acrescentando só as chamadas `PtbrStartSubtitles`/`PtbrStopSubtitles` e as funções `Ptbr*` do fim. Com o script antigo, o jogo perde o que mudou no player. O mesmo vale para os painéis de vídeo do mundo aberto, `recursos/xuibigworldpreviewvideo.lua.bytes` e `xuibigworldpreviewfullscreenvideo.lua.bytes`: o bloco `PtbrReadSubtitles`/`PtbrStartSubtitles`/`PtbrStopSubtitles` vai logo depois da linha `local ... = XClass(...)` (funções locais têm de vir antes dos métodos que as usam), e as chamadas, onde o vídeo começa (`Prepare`, `Play`) e para (fim, pular, fechar, `OnDisable`, `OnDestroy`). As cenas no formato novo tocam vídeo por outra tela, a `UiDramaVideoPlayer` (`recursos/xuidramavideoplayer.lua.bytes`, mesmo bundle), com o mesmo bloco: começa em `StartVideo` (pelo `VideoId` ou, se a cena passar só o endereço, pelo número de `MovieNNNNN.usm`) e para em `OnVideoEnded` e `ReleasePlayer`. Vídeos sem legenda em texto no `.usm` (ex.: 10241, "Aerial Combat Ends") trazem o inglês desenhado na imagem: a nossa legenda aparece junto dele e não há como escondê-lo; esses precisam de legenda transcrita em `textos/legendas/`. Os quatro players acham o `Id` também pelo endereço (`{VideoUrl = ".../MovieNNNNN.usm"}`) e registram em `PGR-PTBR/legendas.log` (até 64 KB) que tela abriu cada vídeo, com que dados, e se a legenda carregou: é o diagnóstico para quando uma legenda não aparece, porque o log do jogo não guarda os avisos do Lua. Nas cenas de história da 7.0.0 o vídeo é tocado pelo C# (tela `UiFightDlcVideoPlayer`), sem nenhuma dessas telas: para eles, `recursos/xluavideomanager.lua.bytes` (o gerenciador de vídeo, carregado no início do jogo) traz no fim um vigia que, a cada 50 ms, procura os `XVideoPlayerUGUI` ativos e troca o texto inglês do `SubtitlesText` pelo PT de `PGR-PTBR/Legendas/_textos.tsv` (`EN<tab>PT`, gerado pelo `aplicar.py` com as falas traduzidas de `textos/videos/`). O jogo apaga todos os timers do Lua ao chegar ao login (`XDataCenter.InitBeforeLogin`), então o vigia se religa pelo `XTool.ResetInitSchedule`, que a limpeza chama no fim. Tudo nele roda em `pcall`: um erro só desliga o vigia e fica no `legendas.log`. No log ficam também quantos players existem, as legendas que ele viu sem tradução e o objeto em que trocou cada fala. A comparação ignora caracteres invisíveis (NUL, espaços sem largura ou não separáveis), porque o texto que o player mostra não casava com a fala extraída. Para os vídeos com o inglês desenhado que o C# toca, o vigia também guarda o `Id` que o jogo informa ao começar um vídeo (`CsCallLua.VideoManager.RecordVideoStart` → `XDataCenter.MovieManager.RecordStorylineStart`, envolvidos de novo se o jogo recriar as tabelas) e, quando o player começa a tocar e existe `PGR-PTBR/Legendas/<Id>.tsv`, mostra essas falas sobre o player pelo relógio dele, escondendo o `SubtitlesText` do jogo, como os players do Lua. Players que uma tela do Lua já legenda (o `SubtitlesText` desligado ou um `PGR_PTBR_SeparateSubtitles` acima deles) ficam de fora. O C# da tela de luta (`UiFightDlcVideoPlayer`) não manda esse aviso. Nesse caso o vigia lê o `Id` do campo `VideoId` do próprio player (confirmado no jogo; ele tem também `Url`, o caminho do `.usm` no disco) e, se faltar, reconhece o vídeo de dois jeitos. Primeiro, pelo nome do arquivo (hash no disco ou `MovieNNNNN.usm`) em algum campo do player, lido por reflexão. Depois, pela duração (`GetCurMovieLength`), mas só quando um único vídeo legendado tem essa duração (±0,06 s): o 10241 e o 10180, por exemplo, diferem em 0,03 s. Os dois jeitos usam `PGR-PTBR/Legendas/_duracoes.tsv` (`Id<tab>duração<tab>arquivo<tab>nome`), que o `aplicar.py` gera dos `.usm` do jogo para os vídeos de `textos/legendas/` (`duracoes_dos_videos`, com `legendas_video.duracao`). O log mostra cada `Id` informado ("video start reported"), como o vídeo foi reconhecido ("recognized by"), os campos do player nas três primeiras vezes ("player members") e se a legenda separada entrou.
- Strings em inglês também podem ser **chaves internas** em outras colunas (ex.: `Key` do `codetext` tem "Success"). Trocar uma chave faz o jogo travar logo após o login. Por isso a tradução é aplicada **por célula** (linha + coluna), nunca por valor. Para diagnosticar travamentos, leia o log do jogo em `%USERPROFILE%\AppData\LocalLow\kurogame\PGR\log\` (é só um arquivo em disco) e procure `XCode Key:... 不存在` e `XTextManager GetText error`.

## Arquitetura do projeto

O fluxo: **`textos/`** (EN + PT de cada texto, por categoria) → **lotes** para o que falta (memória, glossário e QA) → **`aplicar.py`** monta os bundles sobre os originais do jogo (`payload/` + `manifest.json`) → o **launcher** instala no jogo. Depois de uma atualização do jogo, **`atualizar.py`** renova o EN de `textos/`.

### Pasta `PGR/`

| Caminho | Função |
|---|---|
| `traducao.json` | Versão da tradução (`1.0`) e última versão do jogo traduzida (`7.0.0`, lida do `version.json` do jogo). `aplicar.py --gravar` atualiza `jogo`; o launcher compara com a versão instalada (veja `../AGENTS.md`) |
| `manifest.json` | Arquivos do pacote: `path`, `source`, `baseline_sha256` (original do jogo), `patched_sha256`, `blob` e `size`; `previous_files` (hashes já publicados, para atualizar por cima) e `indexes` (índices do jogo validados). Gerado por `aplicar.py`. O launcher só aceita o manifest com o SHA-256 fixo no código |
| `glossario.json` | Glossário (formato comum, `../common/glossario.py`). É a fonte: edite à mão e rode `lotes.py glossario` (ou `estado`) para regravar a seção 2 do `TRANSLATION_GUIDE.md` |
| `AGENTS.md` | Instruções deste jogo para agentes (as gerais ficam em `../AGENTS.md`) |
| `TRANSLATION_GUIDE.md` | Guia de tradução, nas 12 seções padrão (com a linha do tempo em 3.1), e o glossário de interface (apêndice A) |
| `README.md` | Notas para quem usa o pacote (vai no ZIP do release como `LEIA-ME.md`) |
| `ROADMAP.md` | Etapas em ordem de prioridade (inclui a revisão por contexto por capítulo), o progresso de cada uma e o mapa por arquivo e por tabela (as partes de progresso são geradas por `lotes.py estado`) |

### `textos/` — a fonte da tradução

Cada arquivo JSON agrupa containers do jogo; cada linha do jogo ocupa uma linha do arquivo:

```json
{
  "assets/temp/bytes/client/movie/movies/moviezx00101ba.tab.bytes": {
    "_nome": "A Brief Transit",
    "4": {"_quem": "Lucia", "_tipo": "301", "Params[2]": ["Next, we'll be reliving…", "Agora vamos reviver…"]}
  },
  "prefab:document/matrix/3f00a04bc7886d9e.uab": {
    "-9184739839088979159": {"m_Text": ["Confirm", "Confirmar"]}
  }
}
```

- Chave do container: caminho da tabela, ou `prefab:<bundle>` para textos fixos de telas. Chave da linha: a 1ª coluna (Id) ou `#posição` se ela não for única; nos prefabs, o `path_id`.
- `[EN, PT]`: PT `null` = falta traduzir; PT igual ao EN = mantido em inglês de propósito. Chaves com `_` são informação (`_quem`, `_tipo`, `_nome`, `_antes` = PT anterior a uma mudança do EN) e não vão para o jogo.
- Pode editar o PT à mão (o EN não). Para traduzir em quantidade, use `lotes.py`.

| Pasta | Conteúdo |
|---|---|
| `historia/<NN grupo>/<NNN capítulo>.json` | Cenas por grupo e capítulo, na ordem do menu Arquivo > História do jogo (principal, oculta, Floating Record, extras, interlúdios, eventos, colaborações…) |
| `historia/Afinidade/<personagem>.json` | Histórias de afinidade |
| `historia/Outras/`, `historia/Sem capitulo/`, `historia/resumos.json` | Cenas de modos especiais, cenas sem capítulo no jogo (por prefixo) e resumos/palavras-chave da história |
| `interface/` | Tabelas de interface (`text.json`: menus, mensagens, erros do servidor) e `telas/<grupo>.json` (textos fixos das telas, por grupo de prefab) |
| `personagens/`, `itens/`, `missoes/`, `combate/`, `tutoriais/`, `arquivo/` | Tabelas do jogo por assunto (um arquivo por pasta do jogo: `itens/item.json`, `missoes/task.json`…) |
| `modos/` | Eventos e modos de jogo (teatros, mundo aberto, dormitório…) |
| `videos/legendas.json` | Legendas em inglês gravadas nos próprios vídeos (blocos `@SBT`), extraídas por `legendas_video.py`: container `video:External/Video<...>/<nome>.usm`, `_nome` (título), `_ids` (os `Id` da `VideoConfig` que tocam o vídeo) e uma linha por fala com `_tempo` (`início-fim`, em segundos) e `Text`. Traduza por lotes; o `aplicar.py` gera os TSV de `PGR-PTBR/Legendas/` (veja "Legendas gravadas nos vídeos") |
| `videos/desenhadas.json` | Legendas em inglês desenhadas na imagem dos vídeos (sem `@SBT`), lidas por OCR por `legendas_desenhadas.py`, no mesmo formato de `videos/legendas.json`. O OCR pode errar letras ou ler letreiros que não são fala: corrija o EN só aqui, à mão, antes de traduzir (o extrator mantém o PT das falas com o mesmo EN), ou deixe o PT igual ao EN |
| `legendas/<Id>.tsv` | Legendas dos vídeos, uma por `Id` da `VideoConfig` (veja "Vídeos e legendas"), instaladas em `PGR-PTBR/Legendas/`. UTF-8 com quebra LF; a 1ª linha é `# PGR PT-BR \| <título> \| VideoConfig <Id>` e as demais `início<TAB>fim<TAB>texto`, em segundos, em ordem e sem sobreposição. Ficam fora dos lotes (não há EN ao lado): edite o TSV com a ferramenta de edição de arquivos, sem mexer nos tempos, e ponha cada arquivo novo em `traducao/indice.json` ("legendas"). O `qa.py` completo (ou `qa.py legendas`) confere formato, tempos, índice, acentos e variantes do glossário (tipo `legenda`) |

### Outras pastas

| Pasta | Função |
|---|---|
| `payload/objects/<sha256>.<ext>` | Arquivos traduzidos que o launcher copia para o jogo (gerados por `aplicar.py`) |
| `recursos/` | O que não é texto e entra no pacote como está: uma imagem traduzida (`.resS` de um bundle), os scripts dos players de vídeo que mostram as legendas (o comum e os dois painéis do mundo aberto) e um arquivo de fonte; `indice.json` diz onde cada um vai |
| `traducao/` | `indice.json` (em que bundle está cada tabela; legendas → bundle de referência), `alvos.json` (tabelas/colunas e prefabs que se traduzem fora das cenas e da interface), `montagem.json` (impressão de cada bundle montado, para não remontar o que não mudou), `atualizacao.json` (o que `atualizar.py` mudou), `lotes/` (lotes abertos) e `qa.json` |
| `extracao/` | Extração completa do jogo em inglês (tabelas em CSV, `.lua`, textos) com `_mapa.json` (container → bundle). Fonte de contexto, do mapa de capítulos e de `atualizar.py` |
| `contexto/` | Revisão por contexto: `varredura.json`, `generos.json`, `falas_batalha.json` (falas de batalha por capítulo, de `falas_batalha.py`), `por_linha/` (correções por capítulo, cenas e falas de batalha), `resumos/` (resumo de cada capítulo revisado: enredo, personagens e notas de tradução) e `por_linha_parcial/` (correções dos agentes ainda não revisadas) |
| `auditoria/` | Resultado das auditorias do jogo instalado: tabelas (`auditoria.json`) e prefabs (`auditoria_ui.json`) |

### Scripts (`extrator/`)

**Formato do jogo**

| Arquivo | Função | Principais funções |
|---|---|---|
| `bundle_pgr.py` | Chave UnityCN e utilitários de bundle | `abrir(raw)` (prefixo Kuro + UnityFS; não procura dependências no disco), `arquivo_de(obj)`, `textassets(env)`, `BUNDLES_ALVO` |
| `unitycn.py` | Cifra UnityCN e remontagem de bundles | `Cifra`, `BundleCN.montar(nos)` (recompacta e recifra com os arquivos alterados) |
| `prefiltro.py` | Busca rápida de assinaturas sem o UnityPy | `primeiros_dados`, `tem_assinatura` |
| `tabela_binaria.py` | Leitura das tabelas `.tab.bytes` | `Tabela` (`valida`, `cabecalho`, `celulas`, `para_csv`), `Leitor`, `Coluna` |
| `editor_tabela.py` | Troca células de uma tabela sem mexer no resto | `substituir_celulas(buf, troca)` com `troca(linha, coluna, valor)`; `testar_ida_volta` |
| `extrair_textos.py` | Extração dos TextAssets em paralelo | `decode_text`, `lua_decrypt`, `_um_bundle`, `main`. Uso: `extrair_textos.py <StreamingAssets> extracao [--todos]` |

**Tradução**

| Arquivo | Função | Principais funções |
|---|---|---|
| `textos.py` | Biblioteca de `textos/`: leitura, gravação, regras de célula traduzível e categorias | `gravar`, `ler`, `todos`, `entradas`, `cenas`, `celula_alvo`, `traduzivel`, `eh_texto`, `chaves_linhas`, `ler_tabela` (também as cenas novas, por `ler_drama`), `eh_cena`, `nome_cena`, `mapa_cenas` (cena → capítulo), `destino` (container → arquivo) |
| `lotes.py` | Adaptador do PGR para o motor comum (`../common/lotes.py`): como ler e gravar `textos/` (arquivo > container > linha > coluna), grupos e áreas do mapa. Comandos: `resumo`, `estado` (progresso e mapa no `ROADMAP.md`), `glossario`, `novo <qtd> [prefixo]`, `revisar <qtd> [prefixo] --qa TIPO\|--busca REGEX\|--chaves [--sugerir]`, `ver <prefixo ou chave>`, `importar L####` (recusa PT corrompido e a branch `main`), `formatar`, e o próprio do PGR `importar-por-linha <arq>` | classe `PGR(L.Jogo)`, `JOGO`, `itens_com_pt` |
| `memoria.py` | Regras do PGR para a memória comum (`../common/memoria.py`: exato, modelo, manter): o que é variável e o que fica em inglês | `Memoria(pares)`, `manter_original`, `nomes_proprios` |
| `qa.py` | Checagens próprias do PGR (tags, Comandante neutro, ordem do inglês em "Kurono soldados", glossário pelo sentido: `ACEITA` traz as outras traduções certas de um termo, como "Support" = apoio, e `OMITE` os termos que podem virar pronome; inglês) sobre o motor de `../common/qa.py` → `traducao/qa.json` (fora do git); avisa de arquivos soltos e de `textos/` fora do formato | `verificar(en, pt, x)`; uso: `qa.py [prefixo]` ou `qa.py --lote L####` |

**Pacote**

| Arquivo | Função | Principais funções |
|---|---|---|
| `aplicar.py` | Monta o pacote a partir de `textos/` e `recursos/` sobre os originais do jogo, em paralelo e só nos bundles que mudaram; grava `payload/`, `manifest.json` e apaga blobs sem uso. Também grava as cenas novas (`gravar_drama`), zera no `matrixmanifest` o CRC dos bundles traduzidos e gera os TSV das legendas gravadas nos vídeos | `original` (lê o original, ou a cópia do launcher se o jogo estiver traduzido), `hashes_nossos`, `por_bundle`, `montar`, `matrix`, `zerar_crcs`, `manifestos_sem_crc`, `legendas_dos_videos`, `main` (`--gravar`, `--tudo`) |
| `atualizar.py` | Depois de uma atualização do jogo: EN novo, textos novos (também as cenas novas), índice de bundles e cenas movidas para o arquivo do capítulo certo. Reconhece como traduzido (e lê o original do backup) todo bundle com hash do manifest ou do diário do launcher (`aplicar.hashes_nossos`), inclusive os que já saíram do pacote. Uma cópia em `document/` que não é a do índice do jogo vale como removida, e os textos passam para a de `resource/`, que o jogo usa; o contrário também vale: um alvo de `alvos.json` gravado com a pasta errada é levado para a cópia em uso. Uma tela nova em `alvos.json` entra inteira. Nas cenas do formato novo, o PT segue o EN, não a posição na lista | `_ler_bundle` (worker), `mover_cenas`, `main` (`--gravar`) |
| `legendas_desenhadas.py` | Acha os vídeos com o inglês desenhado na imagem e grava as falas em `textos/videos/desenhadas.json`: decifra a imagem do `.usm` (máscara CRI), decodifica (PyAV, VP9 ou H.264), mede os pixels claros da faixa de baixo quadro a quadro, lê com o OCR do Windows (inglês) um quadro a cada três, junta as leituras parecidas numa fala e acerta início e fim pelo brilho. Fora os vídeos com fala em `@SBT` e os que têm legenda transcrita. `--ids 10241,...` mostra só esses (não grava); `--recortes <pasta fora do repositório>` grava um PNG da faixa por fala, para conferir o OCR. Requer `numpy`, `av` e os pacotes `winrt` (`requirements.txt`) e o idioma inglês do Windows. Leva minutos: rode em segundo plano | `mascaras`, `decifrar`, `pacotes`, `segundos`, `Ocr`, `falas`, `analisar` (worker), `main` (`--gravar`) |
| `legendas_video.py` | Extrai as legendas em inglês gravadas nos vídeos `.usm` (blocos `@SBT`) para `textos/videos/legendas.json`, mantendo o PT das falas com o mesmo EN; fora os vídeos sem `Id` na `VideoConfig` e os que já têm legenda transcrita. Lê cerca de 25 GB: rode em segundo plano | `legendas` (um `.usm`), `videos_do_manifesto`, `titulos`, `transcritas`, `main` (`--gravar`) |

**Auditoria e revisão por contexto**

| Arquivo | Função | Principais funções |
|---|---|---|
| `auditar.py`, `auditar_ui.py` | Comparam o jogo instalado com o original do backup do launcher: o que segue em inglês nas tabelas e nos prefabs (para escolher novos alvos). O `auditar_ui.py` também lista as telas em uso que estão fora de `textos/`: "100%" só conta o que está em `textos/`, então rode-o antes de publicar. Com `--gravar-alvos`, ele as acrescenta a `alvos.json` (depois, `atualizar.py --gravar`) | `comparar`, `eh_texto`, `ler_textos`, `em_uso`, `fora_do_mapa`, `_ler` |
| `varredura.py` | Procura erros que dependem de contexto nas cenas (gênero de quem fala, Comandante com gênero, "tu", "ela" para frame, incoerências) → `contexto/varredura.json` | `marcas`, `genero_palavra`, `main`; tabela `FIXOS` |
| `revisar.py` | Revisão por contexto por capítulo: itens da varredura e sugestões com as falas vizinhas e todas as falas de batalha do capítulo | `capitulos [prefixo]`, `capitulo "<arquivo>"`, `batalha-sem-capitulo [tabela]`, `<início> <qtd>` |
| `falas_batalha.py` | Liga cada fala de batalha (balões durante a fase, tabelas `fightmovietalknew`) ao capítulo: pela árvore de comportamento do combate que a mostra (`DoShowFightMovieTalkNew` → raiz → fase), pelo Id da fase no começo do Id da fala ou pelo rótulo de seção da tabela; fase → capítulo pelas cenas da fase. Grava `contexto/falas_batalha.json`; rode depois de `atualizar.py` (cerca de 20 s) | `comportamentos`, `capitulo_das_fases`, `gerar`, `carregar` |

## Fluxo para publicar uma nova revisão

1. Traduza ou corrija em `textos/`: à mão (só o PT) ou por lotes.
   - `python extrator/lotes.py novo 120 <pasta>` → o tradutor grava `traducao/lotes/L####_pt.json` → `python extrator/qa.py --lote L####` → `python extrator/lotes.py importar L####` (passo a passo na seção 10 do `TRANSLATION_GUIDE.md`).
   - Use um modelo forte para falas da história e um menor para erros, rótulos e itens.
   - Nunca mande textos para serviços externos de tradução (privacidade).
   - Correções de falas específicas (revisão por contexto): `python extrator/lotes.py importar-por-linha <arquivo>`.
   - Depois de importar: `python extrator/lotes.py estado` regrava o progresso e o mapa do que falta (por arquivo e por tabela) no `ROADMAP.md`.
   - Os scripts imprimem só contagens e gravam os detalhes em arquivo; leia o arquivo filtrando o que precisa.
   - Não crie scripts nem listas temporárias no repositório: consulte com `lotes.py ver` e corrija com `lotes.py revisar` (veja `../AGENTS.md`, "use as ferramentas").
2. `python extrator/qa.py` (ou com um prefixo) e revise `traducao/qa.json`.
3. `python extrator/aplicar.py "<pasta do jogo>"` (simulação) e depois `--gravar`. Só os bundles que mudaram são remontados; a primeira vez (ou `--tudo`) leva uns 30 min: rode em segundo plano.
4. Registre a mudança no `README.md` e publique pelo `../launcher/release.py` (`preparar pgr --versao <nova>`, `pacote pgr`, `publicar pgr`; `../AGENTS.md`, seção Release). Não é preciso mexer no launcher: ele aceita o pacote pelo catálogo assinado.

Depois de uma atualização do jogo: `extrair_textos.py "<jogo>/PGR_Data/StreamingAssets" extracao`, `atualizar.py "<jogo>" --gravar`, `legendas_video.py "<jogo>" --gravar`, `legendas_desenhadas.py "<jogo>" --gravar`, `falas_batalha.py`, traduza o que voltou a ficar pendente e siga do passo 2.

## Restrições

- **Não testar no jogo nem ler a memória do processo:** o PGR usa o anti-cheat ACE. Quem testa é o usuário.
- Não alterar a pasta do jogo diretamente; quem aplica é o launcher.
- Não executar pacotes de terceiros (ex.: `pgr-assets`); usar as ferramentas próprias de `extrator/`.
- Não crie backups no projeto (nem do manifest, nem do exe): use o git para voltar atrás.
- Mudar a versão de consulta ao GitHub (`Atualizacoes.VersaoAtual`) só em releases oficiais.

## Estado atual (jogo 7.0.0; publicada a v2.1.2)

- `textos/`: todos os 919.631 textos estão traduzidos (v2.1), inclusive as 45 cenas do formato novo e as legendas que o jogo já traz nos vídeos. O progresso por área está no `ROADMAP.md` (`lotes.py estado`).
- Revisão por contexto **em andamento** (`ROADMAP.md`, etapa 4): história principal, capítulos 00 a 34, e as histórias ocultas 01 a 16 revisadas e importadas (cada oculta se revisa junto com o capítulo principal de mesmo nome; as ocultas tinham muito mais erros que a varredura apontava: frases traduzidas palavra por palavra, verbos no plural para uma pessoa, rótulos fora do padrão); os resumos dos capítulos ficam em `contexto/resumos/` e devem ser lidos antes de revisar os seguintes. `varredura.py` ainda sinaliza cerca de 3 mil falas nos outros capítulos. Há 3.275 correções feitas por agentes em `contexto/por_linha_parcial/` (a–f), ainda não revisadas; depois de revisar, importe com `lotes.py importar-por-linha`.
- QA geral de 29/12/2026: horas, datas, ordinais, grafia, concordância e termos corrigidos em 1.005 textos. O que sobrou está no `ROADMAP.md`, etapa 2.
- **Vídeos sem legenda em PT:** 388 dos 485 da `VideoConfig`. O jogo não traz o texto dessas falas: é preciso transcrever o áudio com os tempos (veja "Vídeos e legendas"). A maioria não deve ter fala; pelos títulos, sem assistir aos vídeos, estes são os candidatos a conferir primeiro:
  - história e CGs de versão: `10065`, `10066`, `10071`, `10072`, `10076`, `10082`, `10104`, `10117`, `10128`, `10135`, `10136`, `10191`, `10195`, `10196`, `1017301`;
  - PVs e telas: `20004`, `20009`, `20011`, `10153`, `1015301`, `31000`, `10020`;
  - os da `bigworldvideoconfig` (14) e o da `concertvideoconfig` (1).
- A conferência no jogo, tela por tela, ainda não foi relatada.
- Decisões de estilo do usuário: seção 12 do guia.
