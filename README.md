# Traduções PT-BR

Launcher que instala traduções para o português do Brasil em vários jogos.

Acompanhe o progresso de cada jogo e baixe o launcher na página do projeto: **[fallcon947.github.io/traducoes-jogos-pt-br-ia](https://fallcon947.github.io/traducoes-jogos-pt-br-ia/)**.

> **Aviso:** este é um projeto de fãs, feito pela comunidade e sem fins lucrativos. Não é oficial nem tem ligação,
> patrocínio ou aprovação das desenvolvedoras e publicadoras dos jogos (como Kuro Games, Smilegate e STOVE). Os nomes
> e marcas dos jogos pertencem aos seus donos. A tradução altera arquivos do jogo: use por sua conta e risco,
> guarde o backup do launcher e, se algo der errado, use **Restaurar original** antes de pedir suporte oficial.

## Jogos

| Jogo | Versão da tradução | Traduzido | Detalhes |
|---|---|---|---|
| Punishing: Gray Raven (Steam global) | v2.1.1, para o jogo 7.0.0 | 100,0% <!-- progresso:PGR --> | [Leia-me](PGR/README.md) · [Roadmap](PGR/ROADMAP.md) · [Mapa do progresso](PGR/ROADMAP.md#mapa-por-arquivo) |
| Chaos Zero Nightmare (STOVE) | v1.0, para o build 234 | 100,0% <!-- progresso:ChaosZeroNightmare --> | [Leia-me](ChaosZeroNightmare/README.md) · [Roadmap](ChaosZeroNightmare/ROADMAP.md) · [Mapa do progresso](ChaosZeroNightmare/ROADMAP.md#mapa-por-arquivo) |

Os dois jogos estão com todos os textos em português, já nas versões publicadas. O trabalho agora é a revisão por contexto das histórias, capítulo a capítulo, e os textos novos de cada atualização dos jogos.

"Traduzido" é a parte dos textos do jogo já em português. O leia-me de cada jogo diz o que está traduzido e o que mudou em cada versão; o roadmap traz as próximas etapas; o mapa do progresso, o que falta em cada arquivo.

## Como usar

Precisa de Windows 10 ou 11 (o launcher usa o .NET Framework 4, que já vem no Windows).

1. Baixe o `TraducoesPTBR-v<versão>.zip` do launcher na página de [releases](https://github.com/Fallcon947/traducoes-jogos-pt-br-ia/releases) (o release com a tag `v<versão>`, como `v1.8`; os outros releases são os pacotes das traduções, que o launcher baixa sozinho).
2. Feche o jogo e extraia o ZIP numa pasta qualquer.
3. Abra o **TraducoesPTBR.exe**. Na tela inicial, cada jogo mostra a versão instalada, se a tradução é compatível com ela e a data da última atualização da tradução. Clique no jogo.
4. Confira a pasta detectada (ou clique em **Procurar**) e clique em **Aplicar tradução**. O launcher baixa o pacote da tradução do GitHub, confere a integridade dele e guarda um backup dos arquivos originais dentro da pasta do jogo. Uma barra mostra a porcentagem até o fim.

**Restaurar original** devolve o jogo ao estado original pelo backup: preserve esse backup. O launcher pede confirmação antes e, ao terminar, apaga os backups de restaurações anteriores, deixando só o mais recente. Os pacotes baixados ficam em `%LocalAppData%\TraducoesPTBR`.

**Quando o jogo atualizar**, a tela inicial avisa em amarelo que a tradução não é a da versão instalada. Espere a versão da tradução adaptada; quando ela sair, basta abrir o launcher e clicar em **Aplicar tradução** de novo. Uma versão nova da tradução se aplica por cima da anterior, sem restaurar antes. Quando há um launcher novo, o botão **Atualizações** vira **Atualizar para v…**: um clique baixa a versão nova, confere e troca o próprio launcher, que abre de novo (a partir da v1.8; antes, era preciso baixar o ZIP).

Launcher atual: v1.8.

## Contribuir

A tradução é feita com agentes de IA (Claude Code, Codex CLI, Gemini CLI...) que rodam no computador de quem contribui, seguindo o glossário e o guia de cada jogo. Não é preciso ter o jogo instalado para traduzir. Veja o [CONTRIBUTING.md](CONTRIBUTING.md): como escolher uma área, o fluxo dos lotes, modelos de pedido ao agente (inclusive para propor um jogo novo) e como mandar o pull request. Todo pull request passa por uma verificação automática antes de ser revisado.

Para desenvolvedores: a arquitetura, as regras e o fluxo de release estão no [AGENTS.md](AGENTS.md); o código comum aos jogos, em [`common/`](common/README.md).
