# cgu_questoes

Controle dos simulados para o concurso da CGU 2026 (AFFC – Tecnologia da Informação – Ciência de Dados).

- **Painel:** https://taijarals.github.io/cgu_questoes/ (lê os arquivos de `dados/` a cada abertura)
- **Dados:** `dados/historico.csv` (uma linha por questão respondida) e `dados/assuntos.csv` (os 71 itens principais do edital, seção 15.2)
- **Arquivo antigo:** `simulados/` guarda as planilhas Excel das rodadas 01 a 06, só como histórico. O painel não lê esses arquivos.

---

## Instruções para o ChatGPT (ou qualquer assistente) registrar uma rodada

Ao final de cada rodada, **acrescente** uma linha por questão no fim de `dados/historico.csv` e faça um commit com a mensagem `Rodada XX: N questões`. Não apague nem reescreva linhas já existentes, exceto para corrigir um erro que o usuário apontou.

### Formato

CSV com vírgula como separador e codificação UTF-8. Qualquer campo que contenha vírgula, aspas ou quebra de linha vai entre aspas duplas. Aspas dentro do texto são escritas duplicadas (`""`). Na dúvida, coloque todos os campos de texto entre aspas.

Cabeçalho (já existe, não repetir):

```
rodada,data,questao,prova,disciplina,assunto,tema,enunciado,gabarito,resposta,observacao
```

| Coluna | Regra |
|---|---|
| `rodada` | `R` + dois dígitos: `R07`, `R08`, `R10`… Continue a numeração a partir da última rodada do arquivo. |
| `data` | Data da rodada no formato `dd/mm/aaaa`. |
| `questao` | Número da questão dentro da rodada (1, 2, 3…). Não repita o par rodada + questão. |
| `prova` | `P1`, `P2` ou `P3`. |
| `disciplina` | **Copiada exatamente** da coluna `disciplina` de `dados/assuntos.csv`. |
| `assunto` | **Copiado exatamente** da coluna `assunto` de `dados/assuntos.csv`, da mesma linha da disciplina. Não invente nomes nem abrevie. |
| `tema` | Resumo curto do tema da questão (opcional). |
| `enunciado` | Texto completo do item, entre aspas. |
| `gabarito` | `C` ou `E`. |
| `resposta` | Resposta do usuário: `C`, `E` ou `B` (em branco). |
| `observacao` | Opcional. Ex.: resposta inferida, gabarito discutido. |

Não existe coluna de resultado: o painel calcula sozinho (B = em branco; resposta igual ao gabarito = certa; diferente = errada).

### Exemplo

```
R07,28/11/2026,1,P1,"Estado, democracia, direitos e ciência política",Estado e legitimidade,Dominação legal-racional,"Na tipologia weberiana, a dominação legal-racional fundamenta-se na crença na validade de normas impessoais.",C,C,
R07,28/11/2026,2,P3,"Estatística, programação e análise de dados",Preparação e transformação de dados,Imputação e vazamento,"Imputar a média calculada sobre todo o conjunto antes da divisão treino/teste pode causar vazamento de informação.",C,B,
```

### Conferência antes do commit

1. O número de linhas novas é igual ao número de questões da rodada.
2. Toda dupla disciplina + assunto existe em `dados/assuntos.csv`.
3. Gabarito só tem `C`/`E`; resposta só tem `C`/`E`/`B`.
4. A contagem de certas, erradas e em branco bate com o placar que você informou ao usuário.

Linhas fora do padrão não quebram o painel: elas ficam de fora da contagem e aparecem em uma lista de avisos no fim da página.

### Cálculo usado no painel

- Líquido = (certas − erradas) ÷ questões feitas, com as em branco contando no total.
- Projeção na objetiva = líquido de cada prova × número de itens do edital × peso (P1: 40 × 1, P2: 40 × 1, P3: 90 × 2; máximo 260). Mínimos: P1 8, P2 12, P3 54, total 78.
