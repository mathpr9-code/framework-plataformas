---
paths:
  - "referencia/**"
---

# Modelo de projeto de plataforma

- `referencia/` é o que a plataforma copia no passo 0.5: AGENTS.md, CLAUDE.md, PLATAFORMA.md, `.claude/` (settings,
  hooks, rules, skills), `docs/` (plano ativo, planos, decisões, histórico, pendências, `seguranca/`) e
  `scripts/conferir_instrucoes.py`.
- `docs/seguranca/` da referência só aponta os modelos do repositório matriz-seguranca; não copia a matriz.
- Antes de publicar: dentro de `referencia/`, `python -m pytest -q`, `bash .claude/hooks/prova.sh` e
  `python scripts/conferir_instrucoes.py`.
- Regra do bloco do `referencia/AGENTS.md` muda junto com o bloco do `docs/FRAMEWORK.md`.
