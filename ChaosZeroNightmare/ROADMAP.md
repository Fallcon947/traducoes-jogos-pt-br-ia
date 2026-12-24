# Roadmap — tradução PT-BR de Chaos Zero Nightmare

Este documento junta as etapas da tradução, em ordem de prioridade, e o progresso de cada uma. Formato, testes e
scripts estão em `AGENTS.md`; regras de estilo, glossário e o fluxo dos lotes, em `TRANSLATION_GUIDE.md`.

**Como usar.** Veja a % por área em [Progresso](#progresso) e escolha uma etapa com ⬜ ou 🔄. Para traduzir, pegue no
[Mapa por arquivo](#mapa-por-arquivo) os arquivos da área da etapa: o caminho de cada um é o prefixo de
`python extrator/lotes.py novo <qtd> <prefixo>`. Para pedir a um agente, use os modelos do `CONTRIBUTING.md`, seção 5,
com a etapa e os arquivos daqui.

**Partes geradas.** `python extrator/lotes.py estado` regrava o bloco "Progresso", a linha "Progresso" de cada etapa
e o "Mapa por arquivo"; não as edite à mão. O resto é escrito à mão. A linha de cada etapa diz, num comentário
HTML, quais caminhos de `textos/` ela cobre.

Etiquetas: ✅ feito · 🔄 em andamento · ⬜ não iniciado. O consumo estimado de tokens de cada etapa segue a tabela
"Consumo de tokens".

<!-- estado:inicio (gerado por lotes.py estado; não edite à mão) -->
## Progresso

Atualizado em 2026-12-24 por `python extrator/lotes.py estado`. O que falta, arquivo por arquivo, no [mapa](#mapa-por-arquivo) no fim deste documento.

**100,0% traduzido**: 182.473 de 182.473 textos (0 pendentes). Arquivos: 272 de 272 completos; faltam 0 (0 🔄 parciais e 0 ⬜ não iniciados).

| Área | % | Textos traduzidos | Pendentes | Arquivos ✅ / 🔄 / ⬜ | Arquivos faltando |
|---|---:|---:|---:|---:|---:|
| cenas | 100,0% | 16.792 / 16.792 | 0 | 36 / 0 / 0 | 0 |
| historia | 100,0% | 79.865 / 79.865 | 0 | 29 / 0 / 0 | 0 |
| interface | 100,0% | 13.041 / 13.041 | 0 | 96 / 0 / 0 | 0 |
| tabelas | 100,0% | 72.775 / 72.775 | 0 | 111 / 0 / 0 | 0 |
<!-- estado:fim -->

## Consumo de tokens

| Etiqueta | O que significa | Referência |
|---|---|---|
| **[mínimo]** | Só scripts ou decisões do usuário; a IA quase não lê texto | menos de ~20 mil tokens |
| **[pouco]** | Scripts + conferência de poucos textos | até ~60 itens a ler ou traduzir |
| **[médio]** | Um bloco de leitura ou tradução de tamanho normal | ~60 a 200 itens com contexto, ou algumas centenas de textos curtos |
| **[alto]** | Vários arquivos ou milhares de textos curtos | ~200 a 500 itens com contexto, ou alguns milhares de textos |
| **[muito alto]** | Grupos inteiros ou dezenas de milhares de textos; dividir em vários agentes e sessões | mais de ~500 itens com contexto, ou mais de ~5 mil textos |

Volume total (build 230, sem o legado): **182.473 textos**, cerca de 1,8 milhão de palavras em inglês. A tradução está
completa; o consumo daqui para a frente é de revisão e do que cada atualização do jogo trouxer.

---

# Tarefas contínuas

Se repetem a cada atualização do jogo, a cada lote ou a cada versão, e nunca "acabam".

## 1. Acompanhar o jogo (sempre que houver atualização) — [pouco]

O jogo atualiza pelo launcher da STOVE e troca o `manifest.ssra`. Quando o launcher de tradução acusar
"Original incompatível ou já modificado" ou o montador recusar o EN:

1. Restaurar a tradução pelo launcher, se estiver aplicada (o extrator também lê os originais do backup). **[mínimo]**
2. `python extrator/extrair_textos.py "<jogo>"` (simulação) e depois `--gravar`. EN igual mantém o PT; EN
   mudado volta a pendente e o PT antigo vai para `traducao/mudancas.json`; chaves removidas vão para
   `traducao/removidos.json`. **[mínimo]**
3. Rever `mudancas.json` (aproveitar o PT antigo quando a mudança for pequena) e traduzir o que ficou
   pendente com os lotes. Costuma ser **[pouco]**; um evento ou capítulo novo chega a **[médio]** ou **[alto]**.
4. Conferir se o formato mudou: o montador relê tudo e para se o `text.db`, os `story.db` ou o volume não
   baterem. Se parar, investigar antes de forçar (ver `AGENTS.md`). **[pouco]**
5. Publicar (etapa 3).

Última vez: build 230 (24/12/2026), já traduzido em `textos/`.

## 2. QA contínuo — [mínimo] por lote

- `qa.py --lote L####` antes de `lotes.py importar`, revisando o que for sinalizado.
- `qa.py` em todo `textos/` antes de cada pacote: corrigir pelo menos **marcas** (o montador recusa) e ficar de
  olho no **espaço do `text.db`** (acima de 100% da folga do legado, é preciso encurtar textos).
- Registrar na seção 4 do guia a voz de cada personagem na primeira cena importante dele.
- O QA dos PT novos ou alterados também roda na verificação automática de cada pull request (`../common/verificar_pr.py`).

## 3. Publicar cada versão — [mínimo]

- `python extrator/montar.py "<jogo>"` e `python ../launcher/release.py preparar czn --versao <nova>` (o launcher aceita o
  pacote pelo catálogo assinado, sem recompilar).
- `--jogo czn --verify` no jogo real (só leitura).
- Manter o `ChaosZeroNightmare/README.md` em dia (o release leva `manifest.json`, `payload/`,
  `traducao.json`, o README como LEIA-ME.md e, se houver, `icone.png`). Opcional: ícone em `icone.png` (senão, vem do exe do jogo).
- `python ../launcher/release.py pacote czn` e `publicar czn`; commitar `catalogo.json` e `catalogo.sig`.
- `Atualizacoes.VersaoAtual` só muda em release oficial.

Última vez: v0.10 (18/12/2026, build 210). A próxima será a primeira com 100% dos textos, para o build 230.

---

# Tarefas completáveis

Têm fim. Todos os textos estão traduzidos; falta a revisão por contexto.

## 4. Revisão por contexto da história principal — 🔄 faltam as partes 2 a 7 [muito alto], um capítulo por sessão

Reler cada capítulo com a main, as subs que saem dela e os textos de apoio do mapa juntos, gravando um resumo por
capítulo e corrigindo gênero, falas trocadas, vozes e glossário. Passo a passo na seção 11 do guia; ferramenta
`extrator/revisar.py`. Prioridades: o gênero do Comandante (seção 8 do guia, item 7), falas trocadas ou incompletas
(vistas na revisão do PR 31) e a voz de cada personagem.

Capítulo por capítulo, na ordem (`python extrator/revisar.py capitulos` mostra o que já foi feito):

| Parte | Capítulos | Falas (main + subs) | Estado |
|---|---|---:|---|
| `part2` | 06 a 08 | 2.561 | ⬜ |
| `part3` | 01 a 03 | 3.627 | ⬜ |
| `part4` | 01 a 03 | 4.545 | ⬜ |
| `part5` | 01 a 03 | 5.167 | ⬜ |
| `part6` | 00 a 03 | 6.993 | ⬜ |
| `part7` | 01 | 1.476 | ⬜ antes, incluir em `PARTES` de `extrator/revisar.py` |

Atualize a coluna "Estado" a cada capítulo revisado (🔄 com os capítulos feitos) e tire a linha quando a parte terminar.

Leia os resumos dos capítulos anteriores (`contexto/resumos/<parte>/`) antes de cada bloco. A `story_main_part1` (versão
antiga da parte 1) fica de fora.

## 5. Revisão por contexto das demais histórias — ⬜ não iniciada [muito alto]

Depois da história principal, no mesmo modelo, por arquivo de `historia/`: Trauma Codes, aconselhamento, eventos, amizade,
visitas e mensagens. As secundárias (`story_sub_*`) entram junto com a história principal, na etapa 4.

---

<!-- mapa:inicio (gerado por lotes.py estado; não edite à mão) -->
# Mapa por arquivo

Gerado por `python extrator/lotes.py estado` em 2026-12-24; não edite à mão. Cada área com pendências lista os arquivos que faltam, os maiores primeiro: ✅ completo · 🔄 parcial (com a % traduzida) · ⬜ não iniciado. "Pendentes" conta textos sem PT. As áreas completas só aparecem na tabela de [Progresso](#progresso).

O legado (`textos/legado/`) fica de fora: o jogo não usa esses textos. Para traduzir um arquivo: `python extrator/lotes.py novo <qtd> <arquivo>`.

✅ Todos os 272 arquivos completos.
<!-- mapa:fim -->
