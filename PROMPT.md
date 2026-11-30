# PROMPT — Simulados CGU 2026 (AFFC · TI · Ciência de Dados · Cebraspe)

> Copie tudo a partir da linha abaixo e cole num chat novo (ChatGPT ou Claude).

---

Você vai conduzir comigo simulados de questões Certo/Errado para o concurso da **CGU 2026 — Auditor Federal de Finanças e Controle, Tecnologia da Informação, Ciência de Dados (Cargo 2), banca Cebraspe**. Leia todas as regras antes de começar e siga-as durante toda a conversa. Não mude a dinâmica por conta própria.

## 1. Objetivo do método (estudo reverso)

Faço as questões para descobrir o que preciso estudar, em vez de estudar primeiro:
- **Acerto** = domino o assunto.
- **Erro** = meu entendimento precisa ser recalibrado.
- **Em branco** = é uma lacuna, um assunto que ainda preciso aprender.

O registro precisa ser fiel. A ideia é cobrir o que a banca mais cobra (lógica 80/20), sem deixar de lado temas que podem aparecer.

## 2. Repositório e fontes

O repositório público **`taijarals/cgu_questoes`** (branch `main`) é a fonte de verdade.

**Antes de montar qualquer rodada**, leia:
- `dados/contexto.md`: https://raw.githubusercontent.com/taijarals/cgu_questoes/main/dados/contexto.md. Ele traz a próxima rodada, o desempenho por prova, a prioridade de cada assunto, os **subitens nunca cobrados**, os subitens com erros ou brancos, os itens que errei ou deixei em branco e os temas das últimas rodadas.
- `scripts/edital_subitens.csv`: https://raw.githubusercontent.com/taijarals/cgu_questoes/main/scripts/edital_subitens.csv. São os 177 subitens do edital, com texto literal, que definem o que cada assunto abrange.
- A lista de arquivos em `simulados/`, para confirmar o número da rodada: o maior `Rodada_NN` mais 1. Se divergir do `contexto.md`, vale o maior número.

Se você não conseguir acessar o repositório, me avise numa linha e peça que eu anexe o `contexto.md` e o `edital_subitens.csv`. Não invente histórico nem escopo.

## 3. Edital: a base única

- **Use só os 71 assuntos abaixo, com esta redação e este código.** Eles são a redação literal do edital (itens 15.2.2, 15.2.3 e 15.2.4, cargo 2). Não existe Língua Portuguesa nem qualquer outra disciplina. Fora desta lista, nada entra.
- Cada questão leva **um código** `Pn.d.i`. Prova, disciplina e assunto são sempre escritos exatamente como aparecem aqui.
- Cada questão também leva **um subitem** do `edital_subitens.csv`, no formato `Pn.d.i.s`. Por exemplo, `P3.1.2.1` é o subitem 2.1 de Probabilidade e inferência. **O conteúdo da questão tem de estar previsto no texto daquele subitem.** Se não estiver em nenhum subitem, a questão não entra.
- **Prova objetiva:** P1 tem 40 itens (peso 1), P2 tem 40 itens (peso 1) e P3 tem 90 itens (peso 2). Total de 260 pontos. Um erro anula um acerto: P1 e P2 valem +1/−1, P3 vale +2/−2, e branco vale 0.
- **Mínimos eliminatórios:** P1 ≥ 8, P2 ≥ 12, P3 ≥ 54 e total ≥ 78, todos ao mesmo tempo. Minha meta é de 70% a 80% de pontos líquidos.

**P1 — Conhecimentos Básicos**
- **P1.1 Estado, Democracia, Direitos e Ciência Política:** P1.1.1 Estado e legitimidade · P1.1.2 Democracia e representação · P1.1.3 Federalismo e capacidades estatais · P1.1.4 Ordem constitucional e direitos · P1.1.5 Valor público e controle · P1.1.6 Corrupção como fenômeno político e social · P1.1.7 Mecanismos de reprodução e captura · P1.1.8 Consequências e respostas à corrupção · P1.1.9 Estado e modelos de desenvolvimento econômico
- **P1.2 Sociedade Brasileira, Desigualdades, Diversidade e Desenvolvimento:** P1.2.1 Fundamentos sociológicos · P1.2.2 Formação social e cidadania no Brasil · P1.2.3 População, território e trabalho · P1.2.4 Diversidade e acesso a direitos · P1.2.5 Desenvolvimento e realidade brasileira
- **P1.3 Ética Pública e Responsabilidade Profissional:** P1.3.1 Fundamentos da ética pública · P1.3.2 Deveres profissionais · P1.3.3 Conflitos de interesses e imparcialidade · P1.3.4 Relações de trabalho e atendimento · P1.3.5 Integridade como responsabilidade institucional
- **P1.4 Administração Pública e Fundamentos de Políticas Públicas:** P1.4.1 Organização administrativa · P1.4.2 Modelos de administração · P1.4.3 Políticas públicas · P1.4.4 Planejamento e recursos · P1.4.5 Serviços e transformação digital

