---
paths:
  - "app/**/*.tsx"
  - "src/components/**"
  - "src/pages/**"
  - "src/app/**/*.tsx"
  - "public/**"
---

# Frontend e navegador — Fase 7 · Matriz G, B

Ajuste os `paths:` à estrutura do projeto. O visual segue o `DESIGN.md` (passo 0.7b) e o produto o `PRODUCT.md`;
tela operacional pela skill interface-design, auditoria pela Impeccable; a segurança segue estas regras.

- Nenhuma chave privada no código que vai para o navegador (B-01); chamada a API paga passa pelo backend (B-17).
- Nada de HTML vindo de dado sem sanitização (G-02); CSP como camada extra, não como única defesa.
- Sessão por cookie: CSRF tratado (G-03); token e dado pessoal fora de localStorage e sessionStorage (G-04).
- HTTPS em tudo (G-07); headers de segurança testados nas rotas públicas e autenticadas (G-06).
- Upload com tipo e tamanho validados no servidor e envio por URL assinada (G-08).
- Regra de negócio não mora na tela: esconder um botão não autoriza nem bloqueia nada.
