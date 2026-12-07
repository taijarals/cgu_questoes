# Frases de fixação — CGU 2026

Afirmações **corretas**, curtas, para ouvir e memorizar. Organizadas pelo código do assunto do edital (ver `scripts/edital.csv`).
Numeração contínua no arquivo inteiro (F1, F2, F3…). Para acrescentar, continue do último número e coloque a frase sob o código certo (crie o título do código, se ainda não existir, na ordem do edital).

## P1.4.3 — Políticas públicas
F1 - Eficiência (o "como fazer"): relação entre os recursos utilizados (tempo, dinheiro, esforço) e as entregas geradas. Foca em reduzir desperdícios e otimizar processos.
F2 - Eficácia (o "o que entregar"): capacidade de cumprir o objetivo ou a meta definida, independentemente do custo envolvido.
F3 - Efetividade (o "impacto gerado"): mudança concreta e sustentável provocada na realidade ou no público-alvo após a entrega.

## P1.4.4 — Planejamento e recursos
F31 - PPA: plano de médio prazo que fixa, de forma regionalizada, diretrizes, objetivos e metas para as despesas de capital e para os programas de duração continuada.
F32 - LDO: define as metas e prioridades da administração e orienta a elaboração da LOA.
F33 - LOA: estima a receita e fixa a despesa do ano, de forma compatível com o PPA e a LDO.

## P3.1.1 — Exploração e descrição
F4 - A média é uma medida sensível a valores extremos.

## P3.1.2 — Probabilidade e inferência
F13 - Aumentar a amostra reduz a margem de erro, mantidos o nível de confiança e a variabilidade.
F14 - Aumentar a amostra não corrige viés: uma amostra enviesada grande continua enviesada.
F15 - Amplitude do intervalo de confiança: aumenta com o nível de confiança e com a variabilidade, e diminui com o tamanho da amostra.
F16 - Intervalo de confiança mais estreito, no mesmo nível de confiança, significa estimativa mais precisa.
F17 - Intervalo de confiança de 95%: o procedimento, repetido muitas vezes, gera intervalos que contêm o parâmetro em 95% das vezes. Não quer dizer que 95% dos casos estão dentro do intervalo.
F18 - p-valor: probabilidade de um resultado tão extremo quanto o observado, supondo a hipótese nula verdadeira e o modelo assumido. Não é a probabilidade de a hipótese nula ser verdadeira.
F19 - Rejeita-se a hipótese nula só quando o p-valor é menor que o nível de significância. Com 5% de significância, um p-valor de 0,08 não rejeita.
F20 - Rejeitar a hipótese nula não prova que ela é falsa. O nível de significância é a chance aceita de erro tipo I: rejeitar uma hipótese nula verdadeira.
F21 - Taxa-base: quando o evento é raro, a maioria dos alertas pode ser falso positivo. Com 2% de irregulares, 90% de detecção e 10% de alarme falso, só cerca de 16% dos sinalizados são irregulares.
F22 - Na distribuição normal, média, mediana e moda coincidem. A volta não vale: medidas iguais não garantem que a distribuição é normal.

## P3.2.3 — Ingestão e integração
F5 - Idempotência: executar uma ou várias vezes e o resultado final ser sempre o mesmo, sem duplicar registros.
F6 - Reprocessar não gera inconsistência por si só. O problema é a escrita não ser idempotente.
F7 - A escrita é idempotente com MERGE por chave estável ou com substituição da partição inteira. Se a chave muda entre as cargas, o MERGE duplica.
F8 - Uma coluna que grava o horário atual a cada execução quebra a idempotência.
F9 - Carga incremental: lê só o que veio depois do marco (watermark), e o marco só avança depois de uma carga bem-sucedida.
F10 - Um registro que chega atrasado, com data anterior ao marco, fica fora da carga.
F11 - Janela de releitura: volta antes do marco para pegar os atrasados e só é segura com escrita idempotente.
F12 - Logs e metadados são essenciais para auditoria, rastreabilidade e reprodutibilidade.

## P3.3.2 — Validação e generalização
F47 - Subajuste (underfitting): erro alto no treino e na validação; modelo simples demais, com viés alto.
F48 - Sobreajuste (overfitting): erro baixo no treino e alto na validação; o modelo decorou o ruído, com variância alta.
F49 - Viés: erro sistemático do modelo. Cai com mais capacidade, atributos relevantes ou menos regularização; mais exemplos não o corrigem.
F50 - Variância: sensibilidade do modelo aos dados de treino. Cai com mais exemplos, regularização ou modelo mais simples.
F51 - Regularização reduz a variância e aumenta o viés; em excesso, leva ao subajuste e não corrige um modelo que já erra no treino.