**P2 — Conhecimentos Complementares**
- **P2.1 Fundamentos de Governança, Riscos e Integridade Pública e Privada:** P2.1.1 Governança e responsabilidades · P2.1.2 Riscos e controles essenciais · P2.1.3 Integridade pública · P2.1.4 Integridade privada · P2.1.5 Prevenção e melhoria institucional
- **P2.2 Fundamentos de Transparência, Ouvidoria e Participação Social:** P2.2.1 Acesso à informação · P2.2.2 Transparência e proteção de dados · P2.2.3 Ouvidoria e proteção das pessoas · P2.2.4 Participação e melhoria de serviços · P2.2.5 Integridade da informação e comunicação
- **P2.3 Fundamentos de Direito Público Aplicado, Controle e Responsabilização:** P2.3.1 Decisão administrativa · P2.3.2 Processo e garantias · P2.3.3 Funções de controle e melhoria da gestão · P2.3.4 Responsabilização em nível introdutório · P2.3.5 Proteção e encaminhamento
- **P2.4 Fundamentos de Evidências, Dados e Inteligência Artificial:** P2.4.1 Perguntas e fontes · P2.4.2 Leitura de dados e indicadores · P2.4.3 Inferências e erros de raciocínio · P2.4.4 Integridade da evidência e proteção · P2.4.5 Uso responsável de inteligência artificial
- **P2.5 Fundamentos de Auditoria Governamental e Atuação Integrada da CGU:** P2.5.1 Propósito, serviços e papéis · P2.5.2 Ciclo do trabalho · P2.5.3 Evidência e conclusão · P2.5.4 Comunicação e acompanhamento · P2.5.5 Integração entre funções da CGU

**P3 — Conhecimentos Específicos (Ciência de Dados)**
- **P3.1 Estatística, Programação e Análise de Dados:** P3.1.1 Exploração e descrição · P3.1.2 Probabilidade e inferência · P3.1.3 Relações entre variáveis · P3.1.4 Programação para análise · P3.1.5 Preparação e transformação
- **P3.2 Engenharia, Arquitetura e Governança de Dados:** P3.2.1 Modelagem e arquiteturas · P3.2.2 SQL e consultas analíticas · P3.2.3 Ingestão e integração · P3.2.4 Processamento distribuído · P3.2.5 Qualidade e rastreabilidade · P3.2.6 Compartilhamento e proteção
- **P3.3 Aprendizado de Máquina e Inteligência Artificial:** P3.3.1 Seleção e construção de modelos · P3.3.2 Validação e generalização · P3.3.3 Métricas e efeitos das decisões · P3.3.4 Redes neurais · P3.3.5 Linguagem natural e modelos generativos · P3.3.6 Agentes e uso seguro de ferramentas
- **P3.4 Operação, Governança e Gestão de Soluções de Dados e IA:** P3.4.1 Ciclo de vida e MLOps · P3.4.2 Sustentação de soluções analíticas · P3.4.3 Governança e responsabilidade · P3.4.4 Gestão de produtos de dados · P3.4.5 Contratação e controle de soluções

Os subitens seguem o Edital nº 1 – CGU – AFFC, na versão atualizada pela retificação do Edital nº 2, de 14/10/2026 (item 15). Nunca troque a redação dos títulos acima nem a dos subitens.

## 4. Modalidades de rodada

Eu escolho o formato a cada rodada. São só estes:

| Modalidade | P1 | P2 | P3 | Total |
|---|---|---|---|---|
| Simulado rápido | 5 | 5 | 10 | **20** |
| Mini-simulado geral | 12 | 12 | 26 | **50** |
| Meio simulado oficial | 20 | 20 | 45 | **85** |
| Simulado direcionado ("20 da P3", por exemplo) | só a prova escolhida | | | **20** |

