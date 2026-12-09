# PLATAFORMA.md — <nome da plataforma>

> O que a plataforma é por dentro. Resume o canvas (`docs/architecture/diagrams/canvas-plataforma.excalidraw.json`):
> uma linha por peça, com o porquê e o link do ADR. Não repete o texto dos ADRs nem a Matriz; aponta para eles.
> O produto (quem usa, marca, tom) está no `PRODUCT.md`, e o visual no `DESIGN.md`, da skill Impeccable.
> v0 no passo 0.2; completo no passo 0.7; atualizado a cada ADR. Nenhum valor de segredo aqui.

| Campo | Valor |
| --- | --- |
| Cliente | <cliente> |
| Responsável | <nome> |
| Versão do canvas | <commit> |
| Última atualização | <AAAA-MM-DD> |

## Faixa da plataforma

Objetivo, usuários e tenants, dados e classificação, operações críticas e longas, integrações, riscos, exigências do
cliente — em poucas linhas, a partir de `docs/discovery/`.

## Peças, coluna por coluna

| Coluna | Peça escolhida | Por quê | Descartadas | ADR | Seções da Matriz |
| --- | --- | --- | --- | --- | --- |
| 1 Usuários | <papéis, tenants, login> |  |  |  | C · D · Q |
| 2 Frontend | <aplicação web, renderização> |  |  |  | G · B |
| 3 Borda | <CDN, WAF, limite de taxa> |  |  |  | I · O |
| 4 Backend | <estilo (3.1), módulos, linguagem> |  |  |  | C · D · F · N · S |
| 5 Assíncrono | <fila Q1–Q5 ou nenhuma> |  |  |  | M |
| 6 Dados | <banco, multi-tenant, pool, cache, storage> |  |  |  | E · H · O · P |
| 7 Integrações | <APIs, webhooks, n8n, IA, pagamentos> |  |  |  | F · B · K |

## Onde roda e ambientes

| Ambiente | Onde roda (D1–D7) | Banco | Arquivo cifrado | Cofre (V1–V7) |
| --- | --- | --- | --- | --- |
| local |  |  | `.env.local` |  |
| dev |  |  | `.env` |  |
| produção |  |  | `.env.production` |  |

## Fronteiras de confiança

| Seta | Onde entra dado não confiável | Onde a autorização acontece |
| --- | --- | --- |
| <navegador → API> |  |  |

## Fluxos críticos e invariantes (Matriz S)

| Fluxo | Estados e transições | Invariantes | Valores calculados no servidor |
| --- | --- | --- | --- |
| <pedido> | <rascunho → confirmado → pago → expedido> | <não expede antes de pago> | <preço, desconto, total> |

## Integrações

| Integração | Direção | Autenticação | Segredo (nome, cofre) | O que acontece quando falha |
| --- | --- | --- | --- | --- |

## Segurança

- Seções da Matriz ativadas e status: `docs/seguranca/matriz.md`
- Modelo de ameaças: `docs/seguranca/modelo-de-ameacas.md`
- Última revisão assinada: `docs/seguranca/revisoes/<arquivo>`
