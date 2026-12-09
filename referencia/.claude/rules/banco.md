---
paths:
  - "supabase/migrations/**"
  - "supabase/functions/**"
  - "**/*.sql"
  - "db/**"
---

# Banco, RLS e multi-tenant — Fases 2 e 3 · Matriz E, D, O

Ajuste os `paths:` à estrutura do projeto. O como verificar de cada controle está na Matriz; o status fica em
`docs/seguranca/matriz.md`.

- Toda mudança de schema é migração versionada, aplicada por pipeline em local, dev e produção; nunca pelo painel
  em produção. Mudança incompatível em duas publicações (adicionar, depois remover).
- RLS habilitada em toda tabela exposta (E-01), policy por operação (E-02) com `USING` e `WITH CHECK` (E-03);
  negar por padrão (D-06).
- RPC, views e funções `security definer` revisadas como endpoint público (E-05); consultas parametrizadas (E-07).
- Isolamento por tenant (D-02): o teste com dois tenants fictícios existe antes da funcionalidade e roda na suíte.
- Pool em modo transação: o contexto de tenant e de usuário é definido dentro da transação, nunca por sessão (E-09).
- O usuário de banco da aplicação não é administrador (E-10).
- Chave de cache inclui o tenant (O-01); exportação é job assíncrono com arquivo privado e link com prazo (O-06).
- Dado pessoal: minimizar, classificar e ativar a seção P; desenvolvimento e testes só com dado fictício.
