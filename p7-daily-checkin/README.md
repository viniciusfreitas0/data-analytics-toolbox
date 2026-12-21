# P7 · Daily Branch Operational Check-in

**Concept:** Power Automate + Forms + Power BI for a daily branch check-in email.

## English

### Context and need

A daily workflow is described to send each branch a check-in link plus selected maintenance indicators from the prior day: internal and external work, internal/external share, vehicles released, and a list of vehicles in external service. No real branch names, plates, recipients or operational measures are included.

### Proposed flow

1. Trigger the daily flow at an approved time.
2. Retrieve the prior-day measures through an approved Power BI query.
3. Render an HTML email with the check-in link, indicators and the synthetic external-service list.
4. Send to a configured recipient group and write an execution record.
5. Handle missing data and delivery failures without exposing recipient details in logs.

### Controls

Confirm date boundaries, time zone, query permissions, recipient ownership and retry behavior before implementation. This repository does not include a live flow, dataset connection or recipient list.

**Impact:** [IMPACT TO FILL WITH VERIFIED EVIDENCE]

## Português (Brasil)

### Contexto e necessidade

O fluxo diário descrito envia a cada filial um link de check-in e indicadores de manutenção do dia anterior: serviços internos e externos, participação interna/externa, veículos liberados e lista de veículos em atendimento externo. Não há nomes de filiais, placas, destinatários ou medidas operacionais reais.

### Fluxo proposto

1. Acionar o fluxo diário em horário aprovado.
2. Consultar as medidas do dia anterior por meio de consulta Power BI autorizada.
3. Montar e-mail HTML com link do check-in, indicadores e lista sintética de atendimentos externos.
4. Enviar a um grupo de destinatários configurado e gravar registro de execução.
5. Tratar dados ausentes e falhas de entrega sem expor destinatários nos logs.

### Controles

Confirmar limites de data, fuso horário, permissões de consulta, responsabilidade pela lista de destinatários e novas tentativas antes de implementar. Este repositório não inclui fluxo ativo, conexão com dataset nem lista de destinatários.

**Impacto:** [IMPACTO A PREENCHER COM EVIDÊNCIAS VERIFICADAS]
