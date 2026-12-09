---
paths:
  - "app/**/route.ts"
  - "app/**/actions.ts"
  - "src/app/api/**"
  - "src/server/**"
  - "src/actions/**"
  - "api/**"
---

# Backend, APIs e regras de negócio — Fases 4 e 5 · Matriz C, D, F, S

Ajuste os `paths:` à estrutura do projeto. O status de cada controle fica em `docs/seguranca/matriz.md`.

- Autenticação e autorização no servidor, em cada operação (C-01, C-02); o frontend não é barreira.
- Server Action, Route Handler e função são endpoints públicos (F-02): sessão, autorização, tenant e schema
  validados em cada um.
- Validação por schema na entrada (F-03); só os campos permitidos são gravados (F-04, D-05); resposta mínima.
- Autorização por objeto, por função e por propriedade: BOLA/IDOR (D-03), BFLA (D-04), BOPLA (D-05).
- Nenhuma concatenação em SQL ou comando (F-06); URL de terceiro só de lista permitida (F-13).
- Erro, timeout ou estado inesperado nega e registra (F-17).
- Regras de negócio (seção S, quando o fluxo muda estado, dinheiro, estoque, reserva, permissão ou aprovação):
  - a máquina de estados é validada no servidor em toda chamada (S-03);
  - preço, desconto, total, saldo, tenant e status são calculados no servidor, nunca aceitos do cliente (S-04);
  - cada transição confere a autorização no contexto dela (S-05) e recusa salto ou reordenação (S-06);
  - a operação é idempotente contra replay (S-07), segura em concorrência (S-08) e atômica (S-10);
  - falha não libera a próxima etapa (S-11);
  - cada invariante tem teste na suíte (S-13).
- As invariantes de cada fluxo estão em `PLATAFORMA.md` (fluxos críticos) e em `docs/seguranca/modelo-de-ameacas.md`.