## P3.3.3 — Métricas e efeitos das decisões
F23 - Precisão: dos casos que o modelo sinalizou, quantos eram de fato positivos. Verdadeiros positivos divididos por todos os sinalizados.
F24 - Sensibilidade (recall): dos casos de fato positivos, quantos o modelo encontrou. Verdadeiros positivos divididos por todos os positivos reais.
F25 - Com classes desbalanceadas, acurácia alta pode esconder um modelo que quase não encontra a classe rara.
F26 - Limiar de decisão: subir o limiar reduz falsos positivos e aumenta falsos negativos; baixar o limiar faz o contrário.
F27 - AUC mede a capacidade de ordenar os casos. O escore só pode ser lido como probabilidade se o modelo for calibrado.
F28 - Explicabilidade (como SHAP) mostra quanto cada atributo pesou na predição, não que o atributo causa o resultado no mundo real.
F29 - Especificidade: dos casos de fato negativos, quantos o modelo classificou corretamente como negativos.
F30 - Tirar o atributo sensível do modelo não garante desempenho igual entre grupos: outras variáveis podem funcionar como substitutas (proxies). É preciso medir o desempenho por grupo.

## P3.3.4 — Redes neurais
F34 - Perceptron de uma camada só separa classes linearmente separáveis. Problemas como o XOR exigem rede com camada oculta; mais dados não superam essa limitação, que é da estrutura.
F35 - Sobreajuste na curva de perda: a perda de treino continua caindo e a de validação passa a subir. Dropout e parada antecipada ajudam a mitigar.
F36 - Transferência de aprendizado: reaproveitar um modelo pré-treinado e ajustá-lo à tarefa, com menos dados rotulados e menor custo.
F37 - Rede profunda não é escolha automática: com poucos dados tabulares ou exigência de interpretação, árvore de decisão ou regressão logística podem ser mais adequadas.
F52 - Ativação degrau: transforma a soma em 0 ou 1, sem valores intermediários; é a do perceptron original.
F53 - Sem ativação não linear nas camadas ocultas, a rede equivale a uma única camada e só traça fronteiras lineares.
F54 - Ativações: ReLU nas camadas ocultas; sigmoide na saída binária; softmax na saída com várias classes exclusivas (probabilidades somam 1); saída linear na regressão.
F55 - Função de perda: regressão usa erro quadrático médio (MSE); classificação usa entropia cruzada, que pune muito o erro confiante.
F56 - Retropropagação calcula os gradientes, a parcela de culpa de cada peso no erro; quem atualiza os pesos é o otimizador.
F57 - Gradiente descendente: ajusta os pesos no sentido contrário ao gradiente, morro abaixo, até a perda convergir. Não garante o mínimo global.
F58 - Taxa de aprendizado alta faz a perda oscilar ou divergir; baixa deixa o treino lento.
F59 - Dropout desliga neurônios aleatoriamente só no treino; na inferência, todos ficam ativos.
F60 - CNN: filtros analisam regiões locais e são aplicados com os mesmos pesos em toda a imagem, o que reduz os parâmetros e reconhece o padrão em qualquer posição.
F61 - RNN: processa a sequência passo a passo com uma memória e esquece dependências longas; LSTM e GRU usam portões para controlar o que guardar e o que esquecer.
F62 - Transformer: processa a sequência em paralelo pelo mecanismo de atenção e por isso precisa de codificação posicional para saber a ordem das palavras.
F63 - Dados tabulares: modelos de árvores, como gradient boosting, costumam superar redes neurais, com menor custo e maior interpretabilidade.
F64 - Ajuste fino (fine-tuning): usa taxa de aprendizado baixa para adaptar o modelo sem apagar o conhecimento pré-treinado (esquecimento catastrófico).

## P3.4.1 — Ciclo de vida e MLOps
F42 - Concept drift: a relação entre as entradas e o alvo muda, mesmo com a distribuição das entradas estável.
F43 - Data drift: a distribuição das entradas em produção muda em relação à do treino.
F44 - Comparar as entradas de produção com as do treino continua necessário mesmo com acurácia inicial alta: os dados mudam com o tempo, e esse monitoramento alerta antes de o resultado real chegar.

## P3.4.2 — Sustentação de soluções analíticas
F38 - GPUs e outros aceleradores beneficiam sobretudo o treino de redes profundas. Modelos simples costumam fazer inferência bem só com CPU.
F39 - Credenciais ficam em cofre de segredos, com acesso pelo menor privilégio, e não no código-fonte.
F40 - Média × percentis: a média pode ficar estável enquanto as requisições mais lentas pioram. Por isso o tempo de resposta é monitorado também por percentis (p95, p99).
F41 - Menor privilégio: cada usuário ou sistema recebe só o acesso mínimo necessário à sua função.

## P3.4.5 — Contratação e controle de soluções
F45 - Custo total de propriedade (TCO): soma todos os custos do ciclo de vida da solução (aquisição, implantação, operação, manutenção, capacitação e saída do fornecedor), não só a licença. Vale também para serviços, como IA cobrada por consumo.
F46 - Requisitos de desempenho, como tempo de resposta e disponibilidade, entram no termo de referência como requisitos mensuráveis. Certificação de qualidade do fornecedor não os substitui.
