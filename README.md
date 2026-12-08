# cgu_questoes

Controle dos simulados para o concurso da CGU 2026 (AFFC – Tecnologia da Informação – Ciência de Dados, Cebraspe).

**Painel:** https://taijarals.github.io/cgu_questoes/
**Prompt para abrir um chat de simulado:** [`PROMPT.md`](PROMPT.md)

## Base única: a redação do edital

Os 71 assuntos estão em [`scripts/edital.csv`](scripts/edital.csv), com a **redação literal do edital** (itens 15.2.2, 15.2.3 e 15.2.4, cargo 2) e um código `Pn.d.i` (prova, disciplina na ordem do edital, item). Esse código é a chave de tudo: planilhas, CSVs, painel e frases.

Os 177 subitens estão em [`scripts/edital_subitens.csv`](scripts/edital_subitens.csv), extraídos literalmente do Edital nº 1 – CGU – AFFC, na versão atualizada pela retificação de 14/10/2026. O id de um subitem é o código do assunto + o número do subitem (`P3.1.2.1` = subitem 2.1 de P3.1.2). A análise de desempenho continua por assunto; o subitem serve para controlar a cobertura do edital. As questões de R01–R09 foram classificadas por subitem retroativamente.

## Quem mexe em quê

| Pasta / arquivo | Quem altera | O que é |
|---|---|---|
| `simulados/` | **chat do simulado** (ChatGPT ou Claude) | Uma planilha por rodada: `CGU_Simulado_Rodada_NN.xlsx`. |
| `frases/frases.md` | **chat do simulado** | Frases corretas para ouvir e fixar. |
| `dados/` | **automático** (GitHub Actions) | Bases geradas a partir de todas as planilhas. Não editar à mão. |
| `PROMPT.md`, `index.html`, `revisao.js`, `scripts/`, `modelos/`, `.github/` | **Claude** | Prompt, painel, scripts, modelo de planilha e automação. |
| `simulados/legado/` | ninguém | Planilhas cumulativas antigas (R01–R09), só como arquivo. O script não lê. |

A cada push, o GitHub roda `scripts/atualizar_bases.py`, que lê **todas** as planilhas de `simulados/` (uma rodada cada) e regrava:

| Arquivo | Conteúdo |
|---|---|
| `dados/assuntos.csv` | Os 71 assuntos do edital. |
| `dados/historico.csv` | Todas as questões de todas as rodadas, com o subitem. |
| `dados/subitens.csv` | Os 177 subitens do edital, para o painel abrir cada assunto por subitem. |
| `dados/prioridades.csv` | Um assunto por linha, ordenado pelos pontos em jogo (mesma conta do painel), com subitens cobertos/total. |
| `dados/contexto.md` | Resumo para o chat ler antes de montar uma rodada: próxima rodada, desempenho por prova, prioridades, subitens nunca cobrados, subitens com erros/brancos, itens para revisão e temas recentes. |
| `dados/avisos.txt` | Linhas fora do padrão. Vazio = tudo certo. |

## Instruções para o chat que salva uma rodada

1. **Número da rodada:** liste `simulados/` e use o maior `Rodada_NN` + 1 (confira com a linha “Próxima rodada” de `dados/contexto.md`).
2. **Planilha:** parta de [`modelos/Modelo_Rodada.xlsx`](modelos/Modelo_Rodada.xlsx). Preencha só as questões **desta** rodada.
   - Aba `Rodada`: Rodada (`R10`), Data (`dd/mm/aaaa`), Modalidade (`20`, `50`, `85`, `20-P1`, `20-P2` ou `20-P3`).
   - Aba `Questões`: cabeçalho na linha 3, dados a partir da linha 4, colunas `Rodada | Nº questão | Código | Subitem | Prova | Disciplina | Assunto | Tema | Enunciado | Gabarito | Sua resposta | Resultado | Observação`.
   - **Código** obrigatório e existente na aba `Edital`. **Subitem** obrigatório, existente na aba `Subitens` e pertencente ao código. Prova, Disciplina e Assunto copiados da mesma linha da aba `Edital` (o script regrava a partir do código, de todo modo).
   - Gabarito `C`/`E`; Sua resposta `C`/`E`/`B`; Resultado `Certo`/`Errado`/`Em branco`; Tema = o conceito específico cobrado, em poucas palavras.
   - Não renomeie abas nem colunas.
3. Salve como `simulados/CGU_Simulado_Rodada_NN.xlsx` (dois dígitos). Nunca altere planilhas de outras rodadas.
4. Commit: `Rodada NN: X questões`. Não altere nada fora de `simulados/` e `frases/`.
5. **Conferência:** o número de linhas e o placar (certas, erradas, em branco) batem com o relatório dado ao usuário. Cerca de um minuto depois do push, `dados/avisos.txt` deve estar vazio.

## Cálculo usado no painel e em `prioridades.csv`

- Líquido = (certas − erradas) ÷ questões feitas, com as em branco contando no total.
- Projeção na objetiva = líquido de cada prova × itens do edital × peso (P1: 40 × 1, P2: 40 × 1, P3: 90 × 2; máximo 260). Mínimos: P1 8, P2 12, P3 54, total 78.
- Pontos em jogo de um assunto = (1 − líquido ajustado) × itens × peso ÷ nº de assuntos da prova. O líquido ajustado puxa o do assunto para a média da prova quando há poucas questões; assunto nunca treinado usa a média da prova − 15 pontos.

## Cópia do painel no Claude e marcação de revisadas

O painel também é publicado no Claude (para redes que bloqueiam o GitHub Pages). Essa cópia é o `index.html` deste repositório com a frase de data, a mensagem de erro e a linha `<script src="revisao.js"></script>` antes de `</body>`. O [`revisao.js`](revisao.js) põe a caixinha "revisada" em cada questão e guarda as marcações no banco do Claude, por usuário; a cada mudança ele dispara o evento `revisoes` com as chaves marcadas (`R12-5`), e o painel passa a mostrar o estado "Revisado" nos subitens e a contagem de questões por revisar. No GitHub Pages o `revisao.js` não é carregado e o painel funciona sem esses dois itens. A tarefa diária do Claude troca só os CSVs e a data da cópia: mudanças no `index.html` precisam ser republicadas lá à mão.
