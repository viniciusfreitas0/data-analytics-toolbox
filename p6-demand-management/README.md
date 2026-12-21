# P6 · Demand Management System

**Concept:** desktop request management with triage, workflow state, roles and business-hour SLA.

## English

### Context and need

This concept separates a **Central** view for demand coordination from a **Requests** view for requesters. It covers intake, triage questions, progress tracking, criticality, completion confirmation, reopening and cancellation. The brief describes intended workflow requirements, not a verified deployed application.

### Proposed approach

- Track a request from submission through triage, clarification, in progress, completion, confirmation, reopening or cancellation.
- Calculate SLA in business hours, with a documented calendar and pause rules to be confirmed.
- Restrict actions by role; cache local state in SQLite; use pytest for repeatable logic tests.
- Keep dark theme as a UI preference, not as a substitute for accessible contrast.

### Technical boundaries

This folder is a design/technical outline. It does not include a production executable, real user records, authentication secrets or an approved storage location. Role definitions, backup, synchronization and audit requirements need review before implementation.

**Impact:** [IMPACT TO FILL WITH VERIFIED EVIDENCE]

### Synthetic state model

`Submitted → Triage → Questions / In progress → Completed → Confirmed` with explicit `Reopened` and `Cancelled` transitions. See [state flow](state-flow.mmd).

## Português (Brasil)

### Contexto e necessidade

Este conceito separa uma visão **Central**, para coordenação de demandas, e uma visão **Solicitações**, para quem solicita. Abrange entrada, perguntas de triagem, andamento, criticidade, confirmação de conclusão, reabertura e cancelamento. O briefing descreve requisitos pretendidos, não uma aplicação implantada e verificada.

### Abordagem proposta

- Acompanhar a solicitação desde o envio até triagem, esclarecimentos, andamento, conclusão, confirmação, reabertura ou cancelamento.
- Calcular SLA em horas úteis, com calendário e regras de pausa documentados a confirmar.
- Restringir ações por papel; manter cache local em SQLite; usar pytest em testes repetíveis de lógica.
- Tratar o tema escuro como preferência de interface, sem substituir requisitos de contraste acessível.

### Limites técnicos

Esta pasta é um roteiro de desenho/técnico. Não inclui executável de produção, registros reais, segredos de autenticação nem local aprovado de armazenamento. Papéis, backup, sincronização e auditoria precisam de revisão antes da implementação.

**Impacto:** [IMPACTO A PREENCHER COM EVIDÊNCIAS VERIFICADAS]

### Modelo de estados sintético

`Enviada → Triagem → Dúvidas / Em andamento → Concluída → Confirmada`, com transições explícitas para `Reaberta` e `Cancelada`. Consulte o [fluxo de estados](state-flow.mmd).
