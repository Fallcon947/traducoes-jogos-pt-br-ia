# Traduções PT-BR

Launcher que instala traduções para o português do Brasil em vários jogos.

> **Aviso:** este é um projeto de fãs, feito pela comunidade e sem fins lucrativos. Não é oficial nem tem ligação,
> patrocínio ou aprovação das desenvolvedoras e publicadoras dos jogos (como Kuro Games, Smilegate e STOVE). Os nomes
> e marcas dos jogos pertencem aos seus donos. A tradução altera arquivos do jogo: use por sua conta e risco,
> guarde o backup do launcher e, se algo der errado, use **Restaurar original** antes de pedir suporte oficial.

## Como usar

1. Feche o jogo.
2. Extraia o ZIP do launcher numa pasta qualquer. O pacote de cada tradução é baixado pelo próprio launcher, do GitHub, quando você aplica. Ele fica em `%LocalAppData%\TraducoesPTBR`.
3. Abra o **TraducoesPTBR.exe**.
4. Na tela inicial, cada jogo mostra a versão instalada e se a tradução é compatível com ela. Clique no jogo.
5. Confira a pasta detectada (ou clique em **Procurar**) e clique em **Aplicar tradução**.

O launcher guarda um backup dos arquivos originais dentro da pasta do jogo. Preserve esse backup: é com ele que
**Restaurar original** devolve o jogo ao estado original.

## Jogos

| Jogo | Versão da tradução | Traduzido | Detalhes |
|---|---|---|---|
| Punishing: Gray Raven (Steam global) | v1.2, para o jogo 4.9.1 | 98,8% <!-- progresso:PGR --> | [Leia-me](PGR/README.md) · [Roadmap](PGR/ROADMAP.md) · [Mapa do progresso](PGR/STATUS.md) |
| Chaos Zero Nightmare (STOVE) | v0.3, para o build 198: interface e história principal | 19,7% <!-- progresso:ChaosZeroNightmare --> | [Leia-me](ChaosZeroNightmare/README.md) · [Roadmap](ChaosZeroNightmare/ROADMAP.md) · [Mapa do progresso](ChaosZeroNightmare/STATUS.md) |

"Traduzido" é a parte dos textos do jogo já em português, atualizada por `lotes.py estado`. O roadmap traz as próximas etapas; o mapa do progresso, o que falta em cada arquivo. A última versão de cada jogo traduzida fica em `<pasta do jogo>/traducao.json`. Launcher: v1.3 (mostra a data da última atualização de cada tradução).

## Contribuir

A tradução é feita com agentes de IA que rodam no computador de quem contribui. Veja [CONTRIBUTING.md](CONTRIBUTING.md): o fluxo de lotes, exemplos de pedido ao agente e como mandar um pull request.
