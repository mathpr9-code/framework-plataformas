---
paths:
  - "Dockerfile"
  - "**/Dockerfile"
  - "docker-compose*.yml"
  - ".github/workflows/**"
  - "infra/**"
  - "deploy/**"
  - "package.json"
  - "pnpm-lock.yaml"
  - "package-lock.json"
---

# Infraestrutura, dependências e operação — Fases 8 e 10 · Matriz I, B.1, J

Ajuste os `paths:` à estrutura do projeto. Publicar segue a skill `pre-deploy`.

- Publicação só por pipeline a partir de commit revisado; ninguém publica da própria máquina.
- Acesso administrativo ao servidor com chave e MFA, sem porta aberta além do proxy (I-05, I-06).
- Dependência nova é conferida antes de entrar (I-15); versões fixas e inventário (I-13); secret scanning e SAST no
  pipeline (I-10).
- Preview nunca aponta para dado de produção (I-08); volta de versão testada (I-07).
- Agentes de desenvolvimento sem acesso ao `.env.keys`, a diretórios de credencial ou a produção (B1-02, B1-03,
  B1-04, B1-06); o teste de bloqueio foi executado e aprovado pelo roteiro da skill `teste-de-bloqueio` (B1-11,
  B1-13) e é refeito a cada mudança de agente, conector, permissão, gancho ou sandbox (B1-17).
- Logs sem segredo e sem dado pessoal completo (J-01); backup com restauração testada (J-05); runbook em
  `docs/runbook.md` (J-04).
