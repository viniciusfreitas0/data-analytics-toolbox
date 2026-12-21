# P7 · Daily Store & DC Operational Check-in

**Concept:** Power Automate + Forms + Power BI for a daily store and distribution-center check-in email.

## English

### Context and need

A daily workflow is described to send each fictional store or distribution center a check-in link plus selected fulfillment indicators from the prior day: own-team and partner-handled orders, own-team share, orders shipped on time, and a list of orders handled by partner networks. No real unit names, order numbers, recipients or operational measures are included.

### Proposed flow

1. Trigger the daily flow at an approved time.
2. Retrieve the prior-day measures through an approved Power BI query.
3. Render an HTML email with the check-in link, indicators and the synthetic partner-handled list.
4. Send to a configured recipient group and write an execution record.
5. Handle missing data and delivery failures without exposing recipient details in logs.

### Controls

Confirm date boundaries, time zone, query permissions, recipient ownership and retry behavior before implementation. This repository does not include a live flow, dataset connection or recipient list.

**Impact:** [IMPACT TO FILL WITH VERIFIED EVIDENCE]

## Português (Brasil)

### Contexto e necessidade

O fluxo diário descrito envia a cada loja ou centro de distribuição fictício um link de check-in e indicadores de expedição do dia anterior: pedidos atendidos pela equipe própria e por parceiros, participação própria, pedidos expedidos no prazo e lista de pedidos atendidos por redes parceiras. Não há nomes de unidades, números de pedido, destinatários ou medidas operacionais reais.

### Fluxo proposto

1. Acionar o fluxo diário em horário aprovado.
2. Consultar as medidas do dia anterior por meio de consulta Power BI autorizada.
3. Montar e-mail HTML com link do check-in, indicadores e lista sintética de pedidos atendidos por parceiros.
4. Enviar a um grupo de destinatários configurado e gravar registro de execução.
5. Tratar dados ausentes e falhas de entrega sem expor destinatários nos logs.

### Controles

Confirmar limites de data, fuso horário, permissões de consulta, responsabilidade pela lista de destinatários e novas tentativas antes de implementar. Este repositório não inclui fluxo ativo, conexão com dataset nem lista de destinatários.

**Impacto:** [IMPACTO A PREENCHER COM EVIDÊNCIAS VERIFICADAS]
