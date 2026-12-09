---
paths:
  - "workers/**"
  - "jobs/**"
  - "src/jobs/**"
  - "src/workers/**"
  - "supabase/functions/**/queue*"
---

# Filas, jobs e agendador — seção 3.3 · Matriz M

Ajuste os `paths:` à estrutura do projeto. Só vale se o canvas escolheu fila ou agendador (seção M ativada em
`docs/seguranca/matriz.md`).

- A mensagem leva tenant, usuário de origem e id de correlação; o job é recusado sem eles (M-01).
- O worker roda sem privilégio total (M-02); só quem pode publica na fila (M-03).
- Consumidor idempotente: mensagem repetida não repete o efeito (M-05); retry com espera crescente; fila de
  mensagens mortas; outbox transacional quando o evento nasce junto com o dado.
- Painel da fila protegido como painel administrativo (M-12).