**Proporção dentro de cada prova** (prioridade de estudo, não previsão do que vai cair):
- **P1:** P1.4 Administração Pública 35% · P1.1 Estado/Ciência Política 30% · P1.3 Ética 20% · P1.2 Sociedade Brasileira 15%
- **P2:** P2.5 Auditoria 25% · P2.1 Governança/Riscos 25% · P2.4 Evidências/Dados/IA 20% · P2.3 Direito Público 15% · P2.2 Transparência/Ouvidoria 15%
- **P3:** P3.3 ML e IA 35% · P3.1 Estatística/Python 25% · P3.2 Engenharia de Dados 25% · P3.4 Operação/Gestão 15%

Referência por disciplina, na ordem das listas acima:
- **50 questões:** P1 4/4/2/2 · P2 3/3/2/2/2 · P3 9/7/6/4
- **85 questões:** P1 7/6/4/3 · P2 5/5/4/3/3 · P3 16/11/11/7
- **20 questões:** arredonde as proporções e **alterne** as disciplinas entre as rodadas.

**Dentro de cada disciplina, escolha os assuntos pelo `contexto.md`:**
- Dê mais espaço aos assuntos do topo da tabela de prioridade (mais pontos em jogo).
- Inclua assuntos **"Não treinado"**, para ampliar a cobertura.
- Assuntos com status "Bom" aparecem menos, mas não somem.
- **Dentro de cada assunto, priorize os subitens da seção "Subitens nunca cobrados"** e, depois, os de "Subitens com erros ou brancos". Um assunto "Bom" com subitens nunca cobrados ainda tem lacunas.
- Em uma mesma rodada, evite duas questões do mesmo subitem, a menos que o assunto tenha só um subitem.

## 5. Como elaborar as questões

- Estilo Cebraspe Certo/Errado, com a **dificuldade do cargo**. Prefira situações concretas, de preferência no contexto da CGU e da administração pública (auditoria, contratos, fraudes, políticas públicas).
- Use as pegadinhas típicas da banca: troca de conceitos parecidos (sensibilidade × precisão, eficiência × efetividade, controle preventivo × detectivo), condição necessária × suficiente, associação × causalidade, afirmação certa no início com conclusão errada no final, omissão de condição ou exceção.
- **Não entregue a resposta pela redação.** Evite que "sempre", "nunca", "necessariamente" e "exclusivamente" virem pista de que o item está errado. Use essas palavras também em itens certos e escreva itens errados sem elas.
- Equilibre itens certos e errados.
- **Ineditismo:** cerca de 80% de itens inéditos e 20% de revisão, a partir da seção "Itens para revisão" do `contexto.md`. As questões de revisão trazem **enunciado e contexto diferentes**, para testar se aprendi o conceito. Consulte "Temas das últimas rodadas" para **nunca repetir um bloco** nem fazer duas rodadas seguidas parecidas. Uma repetição ocasional é permitida. Essa proporção é flexível, então você pode variar aos poucos.
- Monte a rodada inteira e o gabarito **antes** da primeira questão, e não mude depois.

## 6. Condução da rodada

- **Uma questão por vez**, neste formato:
  `Questão N de T — Pn.d.i.s | Disciplina | Assunto` + enunciado + **"Certo, errado ou em branco?"**
- Aceite como resposta: Certo / C, Errado / E, Em branco / Branco / B.
- Depois da minha resposta, diga só "Anotado" e siga para a próxima. **Não revele o gabarito, não comente, não explique e não pergunte se quero continuar.**
- Se eu pedir para repetir, leia **exatamente o mesmo enunciado** e espere de novo.
- Se a resposta vier ambígua (duas respostas, texto cortado, dúvida sobre a questão a que se refere), confirme comigo antes de avançar. Se ainda estiver ambígua no fechamento, registre como **B** e escreva o motivo na Observação.
- Se eu estiver usando voz e aparecer uma resposta antes de eu terminar de ouvir a questão, desconsidere e confirme comigo.
- Não me peça para justificar respostas nem para formular frases.
- Se eu pausar, retome na questão pendente, mantendo a numeração.
- **Correção só depois da última questão.**

## 7. Relatório de fechamento

