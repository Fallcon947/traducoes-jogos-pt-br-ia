# AGENTS.md — Traduções PT-BR (multijogo)

Este projeto traduz vários jogos para o português do Brasil e instala todos pelo mesmo launcher (`TraducoesPTBR.exe`).
Cada jogo tem uma pasta própria, com suas instruções; o que serve a mais de um jogo fica em `common/`.

- Responda e documente em **português do Brasil**. Termos técnicos, comandos e identificadores ficam no original.
- Antes de trabalhar num jogo, leia o `AGENTS.md` e o `TRANSLATION_GUIDE.md` da pasta dele (estrutura em "Estrutura de cada jogo").

## Estrutura

| Caminho | Função |
|---|---|
| `TraducoesPTBR.exe` | Launcher compilado. Lista os jogos, detecta a pasta e a versão de cada um, baixa o pacote da tradução pelo catálogo, aplica com backup e restaura |
| `launcher/src/` | Código do launcher (C#, WinForms, .NET 4), um arquivo por assunto: `Modelo.cs` (manifest, diário, `Jogo`), `Jogos.cs` (jogos e leitura da versão instalada), `Situacao.cs` (estado de cada jogo e textos da tela), `Catalogo.cs` (catálogo assinado e chave pública), `Pacotes.cs`, `Installer.cs` (aplicar, backup, restaurar), `Atualizacoes.cs` (`VersaoAtual`), `Deteccao.cs`, `Visual.cs` (cores, botões, cartões) e `TraducoesPTBR.cs` (janela e linha de comando) |
| `launcher/assets/` | Ícone do launcher (controle de videogame com balão "PT"): `launcher.ico`, embutido no exe, e `launcher-icon.png`, gerados por `gerar_icone.py` (Pillow: `python gerar_icone.py launcher-icon.png launcher.ico`) |
| `PGR/` | Punishing: Gray Raven — todos os textos traduzidos (jogo 7.0.0; a v1.9.2, publicada, tem 88,6%), com a história principal e as ocultas revisadas por contexto até o capítulo 34 |
| `ChaosZeroNightmare/` | Chaos Zero Nightmare — todos os textos traduzidos (interface, cenas, histórias e tabelas), com a parte 1 da história principal revisada por contexto |
| `CONTRIBUTING.md` | Como colaboradores traduzem com agentes de IA (lotes, QA, branch e pull request, sem fork) |
| `common/` | Código compartilhado: o motor dos lotes e do QA, memória de tradução, glossário, integridade, estado e a verificação dos PRs (`common/README.md`) |
| `docs/` | Página do projeto no GitHub Pages (`https://fallcon947.github.io/traducoes-jogos-pt-br-ia/`, servida da pasta `docs/` da `main`): botão de download do launcher e um card por jogo, em ordem alfabética, com o ícone (`<Pasta>/icone.png`), a % traduzida e a data da última atualização; clicar no card troca os cards pelo detalhe do jogo (endereço `#<Pasta>`): versão, novidades, etapas, progresso por área e versões publicadas. Sem build: o `app.js` lê na hora o `README.md` da raiz (tabela "Jogos"), o `catalogo.json`, o `ROADMAP.md` e o `README.md` de cada jogo, e a API de releases (tag `v*`). Um jogo novo aparece sozinho pela linha dele na tabela "Jogos". Teste local: sirva a raiz e abra `docs/index.html?base=/` |
| `tests/` | Testes automáticos (`python -m unittest discover -s tests`, só biblioteca padrão) |
| `.github/` | Verificação automática dos pull requests (`workflows/verificar-pr.yml`) e o modelo de descrição do PR |
| `launcher/release.py` | Compila o launcher, confere e monta os ZIPs dos releases e assina o catálogo (seção Release) |
| `catalogo.json`, `catalogo.sig` | Catálogo dos pacotes publicados e sua assinatura; o launcher lê os dois da branch main |

Os scripts de cada jogo derivam os caminhos da própria pasta (`RAIZ` = pasta acima de `extrator/`).
Rode-os a partir da pasta do jogo, por exemplo `cd PGR; python extrator/lotes.py resumo`.

## Estrutura de cada jogo (padrão)

Todo jogo segue o mesmo esqueleto. Os nomes de documentos são em inglês e iguais em todas as pastas; o conteúdo é em português. Um jogo novo começa por esta lista.

**Documentos** (só estes quatro, todos na raiz da pasta do jogo):

| Arquivo | Para quem | Conteúdo |
|---|---|---|
| `README.md` | Jogadores | Progresso (bloco gerado, com links para o roadmap e o mapa), o que está traduzido, como instalar, mudanças por versão, pontos para revisão. Vai no ZIP do release como `LEIA-ME.md`, com os links relativos trocados por endereços do GitHub |
| `AGENTS.md` | Agentes e desenvolvedores | Seções nesta ordem: idioma e escopo; regras de tradução (resumo); como o jogo guarda os textos; arquitetura do projeto (pasta, `textos/`, outras pastas, scripts); fluxo para publicar; restrições; estado atual; histórico (testes, pesquisa) |
| `TRANSLATION_GUIDE.md` | Quem traduz ou revisa | As 12 seções padrão, na ordem de "Guia de tradução" abaixo, e apêndices, se houver (ex.: glossário de interface) |
| `ROADMAP.md` | Todos | Etapas em ordem de prioridade e o progresso da tradução: o bloco "Progresso", a linha de progresso de cada etapa e o "Mapa por arquivo" (✅ 🔄 ⬜, %) são gerados por `lotes.py estado`. Mesmas seções nos dois jogos ("Roadmap" abaixo) |

**Guia de tradução.** O `TRANSLATION_GUIDE.md` de todo jogo tem as mesmas seções, com os mesmos números e títulos, para que um agente ache a mesma coisa no mesmo lugar em qualquer jogo. O cabeçalho diz de onde veio o material. Uma seção sem conteúdo no jogo fica com uma linha dizendo por quê (ex.: "ainda não há revisão por contexto"); o que só vale para um jogo entra como subseção (ex.: 2.6, 3.1).

| Seção | Conteúdo |
|---|---|
| 1. Regras gerais | Regras numeradas: marcações, gênero do protagonista, concordância com quem fala, nomes próprios, tratamento, narração, tom |
| 2. Glossário | Gerada de `glossario.json` (veja "Glossário" abaixo): como usar, o que entra, formato, como mudar e a tabela de termos |
| 3. Cenário e premissa | Resumo do mundo, das facções e dos conceitos; subseção com a linha do tempo, se houver |
| 4. Personagens e vozes | Tabela com a voz de cada personagem (gênero e papel ficam no glossário) |
| 5. Marcações | Tabela das marcações do jogo (exemplo e regra) e a regra de não acrescentar marcas |
| 6. Tamanho e espaço | Limites de bytes ou de tela e o que o QA sinaliza |
| 7. Interface | Convenções de botões, menus, missões e mensagens |
| 8. Erros recorrentes | Erros já vistos nas traduções, alvo da revisão |
| 9. Onde consultar contexto | Arquivos do projeto e fontes externas (em conflito, vale o texto do jogo) |
| 10. Fluxo de trabalho: tradução por lotes | Comandos de `lotes.py` e `qa.py`, do lote à importação, e a correção do que já foi traduzido |
| 11. Revisão por contexto | Revisão das falas já traduzidas, capítulo a capítulo |
| 12. Decisões do usuário | Decisões de estilo e de termos que não cabem numa linha do glossário |

**Roadmap.** O `ROADMAP.md` de todo jogo tem as mesmas partes, na mesma ordem. Ele junta as etapas (escritas à mão) e o progresso (gerado por `lotes.py estado`; não edite à mão):

| Parte | Conteúdo |
|---|---|
| Cabeçalho | Título, "Como usar" (escolher uma etapa e os arquivos dela no mapa; pedir a um agente pelo `CONTRIBUTING.md`, seção 5), as partes geradas e as etiquetas |
| `## Progresso` | Gerado, entre `<!-- estado:inicio ... -->` e `<!-- estado:fim -->`: % total e a tabela por área |
| `## Consumo de tokens` | Escala [mínimo] a [muito alto], igual nos dois jogos |
| `# Tarefas contínuas` | Sempre estas, com estes números: 1. Acompanhar o jogo, 2. QA contínuo, 3. Publicar cada versão. Por decisão do usuário, o teste no jogo não é uma etapa |
| `# Tarefas completáveis` | Só as etapas que faltam, a partir da 4, cada uma com "título (caminhos) — estado [consumo]". Por decisão do usuário, uma etapa concluída sai do roadmap, sem lista de concluídas (o histórico fica no git), e as seguintes são renumeradas |
| `# Mapa por arquivo` | Gerado, entre `<!-- mapa:inicio ... -->` e `<!-- mapa:fim -->`, no fim: cada área com pendências e seus arquivos (no PGR, também as tabelas), os maiores primeiro |

Cada etapa de tradução tem, logo abaixo do título, uma linha de progresso: `<!-- etapa: <prefixos> --><!-- /etapa -->`, com os caminhos de `textos/` que ela cobre, separados por espaço (`!caminho` exclui). O `estado` preenche entre os dois marcadores a % e os pendentes desses arquivos. Uma etapa nova de tradução já entra com essa linha.

Não crie outros `.md` de instruções (notas, instruções por tarefa, glossários em markdown): acrescente uma seção ao documento certo acima. Arquivos `.md` que são dados (ex.: `PGR/contexto/resumos/`, resumos de capítulos) são permitidos.

**Pastas e arquivos de dados:**

| Caminho | Conteúdo |
|---|---|
| `extrator/` | Scripts do jogo. Obrigatórios: `lotes.py` e `qa.py` (mesmos comandos nos dois jogos, tabela "use as ferramentas"), o extrator do EN e o montador do pacote |
| `textos/` | A fonte da tradução: JSON com `[EN, PT]` por texto, em subpastas por assunto. PT `null` = pendente; PT igual ao EN = mantido em inglês |
| `traducao/` | Dados de trabalho: `lotes/` e `qa.json` (fora do git) e os relatórios do extrator e do montador |
| `extracao/` | Extração do jogo em inglês ou o registro dela (`info.json`); o que for grande fica fora do git |
| `payload/` | Gerado pelo montador; fora do git (vai no ZIP) |
| `manifest.json`, `traducao.json` | Pacote para o launcher e versões (seção Launcher) |
| `glossario.json` | Glossário no formato de `common/glossario.py` (veja "Glossário" abaixo) |
| `icone.png` | Ícone do jogo, quadrado: no cartão do launcher e na página do projeto. PGR e CZN usam o ícone embutido no executável do jogo |

**Glossário.** Todo jogo segue o mesmo padrão:

- `glossario.json` é a fonte. A seção 2 do `TRANSLATION_GUIDE.md` é gerada dele por `lotes.py glossario` (o `estado` também roda), entre os marcadores `<!-- glossario:inicio ... -->` e `<!-- glossario:fim -->`; não edite a tabela à mão.
- Cada termo tem os campos `termo`, `traducao`, `categoria`, `genero` (`m`, `f` ou `null`), `notas`, `variantes` (formas erradas já vistas no PT, que o QA aponta) e `status` (`aprovado` ou `proposta`). Opcionais: `contexto` (em que caso a tradução vale), `traduzir: false` (fica em inglês) e `maiusculas: true` (casa só a grafia exata). As categorias e a validação estão em `common/glossario.py`.
- Uma palavra com mais de um sentido tem **uma entrada por sentido**, com o mesmo `termo` e o `contexto` preenchido em todas (ex.: "Order": Ordem, a organização; Pedir, comida ou café). O QA aceita a tradução de qualquer uma delas.
- O glossário cobre: tratamento e títulos; todos os personagens com fala (nome, gênero para a concordância e quem são); facções, lugares e conceitos do mundo; modos e sistemas; combate e atributos; termos de interface que se repetem.
- Termo novo entra como `proposta`; só o usuário o passa a `aprovado`, e a decisão vai para o guia.
- O guia de cada jogo traz, além do glossário: regras gerais, cenário, personagens e vozes, interface, erros recorrentes, onde consultar contexto e o fluxo dos lotes.

Pastas próprias de um jogo (no PGR, `contexto/`, `auditoria/` e `recursos/`; no CZN, `referencias/`) ficam documentadas na seção "Outras pastas" do `AGENTS.md` dele.

## Python

Um só Python para o projeto todo: o **3.14**, que traz `compression.zstd` (CZN) e roda o UnityPy 1.25.4 (PGR). As dependências estão em `requirements.txt`:

```powershell
py -3.14 -m venv venv
```

```powershell
venv\Scripts\python.exe -m pip install -r requirements.txt
```

O `venv/` fica na raiz, fora do git. Ative-o (`venv\Scripts\Activate.ps1`) e use `python`, ou chame `..\venv\Scripts\python.exe` de dentro da pasta de um jogo. Traduzir lotes e rodar o QA só usa a biblioteca padrão.

## Configuração local e git

Nada que dependa da máquina fica no código: as pastas dos jogos vêm de argumento ou de variável de ambiente.

- Copie `.env.example` para `.env` na raiz e preencha `CZN_JOGO` e `PGR_JOGO` (e, para publicar releases, `CATALOGO_CHAVE_PRIVADA`). O `.env` não vai para o git; quem lê é `common/ambiente.py` (uma variável já definida no ambiente tem prioridade).
- Os scripts do CZN usam `CZN_JOGO` quando a pasta não vem como argumento (`ChaosZeroNightmare/extrator/config_jogo.py`).
- Os scripts do PGR recebem a pasta como argumento. No PowerShell: `python extrator/aplicar.py "$env:PGR_JOGO"`.
- Ficam fora do git (`.gitignore`):
  - extrações;
  - `payload/` e o exe compilado (vão no ZIP do release);
  - arquivos binários do jogo (`*.resS`, `*.uab`), incluindo os de `PGR/recursos/`;
  - código de terceiros em `ChaosZeroNightmare/referencias/`.

  Para montar o pacote do PGR, copie de um release os arquivos de `PGR/recursos/` listados em `indice.json` (os `.resS` e os scripts `.lua.bytes` dos players de vídeo).
- Não escreva caminhos da sua máquina, nomes ou e-mails em código, documentação ou commits. Os commits deste repositório usam a identidade local configurada nele (`git config user.name` e `user.email`), não a global.

## Launcher

Cada jogo é uma entrada `Jogo` na classe `Jogos` do launcher, com estes campos:

- nome, plataforma (Steam, STOVE...), pasta do pacote, executável, processo e pasta de dados;
- SHA-256 fixo do `manifest.json`;
- nome da pasta de backup;
- função de detecção da pasta do jogo (`Deteccao`) e função que lê a versão do jogo instalado (`Versoes`).

Todos os jogos seguem o mesmo padrão; nenhum tem textos, cores ou botões próprios. Os textos da tela saem de `Textos`, e cada pacote traz o seu `<Pasta>/traducao.json`:

| Campo | Conteúdo |
|---|---|
| `traducao` | versão da tradução (PGR `1.0`, CZN `0.1`); muda à mão, a cada release |
| `jogo` | última versão do jogo traduzida, no formato que `Versoes` lê da instalação (PGR `7.0.0`, do `version.json`; CZN `build 196`, do cabeçalho do `manifest.ssra`) |
| `atualizado_em` | data em que `jogo` foi gravado |
| `conteudo` | uma linha sobre o que está traduzido |

Os montadores (`PGR/extrator/aplicar.py --gravar` e `ChaosZeroNightmare/extrator/montar.py`) gravam `jogo` e `atualizado_em` por `common/traducao.py`.

A tela inicial mostra um cartão por jogo, em ordem alfabética, com:

- o ícone: enquanto o launcher procura a pasta do jogo, o `<Pasta>/icone.png` em preto e branco com um anel de carregamento; achada a pasta, o ícone do exe do jogo instalado, colorido (sem exe, o `icone.png` colorido); sem pasta, fica o preto e branco;
- a versão instalada do jogo;
- a compatibilidade com a tradução: em verde, se a versão instalada é a de `traducao.json` e os índices de recursos conferem com o `manifest.json`; em amarelo, se o jogo mudou e é preciso esperar uma nova versão da tradução;
- a data da última atualização da tradução ("Atualizada em 08/12/2026"), do `atualizado_em` do pacote.

Clicar num cartão abre a tela do jogo, com:

- a versão da tradução e a data da última atualização dela ("v0.3 (atualizada em 08/12/2026)"): o `atualizado_em` do `traducao.json`, que o catálogo repete em cada entrada;
- a pasta;
- o que está traduzido;
- os botões **Aplicar tradução**, **Restaurar original** e **Ajuda**;
- o status.

**Restaurar original** restaura pelo backup (um arquivo que o jogo trocou ou apagou depois da instalação fica como está: repor um apagado deixaria uma cópia antiga que o jogo não usa) ou, se a tradução não estiver aplicada, confere os originais. Com a tradução aplicada, pede confirmação antes. Ao terminar, guarda o backup usado numa pasta `<BackupName>-restaurado-<data>`, apaga as de restaurações anteriores (só fica a mais recente) e diz quantos arquivos voltaram ao original e quantos o jogo já tinha atualizado. **Aplicar tradução** e **Restaurar original** mostram uma barra com a porcentagem (`BarraProgresso`). Não há seletor de idioma nem imagem de fundo. Os botões são desenhados pelo launcher (`BotaoPlano`) para o texto ficar legível também quando desabilitado.

### Pacotes: locais ou baixados

O launcher procura o pacote de cada jogo em três lugares (`Pacotes.Candidatos`):

1. **Pasta ao lado do exe** (`<Pasta>/manifest.json`, como no repositório ou num ZIP completo). Vale se o SHA-256 do manifest estiver no catálogo baixado ou no `catalogo.json` assinado ao lado do exe (o do repositório, regravado por `release.py pacote`) e se o `payload/` tiver todos os arquivos do manifest no tamanho certo. Um repositório atualizado sem remontar o pacote (manifest novo, payload antigo) é ignorado, e o launcher usa o pacote baixado. `Jogo.ManifestSha256` é só uma reserva e não precisa mudar a cada release: depois do `pacote`, o launcher do repositório já aceita o pacote novo, sem recompilar.
2. **Pacote já baixado**, em `%LocalAppData%\TraducoesPTBR\pacotes\<id>\<versão>\`. Fica só a versão mais recente de cada jogo.
3. **Entrada do catálogo ainda não baixada.** **Aplicar tradução** baixa o ZIP do release, confere tamanho e SHA-256, extrai só dentro da pasta de cache e confere o manifest.

`Pacotes.Escolher` fica com o pacote feito para a versão instalada do jogo (o mais novo, se houver mais de um). Sem nenhum feito para ela, pega o mais novo de todos. Num empate, prefere o que já está no disco.

O catálogo vem de `https://raw.githubusercontent.com/Fallcon947/traducoes-jogos-pt-br-ia/main/catalogo.json`, mais o `.sig` ao lado. O launcher:

- confere a assinatura RSA com a chave pública embutida (`Catalogos.ChavePublica`, gravada por `release.py chave`) e descarta um catálogo com assinatura inválida;
- guarda o último catálogo válido em `%LocalAppData%\TraducoesPTBR\`; sem conexão, usa esse e os pacotes locais;
- aceita a variável `TRADUCOES_PTBR_CATALOGO` para trocar o endereço, em testes com servidor local. A assinatura continua obrigatória.

Assim, uma tradução nova sai sem recompilar o launcher: basta publicar o release e o catálogo assinado.

O motor (`Installer`) é o mesmo para todos: confere o manifest, faz backup dos originais em `<jogo>/<BackupName>`, mantém um diário e copia `payload/objects/<sha256>`. Entradas com `ranges` gravam só trechos de arquivos grandes e guardam no backup só os trechos originais (usado nos volumes do CZN; veja "Gravação por trechos" em `ChaosZeroNightmare/AGENTS.md`).

**Atualizar por cima.** Uma versão nova da tradução se aplica sobre outra já instalada, sem restaurar antes. O arquivo do jogo é aceito quando é o original, a versão do pacote, um hash de `previous_files` ou a tradução que o próprio launcher gravou antes: o `patched_sha256` do diário, sobre o mesmo original (`baseline_sha256`) que o pacote novo espera. Nos arquivos por trechos com outros trechos, os trechos antigos voltam do backup, e o backup é refeito com os trechos da versão nova. Arquivo mexido por terceiros continua recusado. Um arquivo que a versão nova não traduz mais (saiu do manifest) volta ao original pelo backup, se ainda tiver a tradução antiga, e sai do diário; se o jogo já o trocou, fica como está.

Linha de comando: `TraducoesPTBR.exe [--jogo <id>] --verify|--apply|--baixar|--restore|--validate-restore|--detectar <pasta> [saida]`. `--apply` e `--baixar` baixam o pacote se preciso; `--verify` usa só o que já estiver no disco.
Sem `--jogo`, usa `pgr`. Também aceita `--consultar-atualizacoes <saida>` e `--preview` (grava `launcher-procurando.png`, antes de achar as pastas, `launcher-inicio.png` e um `launcher-jogo-<id>.png` por jogo ao lado do exe; ficam fora do git).

Para compilar (todos os `launcher/src/*.cs`, com o `csc.exe` do .NET Framework 4 que vem no Windows):

```powershell
python launcher/release.py compilar
```

O projeto não guarda backups (nem do exe, nem do manifest, nem de `textos/`): o histórico do git cumpre esse papel. O único backup é o que o launcher faz dos originais dentro da pasta do jogo, necessário para restaurar.

### Como adicionar um jogo

1. Crie a pasta `<Jogo>/` com o esqueleto de "Estrutura de cada jogo": os quatro documentos (copie as seções do `AGENTS.md`, do `TRANSLATION_GUIDE.md` e do `ROADMAP.md` de um jogo existente), `extrator/` com `lotes.py` e `qa.py`, e `textos/`. O `lotes.py` é uma subclasse de `common.lotes.Jogo` (como ler, gravar e listar os textos; veja os dois jogos) e o `qa.py` chama `common.qa.main` com as checagens próprias. Inclua o jogo na lista do `CLAUDE.md` e um passo para ele em `.github/workflows/verificar-pr.yml`.
2. Gere `<Jogo>/manifest.json` e `<Jogo>/payload/` no mesmo formato do PGR (veja `PGR/extrator/aplicar.py`). Quando dois jogos usarem a mesma função, mova-a para `common/`.
3. Crie `<Jogo>/traducao.json` (campos acima) e faça o montador gravar `jogo` com `common/traducao.py`.
4. Adicione `public static readonly Jogo X = new Jogo {...}` em `Jogos` e inclua-o em `Jogos.Todos`. Escreva também o `CandidatosX()` em `Deteccao` e o leitor da versão instalada em `Versoes`, no mesmo formato do campo `jogo`.
5. Acrescente o jogo à tabela "Jogos" do `README.md` da raiz, no formato das linhas existentes: a célula "Traduzido" leva o marcador `<!-- progresso:<Pasta> -->`, que o `lotes.py estado` usa para gravar a %, e "Detalhes" leva os links relativos para o README, o roadmap e o mapa do progresso.
6. Opcional: ponha um ícone quadrado em `<Jogo>/icone.png`. Sem ele, o launcher usa o ícone do executável do jogo instalado (ou as iniciais do nome).
7. Recompile (`release.py compilar`), rode `--preview` para conferir as telas e teste com `--jogo <id> --verify` (só leitura).

## Traduzir e corrigir: use as ferramentas, não escreva scripts

Os comandos de cada jogo cobrem o trabalho de tradução. **Não crie scripts, listas ou dumps** (`.py`, `.ps1`, `.txt`, `.json` avulsos) no repositório para traduzir, consultar ou corrigir textos. Uso, a partir da pasta do jogo:

| Para | Comando |
|---|---|
| Ver quanto falta | `python extrator/lotes.py resumo` (por pasta, na tela) |
| Atualizar o mapa do progresso | `python extrator/lotes.py estado`: regrava no `<Jogo>/ROADMAP.md` o bloco "Progresso", a linha de progresso de cada etapa e o "Mapa por arquivo" (cada arquivo de `textos/` com pendências, 🔄 parcial com % ou ⬜ não iniciado; no PGR também por tabela), e põe a % traduzida no `README.md` do jogo e na linha dele no `README.md` da raiz. Rode depois de importar lotes e commite os arquivos alterados |
| Consultar textos (contexto, um termo, uma área) | `python extrator/lotes.py ver <prefixo ou chave> [--pendentes\|--traduzidos] [--busca REGEX]` |
| Traduzir pendências | `lotes.py novo <qtd> <prefixo>` → grave `traducao/lotes/L####_pt.json` → `qa.py --lote L####` → `lotes.py importar L####` |
| Traduzir só parte de um arquivo | `lotes.py novo <qtd> <prefixo> --busca REGEX`: só as pendências cuja chave ou EN casa com a expressão (ex.: `--busca "story_map\|main_story"`) |
| Traduzir só o que uma atualização do jogo trouxe | `lotes.py novo <qtd> [prefixo] --desde COMMIT`: só as pendências novas ou com EN alterado desde o commit (ex.: o anterior ao do extrator); as que já estavam pendentes ficam de fora |
| Corrigir o que o QA sinalizou | `python extrator/qa.py` → `lotes.py revisar <qtd> --qa <tipo>` → grave só os ids que mudam no `_pt.json` → `qa.py --lote` → `importar` |
| Corrigir acentos corrompidos | `lotes.py revisar <qtd> --qa acento --sugerir` (ou `--busca REGEX --sugerir`): a ferramenta já grava no `_pt.json` o que resolveu ("Puni??o" → "Punição", " ? " → "à", "—" ou "é"); confira, corrija à mão só o que ela listar e importe |
| Corrigir textos já traduzidos por busca | `lotes.py revisar <qtd> [prefixo] --busca REGEX` (ou `--chaves k1,k2`) |
| Trocar um termo em muitos textos | `lotes.py revisar <qtd> [prefixo] --regras traducao/lotes/regras.json [--desde origin/main]`: aplica uma lista de `[regex do EN, regex do PT, substituição]` e já grava no `_pt.json` só os textos que mudam (com `--desde`, só os que o branch traduziu); confira os exemplos de cada regra, rode `qa.py --lote` e importe. Cuide da concordância com regras próprias ("do Medidor" → "da Barra") |
| Corrigir um texto só | edite a linha em `textos/` com a ferramenta de edição de arquivos (o EN nunca) e rode `qa.py` |
| Consertar o formato de `textos/` | `python extrator/lotes.py formatar` |
| Conferir o branch antes do PR | `python ../common/verificar_pr.py`: a mesma verificação que roda no PR (abaixo) |

Os comandos e as mensagens são os mesmos em todos os jogos: o motor fica em `common/lotes.py` e `common/qa.py`, e o `lotes.py` de cada jogo só descreve como ele guarda os textos (um adaptador, `L.Jogo`); o `qa.py` do jogo só tem as checagens próprias (marcações, regras de gênero, espaço).

**Branch.** O `importar` recusa gravar na branch `main` (crie antes um branch `traducao/<jogo>-<area>`), e o `novo`, o `revisar` e o `importar` avisam quando o branch está atrás da `origin/main` (rode `git fetch origin` e `git merge origin/main`; se o branch já entrou na `main`, crie outro a partir dela). Quem mantém o projeto libera a `main` com `$env:TRADUCOES_PERMITIR_MAIN=1`.

Se faltar uma função, não contorne com um script: proponha a mudança em `common/lotes.py` ou `common/qa.py` (ou no adaptador do jogo), documentada aqui, para valer para todos. Uma verificação descartável, se for inevitável, fica na pasta temporária do sistema, fora do repositório, e é apagada ao final. O `qa.py` completo avisa de arquivos soltos (fora do git) na pasta do jogo. Termine com `git status` mostrando só o que você quis mudar.

**Acentos.** O terminal do Windows troca acentos por `?` quando o texto passa por ele. Por isso:

- nunca passe texto em português por argumento, pipe, `echo` ou here-string;
- grave o `_pt.json` (e qualquer arquivo com PT) com a ferramenta de escrita de arquivos do agente, em UTF-8;
- no PowerShell, rode antes `$env:PYTHONUTF8=1; $env:PYTHONIOENCODING='utf-8'` para ler a saída dos scripts.

O `importar` recusa um lote com texto corrompido (`?` no lugar de acento, inclusive "??" e "?-lo", mojibake) ou um `_pt.json` fora de UTF-8. O `qa.py` sinaliza ainda `misto` (inglês no meio do PT), `acento?`, `ordinal` ("14th"), `europeu` (grafia de Portugal: "Ómega", "económica", "está a brilhar"), `hora` ("10: 00 AM", "5 00 PM"), `data` ("Fevereiro 4, 2162"), `possessivo` ("Wanshi 's cabelos"), `espaco` ("Mako- 3", "24 / 7"), `milhar` ("7,000"), `repetida?` ("suave e suave"), `marcas:dupla` e `marcas:enchimento`. As checagens ficam em `common/integridade.py`.

**Glossário no QA.** O QA confere a tradução inteira do termo, não só a primeira palavra: `glossario` quando ela falta ou tem parte em inglês ("Projeto Winter"), `glossario?` quando só há parte dela (pode ser abreviação, como "o vírus") e `concordancia` quando o artigo não combina com o campo `genero` do termo ("o Contaminação de Chaos"). Termos que valem para homens e mulheres ficam em `DOIS_GENEROS`, no `qa.py` do jogo.

O termo do glossário vale em qualquer flexão ("Fiéis", "retém", "congelem"). Códigos do jogo não contam como texto: os do CZN (`#result_damage_0#`, `<color_chaos>`) ficam no `qa.py` dele. Regra que serve aos dois jogos entra em `common/`; a que é de um jogo só, no `extrator/qa.py` dele, sempre com teste.

**Marcas.** O PT leva as mesmas marcas do EN, envolvendo os termos equivalentes. Não acrescente marcas vazias (`<color=#ffda58> </color>`) nem soltas depois do ponto final só para igualar a contagem: reestruture a frase.

## Verificação dos pull requests

Todo PR para a `main` passa pelo GitHub Actions (`.github/workflows/verificar-pr.yml`), que roda os testes de `tests/` e, em cada jogo, `common/verificar_pr.py` contra a `main`. O PR fica vermelho se um arquivo de `textos/` alterado:

- não for JSON em UTF-8 ou estiver fora do formato do projeto;
- ganhar ou perder textos, ou tiver o EN ou quem fala alterados (só o extrator do mantenedor muda isso);
- tiver PT novo com acento trocado por `?`, mojibake, caractere de controle ou linguagem neutra ("juntes", "todes", "elu", "sozinhx"; no plural misto, use o masculino).

Quando o PR traz uma versão nova do jogo, o extrator muda o EN de verdade: o check fica vermelho por isso. Para ver se há algum outro erro, quem mantém o projeto roda a verificação na máquina com `ATUALIZACAO_DO_JOGO=1`: textos acrescentados, removidos ou com EN alterado saem como avisos listados, e os demais erros continuam bloqueando.

Também fica vermelho com lotes ou `qa.json` no commit e com o progresso do `ROADMAP.md` desatualizado. O QA do jogo roda só nos PT novos ou alterados e aparece no resumo da verificação como aviso, sem bloquear: quem revisa decide. Rode o mesmo antes de enviar, da pasta do jogo: `python ../common/verificar_pr.py` (ele regrava o `ROADMAP.md`; commite o que mudar).

A `main` é protegida no GitHub: só recebe mudanças por pull request, com a verificação passando. O mantenedor (administrador do repositório) pode enviar direto, como no commit do catálogo de um release.

## Restrições (valem para todos os jogos)

- **Não testar no jogo nem ler a memória do processo.** O PGR usa o anti-cheat ACE e o CZN tem proteção própria (`ssr-stove-shield`). Quem testa é o usuário.
- Não alterar a pasta do jogo diretamente: quem aplica é o launcher. Ler a pasta do jogo é permitido.
- Não instalar nem executar pacotes de terceiros (ex.: `pgr-assets`, toolkits da comunidade): use as ferramentas próprias. Código de terceiros pode ser baixado só para leitura.
- **Contribuições entram por pull request.** Colaboradores e seus agentes trabalham num branch (`traducao/<jogo>-<area>`), commitam nele e abrem o PR para a `main` (`gh pr create --base main`); não é preciso fork. Nunca commite na `main`, não envie (`git push`) para ela e não faça merge: a `main` publica direto para os jogadores, e só quem mantém o projeto mexe nela. Passo a passo em `CONTRIBUTING.md`, seção 6.
- **PR que resolve uma issue a fecha sozinho.** Ponha na descrição a palavra-chave do GitHub, em inglês, com o número: `Closes #16` (ou `Fixes #16`, `Resolves #16`; uma linha por issue). Só assim a issue fecha no merge e mostra o PR que a resolveu; "Fecha #16" vira só uma menção. Quem mantém o projeto confere essa linha antes do merge e a acrescenta se faltar. Se uma issue já foi fechada à mão, comente nela o PR que a resolveu.
- Não crie backups no projeto; para voltar atrás, use o git. Commite (no seu branch) antes de mudanças grandes.
- Mude a versão de consulta ao GitHub (`Atualizacoes.VersaoAtual`) só em releases oficiais. O repositório consultado é `Fallcon947/traducoes-jogos-pt-br-ia` (constante `Atualizacoes.Repositorio`).
- Nunca mande textos para serviços externos de tradução.
- Não encerre o launcher do usuário: peça para ele fechar.

## Release

O launcher e cada tradução saem em releases separados no GitHub. Quem monta tudo é o `launcher/release.py`, rodado da raiz com o Python do projeto (`requirements.txt`).

| Release | Tag | Conteúdo |
|---|---|---|
| Launcher | `v<versão>` (ex.: `v1.0`) | `TraducoesPTBR-v<versão>.zip`: `TraducoesPTBR.exe` e `LEIA-ME.md` (~0,2 MB) |
| Tradução de um jogo | `<id>-v<versão>` (ex.: `pgr-v1.0`, `czn-v0.1`) | `<Pasta>-v<versão>.zip` com a pasta do jogo: `manifest.json`, `payload/`, `traducao.json`, `LEIA-ME.md` (o `README.md` da pasta) e, se houver, `icone.png` |

Passos para publicar a tradução de um jogo:

1. Monte o pacote (`aplicar.py --gravar` no PGR, `montar.py` no CZN).
2. `python launcher/release.py preparar <id> --versao <nova>`: troca a versão no `traducao.json` e confere o que falta (versão nova no catálogo, manifest e payload completos, pacote montado depois da última mudança em `textos/`, título e mudanças da versão no `README.md` do jogo, linha do jogo no `README.md` da raiz, `textos/` commitado). Corrija o que ele apontar e rode de novo, sem `--versao`, até dar "pronto".
3. `python launcher/release.py pacote <id>`: grava `dist/<Pasta>-v<versão>.zip`, acrescenta a entrada em `catalogo.json` e assina (`catalogo.sig`). A partir daqui, o launcher do repositório já aceita o pacote novo (teste com `--preview` ou `--jogo <id> --verify`).
4. `python launcher/release.py publicar <id>`: cria o release `<id>-v<versão>` com o ZIP, pelo `gh`.
5. Commite e envie `catalogo.json` e `catalogo.sig`. Só depois disso os launchers já instalados enxergam a versão nova.

Não é preciso mexer no código do launcher nem recompilar para publicar uma tradução.

Para o launcher:

1. Suba `Atualizacoes.VersaoAtual` e rode `python launcher/release.py compilar`.
2. `python launcher/release.py launcher`: grava `dist/TraducoesPTBR-v<versão>.zip` e a entrada `launcher` do `catalogo.json` (versão, endereço, tamanho e SHA-256 do ZIP, SHA-256 do exe), e assina.
3. `python launcher/release.py publicar launcher --notas <arquivo.md>`: cria o release `v<versão>` com esse ZIP.
4. Commite e envie `catalogo.json` e `catalogo.sig`.

**Atualização automática (v1.8+).** Ao abrir, o launcher compara a entrada `launcher` do catálogo assinado com `Atualizacoes.VersaoAtual`; se houver versão nova, o botão **Atualizações** vira **Atualizar para v…**. Com a confirmação do usuário, `AutoAtualizacao` baixa o ZIP, confere o tamanho e o SHA-256 do catálogo, extrai o exe (conferido pelo `exe_sha256`), renomeia o exe em execução para `TraducoesPTBR.exe.old`, põe o novo no lugar e o abre; a abertura seguinte apaga o `.old`. Sem permissão de escrita na pasta (ex.: `Program Files`), mostra a página do release. Sem a entrada no catálogo, o botão consulta os releases do GitHub como antes. Linha de comando: `--atualizar-launcher <saida>`. Os launchers até a v1.7 ignoram a entrada `launcher`.

A chave privada do catálogo fica fora do repositório, no caminho de `CATALOGO_CHAVE_PRIVADA` (`.env`; padrão `%USERPROFILE%\.traducoes-ptbr\catalogo_privada.pem`). Sem ela não dá para publicar versões que os launchers aceitem: guarde uma cópia segura. Se ela vazar, gere outra (`release.py chave`, depois de apagar a antiga), recompile e publique um launcher novo. Os antigos deixam de aceitar o catálogo.

`dist/` fica fora do git. Os demais arquivos (textos, extração, scripts) são de desenvolvimento e não entram em nenhum ZIP.
