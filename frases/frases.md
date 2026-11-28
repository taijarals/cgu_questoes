# Frases de fixação — CGU 2026

Afirmações **corretas**, curtas, para ouvir e memorizar. Organizadas pelo código do assunto do edital (ver `scripts/edital.csv`).
Numeração contínua no arquivo inteiro (F1, F2, F3…). Para acrescentar, continue do último número e coloque a frase sob o código certo (crie o título do código, se ainda não existir, na ordem do edital).

## P1.4.3 — Políticas públicas
F1 - Eficiência (o "como fazer"): relação entre os recursos utilizados (tempo, dinheiro, esforço) e as entregas geradas. Foca em reduzir desperdícios e otimizar processos.
F2 - Eficácia (o "o que entregar"): capacidade de cumprir o objetivo ou a meta definida, independentemente do custo envolvido.
F3 - Efetividade (o "impacto gerado"): mudança concreta e sustentável provocada na realidade ou no público-alvo após a entrega.

## P3.1.1 — Exploração e descrição
F4 - A média é uma medida sensível a valores extremos.

## P3.2.3 — Ingestão e integração
F5 - Idempotência: executar uma ou várias vezes e o resultado final ser sempre o mesmo, sem duplicar registros.
F6 - Reprocessar não gera inconsistência por si só. O problema é a escrita não ser idempotente.
F7 - A escrita é idempotente com MERGE por chave estável ou com substituição da partição inteira. Se a chave muda entre as cargas, o MERGE duplica.
F8 - Uma coluna que grava o horário atual a cada execução quebra a idempotência.
F9 - Carga incremental: lê só o que veio depois do marco (watermark), e o marco só avança depois de uma carga bem-sucedida.
F10 - Um registro que chega atrasado, com data anterior ao marco, fica fora da carga.
F11 - Janela de releitura: volta antes do marco para pegar os atrasados e só é segura com escrita idempotente.
F12 - Logs e metadados são essenciais para auditoria, rastreabilidade e reprodutibilidade.