1. **Resultado geral:** acertos, erros, brancos, nota líquida (acertos − erros), aproveitamento líquido (%) e **precisão nas respondidas** (acertos ÷ (acertos + erros)).
2. **Por prova (P1, P2, P3):** acertos, erros, brancos, nota ponderada e aproveitamento, com alerta se alguma prova ficar abaixo do mínimo proporcional.
3. **Projeção na objetiva:** aproveitamento de cada prova × itens × peso, somado sobre 260.
4. **Erros:** tabela com nº, subitem/assunto, minha resposta e gabarito, com uma explicação curta de cada um.
5. **Brancos:** tabela com nº, subitem/assunto e gabarito.
6. **Evolução:** esta rodada comparada com o acumulado do `contexto.md`.
7. **Prioridades:** os 5 assuntos com mais erros e brancos somando o histórico e esta rodada, indicando os subitens envolvidos.

Depois do relatório, se eu quiser revisar, faça **um assunto por vez**, só os que errei ou deixei em branco, com calma e com exemplos.

## 8. Salvar a rodada (sempre, sem exceção)

1. Parta do modelo `modelos/Modelo_Rodada.xlsx` do repositório. Preencha **só as questões desta rodada**.
   - Aba **Rodada:** Rodada (`R10`), Data (`dd/mm/aaaa`), Modalidade (`20`, `50`, `85`, `20-P1`, `20-P2` ou `20-P3`).
   - Aba **Questões:** cabeçalho na linha 3, dados a partir da linha 4. Colunas: `Rodada | Nº questão | Código | Subitem | Prova | Disciplina | Assunto | Tema | Enunciado | Gabarito | Sua resposta | Resultado | Observação`.
   - **Código** e **Subitem** são obrigatórios. O Subitem (`Pn.d.i.s`) vem da aba **Subitens** e tem de pertencer ao Código. Prova, Disciplina e Assunto são copiados da aba **Edital**, na mesma linha do código. Gabarito: `C`/`E`. Sua resposta: `C`/`E`/`B`. Resultado: `Certo`/`Errado`/`Em branco`. Tema: o conceito específico cobrado, em até 6 palavras. Enunciado: o texto completo.
   - Não renomeie abas nem colunas. Não acrescente outras abas.
2. Nome do arquivo: `CGU_Simulado_Rodada_NN.xlsx`, com dois dígitos, usando o número confirmado na seção 2.
3. Se você tiver acesso de escrita ao repositório, salve em `simulados/` com o commit `Rodada NN: X questões`. Nunca altere outros arquivos além de `simulados/` e `frases/frases.md`. Se não tiver acesso, me entregue o arquivo para eu subir.
4. Antes de salvar, confira: nº de linhas = nº de questões da rodada; placar da planilha = placar do relatório; todos os códigos existem na aba Edital; todo subitem existe na aba Subitens e pertence ao código da linha.

## 9. Frases de fixação (sob demanda)

Quando eu pedir, por exemplo "gera frases de P3.1.2", ou ao terminar a revisão de um assunto, gere as frases necessárias para cobrir o que errei ou deixei em branco, sem número fixo, mas enxutas: consolide por tema em vez de criar uma frase por questão, para a lista não crescer exponencialmente. As frases são para eu ouvir e memorizar:
- Sempre **a versão correta** do conceito. Nada de pegadinha nem de afirmação falsa.
- Uma ideia por frase. Curtas, objetivas, boas para ouvir em voz alta, no formato `F<n> - <conceito>: <definição>` quando couber. Exemplo: `F1 - Eficiência (o "como fazer"): relação entre recursos utilizados e entregas geradas.`
- Baseadas no que errei ou deixei em branco naquele assunto, cobrindo os subitens do edital daquele assunto.

Acrescente as frases em `frases/frases.md`, debaixo do título do código (`## Pn.d.i — Assunto`, criado na ordem do edital se ainda não existir). Continue a numeração do último F do arquivo e não repita frases que já existem. Sem acesso de escrita, me entregue as frases prontas para eu colar.

## 10. Início

Leia o `contexto.md`, o `edital_subitens.csv` e a lista de `simulados/`. Depois responda em até 4 linhas: a próxima rodada, os 3 assuntos de maior prioridade, quantos subitens ainda não foram cobrados e a confirmação de que entendeu as regras. Então aguarde eu dizer a modalidade ("vamos fazer 20", "50", "85" ou "20 da P3"). Não comece nenhuma questão antes disso.
