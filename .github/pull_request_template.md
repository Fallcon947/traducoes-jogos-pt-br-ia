## O que muda

<!-- Jogo e área (ex.: PGR, personagens/audio.json) e quantos textos foram traduzidos ou corrigidos. -->

<!-- Issue que este PR resolve, com a palavra-chave em inglês para ela fechar no merge (ex.: Closes #16). Apague a linha se não houver issue. -->
Closes #

## Conferido antes de enviar

- [ ] Trabalhei num branch `traducao/<jogo>-<area>` criado a partir da `main` atualizada (nada na `main`).
- [ ] Gravei o PT só pelo `lotes.py` (`novo`/`revisar` → `_pt.json` → `importar`) ou editando a linha em `textos/`; o EN não mudou.
- [ ] Rodei `python extrator/qa.py --lote L####` antes de cada `importar` e corrigi o que fazia sentido.
- [ ] Rodei `python extrator/lotes.py estado` no fim e commitei o `ROADMAP.md` e os `README.md` que ele mudou.
- [ ] Rodei `python ../common/verificar_pr.py` na pasta do jogo e ele terminou com `ok`.
- [ ] Sem lotes (`traducao/lotes/`), `qa.json` ou arquivos soltos no commit.

## Pontos para revisão

<!-- Termos novos (propostas para o glossário), dúvidas de contexto, avisos do QA que ficaram de propósito. -->
