# P11 · Held Orders SLA — Process Mapping

**Status:** planning artifact, not a completed implementation.

## English

### Purpose

Define a process for following customer and store orders that remain on hold in a fictional electronics retail and distribution-center operation, grouped by elapsed-time band and current status. Rules depend on hold reason (payment review, stock shortage, address validation, credit check), agreed deadlines, notifications and hierarchical escalation.

### Process elements to confirm

- Start from an approved held-order event and a synthetic or authorized identifier.
- Assign hold reason and current status; calculate elapsed time using an agreed calendar.
- Apply a deadline by hold reason and identify the accountable role.
- Notify and escalate through an agreed hierarchy when a threshold is reached.
- Close only after an authorized release or status change and record the rationale.

This project is a planned process map. It does not claim automation, production use, notification delivery or measured outcome. See [process flow](held-orders-sla.mmd).

## Português (Brasil)

### Objetivo

Definir um processo para acompanhar pedidos de clientes e lojas que permanecem retidos em uma operação fictícia de varejo de eletrônicos e centros de distribuição, agrupados por faixa de tempo e status atual. As regras dependem do motivo da retenção (análise de pagamento, falta de estoque, validação de endereço, análise de crédito), dos prazos acordados, das notificações e do escalonamento hierárquico.

### Elementos a confirmar

- Iniciar a partir de evento aprovado de pedido retido e identificador sintético ou autorizado.
- Atribuir motivo da retenção e status; calcular tempo decorrido com calendário acordado.
- Aplicar prazo por motivo de retenção e identificar o papel responsável.
- Notificar e escalar conforme hierarquia acordada quando um limite for atingido.
- Encerrar somente após liberação ou mudança de status autorizada e registrar a justificativa.

Este projeto é um mapa de processo planejado. Não afirma automação, uso em produção, envio de notificações nem resultado medido. Consulte o [fluxo do processo](held-orders-sla.mmd).
