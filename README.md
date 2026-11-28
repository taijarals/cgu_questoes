# cgu_questoes

Controle dos simulados para o concurso da CGU 2026 (AFFC – Tecnologia da Informação – Ciência de Dados).

**Painel:** https://taijarals.github.io/cgu_questoes/

## Quem mexe em quê

| Pasta / arquivo | Quem altera | O que é |
|---|---|---|
| `simulados/` | **ChatGPT** | Planilhas Excel de controle, uma versão por rodada. |
| `dados/` | **automático** (GitHub Actions) | Bases em CSV geradas a partir da planilha mais recente. Não editar à mão. |
| `index.html`, `scripts/`, `.github/` | **Claude** | Painel, script de conversão e automação. |

A cada push, o GitHub roda `scripts/atualizar_bases.py`, regrava `dados/historico.csv` e `dados/assuntos.csv` a partir da planilha de **maior número de rodada** em `simulados/` e publica o painel atualizado. Leva cerca de um minuto.

---

## Instruções para o ChatGPT

Ao final de cada rodada:

1. Atualize a planilha de controle como já vem fazendo e salve uma **nova** versão em `simulados/` com o nome `CGU_Controle_de_Simulados_Rodada_NN.xlsx`, em que `NN` é o número da rodada com dois dígitos (`Rodada_10`, `Rodada_11`…). Não sobrescreva nem apague as versões anteriores.
2. Faça o commit com a mensagem `Rodada NN: X questões`.
3. **Não altere** nada fora de `simulados/` (nem `dados/`, nem `index.html`, nem `scripts/`).

### O que a planilha precisa ter

O painel lê apenas duas abas. As outras (Resumo, Questões Rxx) podem continuar existindo como hoje.

**Aba `Controle`:** a lista dos 71 assuntos do edital, com o cabeçalho iniciando por `Prova` e uma linha por assunto (prova, disciplina, item, assunto). Não renomeie os assuntos. A data de cada rodada, quando houver, vai na célula ao lado do título `Rodada NN` do cabeçalho.

**Aba `Histórico de questões`:** **todas** as questões de **todas** as rodadas, acumuladas, uma por linha, a partir da linha 4, nestas colunas:

| Coluna | Conteúdo | Regra |
|---|---|---|
| A | Rodada | `R10`, `R11`… |
| B | Nº questão | 1, 2, 3… sem repetir dentro da rodada |
| C | Prova | `P1`, `P2` ou `P3` |
| D | Disciplina | Copiada exatamente da aba Controle |
| E | Assunto | Copiado exatamente da aba Controle, da mesma linha da disciplina |
| F | Enunciado | Texto completo do item |
| G | Gabarito | `C` ou `E` |
| H | Sua resposta | `C`, `E` ou `B` (em branco) |
| I | Resultado | `Certo`, `Errado` ou `Em branco` (o painel recalcula por G e H) |
| J | Observação | Opcional |

Uma questão que não aparece no Histórico não entra no painel, mesmo que esteja em outra aba. Linhas com assunto escrito diferente da aba Controle, ou com gabarito/resposta fora do padrão, ficam de fora da contagem e aparecem em uma lista de avisos no fim do painel.

### Conferência antes do commit

1. O Histórico tem as questões da rodada nova **e** de todas as anteriores.
2. A contagem de certas, erradas e em branco da rodada bate com o placar informado ao usuário.
3. O nome do arquivo segue `CGU_Controle_de_Simulados_Rodada_NN.xlsx`.

---

## Cálculo usado no painel

- Líquido = (certas − erradas) ÷ questões feitas, com as em branco contando no total.
- Projeção na objetiva = líquido de cada prova × itens do edital × peso (P1: 40 × 1, P2: 40 × 1, P3: 90 × 2; máximo 260). Mínimos: P1 8, P2 12, P3 54, total 78.
