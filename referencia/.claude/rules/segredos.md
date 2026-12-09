---
paths:
  - ".env*"
  - "**/config/**"
  - "dotenvx*"
  - "scripts/dev*"
---

# Segredos e criptografia — Fase 6 · Matriz B, H

A regra de segredos está no AGENTS.md; esta regra traz o que vale ao mexer em configuração.

- `.env`, `.env.local` e `.env.production` só cifrados; o `.env.keys` fica fora da pasta (B-22) e nunca é lido.
- Local e dev não têm a URL nem a chave do banco de produção (B-24).
- Segredo encontrado em texto (código, log, Notion, chat, commit) é incidente: parar, avisar o responsável,
  rotacionar (B-03, B-21). Apagar a linha não torna a chave segura de novo.
- Variável nova: o agente informa o nome; o responsável roda `npx dotenvx set NOME`. O inventário em
  `docs/seguranca/inventario-segredos.md` ganha a linha (nome, serviço, cofre, dono, validade), sem valor.
- Criptografia: nada de algoritmo próprio; o inventário criptográfico por trecho (H-10) e o plano pós-quântico
  (H-11 a H-13) ficam em `docs/seguranca/matriz.md`; chaves em KMS ou cofre, com rotação testada (H-05, H-14).
