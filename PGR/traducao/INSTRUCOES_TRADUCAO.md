# Instruções para agentes de tradução

Projeto: tradução PT-BR de Punishing: Gray Raven (pasta `PGR/` do repositório). Responda em português do Brasil.

## Antes de começar

Leia:
- `GUIA_TRADUCAO.md`: seções 1 (regras), 2 (glossário), 5 (vozes) e 7 (interface);
- `traducao/glossario_ui.md`: termos de interface já usados no jogo; use as mesmas formas.

## Ambiente

- Python: o 3.14 do projeto (venv da raiz; veja `../AGENTS.md`, seção Python). Defina `PYTHONIOENCODING=utf-8`.
- Rode tudo a partir da raiz do projeto.
- Não rode o jogo, não leia a memória dele e não use serviços externos de tradução.
- Só crie ou edite os arquivos `traducao/lotes/L####_pt.json` dos seus lotes. Não edite `textos/` à mão enquanto houver lotes abertos.
- Não crie scripts nem listas no repositório: `lotes.py` (`novo`, `revisar`, `ver`, `importar`) e `qa.py` cobrem o fluxo (veja `../AGENTS.md`, "use as ferramentas").
- Grave o `_pt.json` com a ferramenta de escrita de arquivos, nunca pelo terminal (argumento, pipe, `echo`): o PowerShell troca acentos por `?`. O `importar` recusa lotes com texto corrompido.

## Fluxo (repita até cobrir sua parte)

1. Tire um lote de pendências da pasta que lhe foi dada:
   ```
   python extrator/lotes.py novo 120 itens/
   ```
   - A saída traz o nome do lote (`L0001`), `#glossário` (termos presentes), `## arquivo | tabela` e linhas `id|quem fala ou coluna|EN`.
   - O que a memória de tradução já resolve não aparece (fica gravado no próprio lote).
2. Traduza **todas** as linhas listadas. Grave `traducao/lotes/L0001_pt.json` com o objeto JSON `{"id": "tradução", ...}`. Use a ferramenta Write; o JSON precisa ser válido.
3. Rode o QA do lote: `python extrator/qa.py --lote L0001`. Ele grava `traducao/qa.json` e imprime contagens. Leia só as linhas sinalizadas e corrija o que for erro de verdade.
4. Importe o lote para `textos/`: `python extrator/lotes.py importar L0001`.
5. Repita. `python extrator/lotes.py resumo` mostra quanto falta em cada pasta.
6. Ao terminar a sessão, `python extrator/lotes.py estado` atualiza o `ESTADO.md` (o que falta, por arquivo e por tabela) e o bloco "Progresso" do `ROADMAP.md`.

Marcas: o PT leva as mesmas marcas do EN, em volta dos termos equivalentes. Não acrescente marcas vazias nem soltas depois do ponto final para igualar a contagem (o QA acusa `marcas:enchimento`); reestruture a frase.

Para corrigir textos já traduzidos: `python extrator/qa.py`, depois `python extrator/lotes.py revisar 100 --qa <tipo>` (ex.: `acento`, `misto`) ou `revisar 100 <prefixo> --busca REGEX` (para acentos, acrescente `--sugerir`). O lote mostra o EN e o PT atual; grave no `_pt.json` só os ids que mudam e siga os passos 3 e 4. Para só consultar: `python extrator/lotes.py ver <prefixo> --busca REGEX`.

## Regras de tradução

- **Tags e placeholders idênticos:** `<color=…>`, `<size=…>`, `<b>`, `<i>`, `{0}`, `%s`, `%d`, `【kuroname】`. Não ponha espaços dentro ou em volta das tags. O `\n` literal do texto vira `\\n` dentro da string JSON.
- **Números e variáveis como estão**, na mesma ordem do EN (a memória reaproveita traduções que só mudam números).
- **O Comandante tem gênero neutro:** nada de "(a)" nem de adjetivo ou particípio com gênero referido ao Comandante; reescreva a frase.
- **Nomes próprios em inglês:** personagens, frames ("Lee: Palefire", "Lucia: Crimson Abyss"), esquadrões, lugares, armas exclusivas e eventos com nome próprio. Termos de jogo (Basic Attack, Signal Orb, Core Passive…) se traduzem pelo glossário.
- **Estilo de interface:** conciso.
  - Missões e condições no imperativo ou infinitivo, como o jogo faz ("Conclua 3 vezes a fase 1-5" / "Concluir…").
  - "Clear" = "Concluir/Conclua" (fase), nunca "Limpar"; "Unlocks …" = "Desbloqueia …"; "Lv." fica "Lv.".
  - Siglas de atributos: ATK = ATQ, DEF = DEF, HP = PV, CRIT = CRIT, DMG = Dano.
  - Ranks como estão (S-Rank = Rank S, SSS-Rank = Rank SSS).
- **Glossário principal:** Comandante; Constructo; o frame; o Vírus Punishing; Corrompidos; Ascendente(s); a M.I.N.D.; Farol Mental; Heterocriatura; Maré Vermelha; Abandonados; Catadores; Orbe de Sinal; Ataque Básico; Movimento de Assinatura; Núcleo Passivo.
- **Textos de história** (falas, resumos, descrições narrativas): tradução natural e fiel, no tom do personagem. Para contexto, abra o arquivo da cena em `textos/historia/`.
- Se um item for só nome próprio, código ou onomatopeia, repita o EN (fica marcado como mantido em inglês).

## Relatório final

Responda em poucas linhas:
- lotes feitos;
- quantos itens você traduziu e quantos a memória resolveu;
- problemas que não conseguiu resolver.
