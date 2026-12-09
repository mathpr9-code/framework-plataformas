---
paths:
  - "tests/**"
  - "e2e/**"
  - "**/*.test.ts"
  - "**/*.spec.ts"
---

# Testes, suíte de erros e testes ofensivos — Fase 9 · Matriz R

- Todo erro vira caso na suíte de erros antes da correção (`tests/error_suite/`); suíte vermelha não publica.
- Caso de segurança se chama `SEC-<ID da Matriz>-<nnn>` (por exemplo `SEC-D-03-001`) e cita o controle.
- Testes de isolamento entre tenants, de dependência entre módulos, de fila, de cache e de pool, conforme as peças
  escolhidas (seção 11.1 do framework).
- Regra de negócio é conferida na resposta e no estado gravado (banco, evento, log), não só na tela (seção S).
- Teste ofensivo só no que é seu ou autorizado, em staging, com dado fictício (R-01); roteiro na skill
  `testes-ofensivos`; cada resultado vira evidência em `docs/seguranca/evidencias/`.
