# Framework de Plataformas

**Como planejo, construo, protejo, testo e opero plataformas web.** Do problema do cliente até a plataforma publicada, com a segurança dentro de cada fase, e não numa auditoria antes do deploy.

> **In English.** A framework for planning, building, securing, testing and operating web platforms. It starts with a mandatory setup and discovery stage (Etapa 0) and an Excalidraw architecture board with seven fixed columns (users, frontend, edge, backend, async, data, integrations), then runs eleven phases from discovery to production, each with its share of security work. Every architecture choice comes from a catalog of options with its reason and an ADR. The Security Matrix (sections A to T, priorities P0 to P3) turns "it is secure" into evidence and covers business-logic integrity and a cryptographic inventory with a post-quantum migration plan, and maps to OWASP Top 10:2025, OWASP API Top 10, OWASP LLM Top 10 2026, the OWASP agentic and MCP lists, and Brazil's LGPD. Nothing ships without a signed security review done in a session separate from the build. The coding agent's instructions are organized in three layers (an `AGENTS.md` imported by `CLAUDE.md`, path-scoped rules that carry the matrix control IDs, and a decision and history record), and each platform keeps a `PLATAFORMA.md` and its filled-in matrix under `docs/seguranca/`.

> **A arquitetura mais simples que atende vence. Toda escolha tem por quê, para quê e ADR. Todo controle de segurança precisa de evidência.**

O framework tem duas partes que funcionam juntas:

- **O framework de construção** ([`docs/FRAMEWORK.md`](docs/FRAMEWORK.md), também em [partes](docs/partes/)): Etapa 0, as fases de 0 a 10, o catálogo de decisões de arquitetura, o canvas e a organização das instruções do agente de código em três camadas.
- **A Matriz de Segurança** (repositório próprio: [matriz-seguranca](https://github.com/mathpr9-code/matriz-seguranca)): os controles, de A a T, que cada decisão de arquitetura ativa, com prioridade de P0 a P3 e mapeamento para OWASP e LGPD. É também o checklist de segurança dos agentes de IA do [MP-AI](https://github.com/mathpr9-code/MP-AI).

Para plataformas com agente de IA, o desenho do agente segue o [MP-AI](https://github.com/mathpr9-code/MP-AI); se o atendimento for um chatbot simples (porte P), segue o [framework-chatbot](https://github.com/mathpr9-code/framework-chatbot). A segurança da plataforma inteira segue a [Matriz](https://github.com/mathpr9-code/matriz-seguranca).

**Autor:** Matheus Pereira Ribeiro · revisão de 09/12/2026 · licença [CC BY 4.0](LICENSE)

---

## Sumário

1. [Como funciona](#1-como-funciona)
2. [Princípios](#2-princípios)
3. [Etapa 0 e o canvas](#3-etapa-0-e-o-canvas)
4. [Fases](#4-fases)
5. [Decisões de arquitetura](#5-decisões-de-arquitetura)
6. [Matriz de Segurança](#6-matriz-de-segurança)
7. [Testes ofensivos internos](#7-testes-ofensivos-internos)
8. [Gate final](#8-gate-final)
9. [Como usar este repositório](#9-como-usar-este-repositório)
10. [Documentação completa](#10-documentação-completa)
11. [O que tem aqui](#11-o-que-tem-aqui)
12. [Família MP AI Platform](#12-família-mp-ai-platform)

---

## 1. Como funciona

O framework leva do problema do cliente a uma plataforma publicada, numa linha só:

1. **Preparar e desenhar** (Etapa 0): pasta, quadro, escopo, skills, questionamentos, estrutura com as instruções do agente de código em três camadas, modelos da Matriz e segredos, o desenho no canvas e a direção visual, com referências reais, o `DESIGN.md` e cada tela aprovada antes num protótipo em HTML.
2. **Descobrir** o que a plataforma faz, para quem, com quais dados e o que não pode dar errado (Fase 0).
3. **Decidir a arquitetura** antes de construir: estilo, comunicação, filas, dados, linguagem e onde roda, cada escolha com por quê, para quê e o que a direciona (Fase 1).
4. **Construir por fases**, com a segurança de cada fase feita nela, não no fim (Fases 2 a 8).
5. **Provar** com testes, testes ofensivos internos e a Matriz de Segurança; todo erro encontrado vira teste (Fase 9 e gate final).
6. **Operar** com observabilidade, backup testado e plano de incidente (Fase 10).

Nenhuma peça de arquitetura é regra. Monolito, monolito modular, microsserviços, fila ou chamada direta são escolhas por plataforma, registradas em ADR.

## 2. Princípios

| Princípio | Na prática |
| --- | --- |
| Secure by design | Riscos e requisitos de segurança levantados antes de implementar |
| Menor privilégio | Cada usuário, serviço, função, chave e integração recebe só o acesso necessário |
| Negar por padrão | Acesso negado até existir regra explícita que permita |
| Regra no servidor | O frontend melhora a experiência; backend e banco aplicam a segurança |
| Defesa em profundidade | Autenticação, autorização, banco, infraestrutura e monitoramento como camadas complementares |
| Minimização de dados | Coletar, guardar, transmitir e devolver só o necessário |
| Segredos fora do código e do navegador | Nenhum segredo privilegiado em frontend, Git, logs ou respostas |
| Evidência antes de declarar seguro | Cada controle tem teste ou evidência verificável |
| A arquitetura mais simples que atende | Complexidade só entra com motivo nomeado e ADR |
| Falhar fechado | Em erro, timeout ou estado inesperado, o sistema nega e registra |
| Todo erro vira teste | Falha encontrada entra na suíte e roda antes de toda publicação |

## 3. Etapa 0 e o canvas

O projeto nasce como uma pasta no VS Code com o quadro dentro, nunca de um quadro em branco. Depois vêm o escopo, as skills, os questionamentos, a estrutura do repositório e os segredos. Por último, o desenho no **Canvas de Arquitetura de Plataforma**: sete colunas fixas (Usuários, Frontend, Borda, Backend, Assíncrono, Dados, Integrações) com o que cada uma decide, o que direciona a escolha e, embaixo de cada coluna, as seções da Matriz de Segurança que ela ativa e o controle que não pode faltar. Nas faixas de baixo: onde roda, cofre, legenda da matriz (A a T), instruções e registro (`AGENTS.md`, `.claude/rules/`, `PLATAFORMA.md`, `docs/seguranca/`), testes ofensivos e gate.

![Canvas de Arquitetura de Plataforma](docs/architecture/diagrams/canvas-plataforma.png)

O arquivo editável está em [`docs/architecture/diagrams/canvas-plataforma.excalidraw.json`](docs/architecture/diagrams/canvas-plataforma.excalidraw.json) (abre no VS Code com a extensão Excalidraw ou em excalidraw.com); a imagem acima é só a prévia. Cada seta do quadro tem um ponto de autorização, e cada peça escolhida diz quais seções da matriz ela ativa. Ver [Etapa 0](docs/partes/01-etapa-0.md) e [canvas e segurança por decisão](docs/partes/06-canvas-e-seguranca-por-decisao.md).

## 4. Fases

```mermaid
flowchart LR
  E0[Etapa 0<br/>pasta, quadro, skills] --> F0[Fase 0<br/>descoberta, escopo, risco]
  F0 --> F1[Fase 1<br/>arquitetura e fronteiras de confiança]
  F1 --> F2[Fase 2<br/>dados e privacidade]
  F2 --> F3[Fase 3<br/>banco, roles, RLS]
  F3 --> F4[Fase 4<br/>autenticação e sessão]
  F4 --> F5[Fase 5<br/>backend e APIs]
  F5 --> F6[Fase 6<br/>segredos e criptografia]
  F6 --> F7[Fase 7<br/>frontend e headers]
  F7 --> F8[Fase 8<br/>infra e dependências]
  F8 --> F9[Fase 9<br/>testes e revisão]
  F9 --> G{{Gate final}}
  G --> F10[Fase 10<br/>produção e incidentes]
  F10 -->|erro vira teste| F9
```

Cada fase tem a sua parte da Matriz de Segurança. A segurança não espera a Fase 9: a Fase 9 só prova o que as anteriores construíram.

| Momento | O que decide ou constrói | Documento |
| --- | --- | --- |
| Etapa 0 | Pasta e quadro, escopo, skills, questionamentos, estrutura do repositório, segredos, desenho no canvas e direção visual (`DESIGN.md`) | [01](docs/partes/01-etapa-0.md), [02](docs/partes/02-organizacao-das-instrucoes.md) |
| Fase 0 · Descoberta | Escopo, dados, risco, modelo de ameaças e o que não pode dar errado | [03](docs/partes/03-descoberta.md) |
| Fase 1 · Arquitetura | Estilo, comunicação, filas, multi-tenant, cache, stack, onde roda, fluxos de negócio e fronteiras de confiança | [04](docs/partes/04-arquitetura.md), [05](docs/partes/05-stack-e-onde-roda.md), [06](docs/partes/06-canvas-e-seguranca-por-decisao.md) |
| Fases 2 e 3 · Dados e banco | Privacidade, classificação de dados, roles e RLS | [07](docs/partes/07-dados-banco-e-rls.md) |
| Fases 4 e 5 · Acesso e APIs | Autenticação, sessão, autorização e contratos de API | [08](docs/partes/08-autenticacao-e-apis.md) |
| Fase 6 · Segredos | Cofre, API keys, `.env` cifrado, ambientes e criptografia, com o plano pós-quântico | [09](docs/partes/09-segredos-e-criptografia.md) |
| Fases 7 e 8 · Frontend e infraestrutura | Headers, dependências, cadeia de suprimentos, agentes de desenvolvimento | [10](docs/partes/10-frontend-e-infraestrutura.md) |
| Fase 9 e gate final | Suíte de erros, testes ofensivos internos, revisão de segurança assinada | [11](docs/partes/11-testes-e-gate.md) |
| Fase 10 · Produção | Operação, incidentes e regras para agentes de IA | [12](docs/partes/12-producao-e-ia.md) |

## 5. Decisões de arquitetura

Cada decisão tem um catálogo de opções, o que direciona a escolha e o risco de segurança que cada opção traz.

| Decisão | Opções | Seção |
| --- | --- | --- |
| Estilo | Frontend + BaaS, monolito, monolito modular, microsserviços, funções serverless | [3.1](docs/partes/04-arquitetura.md) |
| Comunicação | Síncrona ou assíncrona, por operação | [3.2](docs/partes/04-arquitetura.md) |
| Filas e jobs | Q1 fila no Postgres, Q2 fila em Redis, Q3 broker gerenciado, Q4 stream de eventos, Q5 agendador | [3.3](docs/partes/04-arquitetura.md) |
| Multi-tenant | Tabelas compartilhadas com RLS, schema por cliente, banco por cliente; pool em modo sessão ou transação | [3.4](docs/partes/04-arquitetura.md) |
| Dados, resiliência e cache | Validação em camadas, retry, disjuntor, idempotência, cache só depois de medir | [3.5 a 3.7](docs/partes/04-arquitetura.md) |
| Linguagem e stack | Por fronteira, com padrão proposto | [3.8](docs/partes/05-stack-e-onde-roda.md) |
| Onde roda | D1 frontend gerenciado a D7 Kubernetes | [3.9](docs/partes/05-stack-e-onde-roda.md) |
| Cofre de segredos | V1 variáveis do provedor a V7 cofre de pessoas | [8.1](docs/partes/09-segredos-e-criptografia.md) |

## 6. Matriz de Segurança

A [matriz](https://github.com/mathpr9-code/matriz-seguranca), que agora tem repositório próprio, é o que transforma "está seguro" em evidência. Cada controle tem como verificar, prioridade, status, responsável e data.

| Seções | Quando se aplicam |
| --- | --- |
| A governança · B segredos · B.1 agentes de desenvolvimento · C autenticação · D autorização e multi-tenant · E banco e Supabase · F APIs · G frontend · H criptografia · I infraestrutura e cadeia de suprimentos · J operação | Sempre |
| K segurança de IA | Com IA |
| M filas e jobs | Com fila, worker ou agendador |
| N comunicação entre serviços | Com mais de um serviço, ou módulo com dado sensível |
| O cache, pool e tratamento de dados | Com cache, pool, importação ou exportação |
| P LGPD e direitos do titular | Com dado pessoal |
| Q acesso administrativo e suporte | Com painel admin ou acesso de suporte |
| R testes ofensivos internos | Antes do primeiro deploy público e a cada mudança de autenticação, API, domínio ou storage |
| S integridade de regras e fluxos de negócio | Com fluxo que muda estado: pedido, pagamento, reserva, estoque, aprovação, permissão |
| T plano de evolução da revisão | Na primeira revisão de uma plataforma ou numa reavaliação com pendências |

**Prioridades:** P0 bloqueia a publicação; P1 é corrigido antes do release ou mitigado por escrito; P2 e P3 entram no plano de melhoria.

**O que vai além do básico:** além de SQL Injection, XSS, IDOR/BOLA e RLS, a matriz cobre CSRF e sessão, Server Actions tratadas como endpoints públicos, integridade da lógica de negócio (máquina de estados, valores calculados no servidor, replay, concorrência), e inventário criptográfico com plano de migração pós-quântica por trecho (ML-KEM, ML-DSA, SLH-DSA).

**Em cada plataforma:** os modelos da Matriz (matriz para preencher, modelo de ameaças, registro de evidência e revisão assinada) vão para `docs/seguranca/` do repositório privado da plataforma, e cada controle tem um ID que liga a matriz, a evidência, a revisão e o caso da suíte de erros. Ver a [seção 16](docs/partes/14-seguranca.md).

**Cobertura mapeada:** OWASP Top 10:2025, OWASP API Security Top 10:2023, OWASP Top 10 para LLM (2026, com contexto oculto, consumo sem limite, identidade de IA e acesso a humano em canal conversacional), OWASP Top 10 para aplicações agênticas (2026), OWASP MCP Top 10 e Resolução CD/ANPD nº 15/2024 (comunicação de incidente). A matriz diz onde cada item de cada lista é tratado, para que nada fique sem controle.

## 7. Testes ofensivos internos

Antes que alguém de fora teste a plataforma, ela é atacada por dentro, com as ferramentas que um atacante usaria, sempre no que é seu ou com autorização escrita, em staging e com dado fictício.

| Ferramenta | Para quê |
| --- | --- |
| [Gobuster](https://github.com/OJ/gobuster) | Mapear o que está exposto sem querer: diretórios, arquivos (`.env`, `.git`, backup), subdomínios, virtual hosts e buckets |
| [TestSprite](https://www.testsprite.com/) | Testes automatizados com IA de UI, API e ponta a ponta, ligados ao editor por MCP |
| [Burp Suite](https://portswigger.net/burp) ou [ZAP](https://www.zaproxy.org/) | Teste manual e DAST de autorização, sessão e injeção: trocar IDs, repetir requisição com outro token, mexer em campos privilegiados |

Todo achado vira caso na suíte de erros antes da correção. Ver [testes e gate](docs/partes/11-testes-e-gate.md), seção 11.2, e a seção R da matriz.

## 8. Gate final

Nada vai para produção sem a revisão de segurança assinada, feita em sessão separada da construção, sem o agente de código que escreveu o projeto. A revisão traz nome, data, versão e cada controle P0 conferido com evidência. A revisão fica em `docs/seguranca/revisoes/` da plataforma. Ver [testes e gate](docs/partes/11-testes-e-gate.md).

## 9. Como usar este repositório

1. **Leia [`docs/FRAMEWORK.md`](docs/FRAMEWORK.md)**, o documento único; as [partes](docs/partes/) são o mesmo texto por tema.
2. **Comece uma plataforma pela Etapa 0** ([Etapa 0](docs/partes/01-etapa-0.md)): crie a pasta do projeto no VS Code e copie o quadro [`canvas-plataforma.excalidraw.json`](docs/architecture/diagrams/canvas-plataforma.excalidraw.json) para `docs/architecture/diagrams/` dele, com o mesmo nome. Se houver agente de IA, copie também o `canvas-agente.excalidraw.json` do [MP-AI](https://github.com/mathpr9-code/MP-AI).
3. **Monte as instruções em três camadas** copiando [`referencia/`](referencia/): `AGENTS.md` importado pelo `CLAUDE.md`, `PLATAFORMA.md`, regras por parte do código com os controles da Matriz, skills, travas e `docs/seguranca/` com os modelos da Matriz ([organização das instruções](docs/partes/02-organizacao-das-instrucoes.md)).
4. **Desenhe no quadro** coluna por coluna, com a escolha, o porquê e o ADR de cada peça, e resuma no `PLATAFORMA.md` ([canvas e segurança por decisão](docs/partes/06-canvas-e-seguranca-por-decisao.md)).
5. **Ative as seções da Matriz** que cada escolha pede e construa fase por fase, com os controles P0 de cada uma.
6. **Feche com o gate**: testes ofensivos internos, suíte de erros verde e revisão de segurança assinada em sessão separada ([testes e gate](docs/partes/11-testes-e-gate.md)).

## 10. Documentação completa

O texto inteiro está em [`docs/FRAMEWORK.md`](docs/FRAMEWORK.md). As partes abaixo são geradas dele por `scripts/dividir_framework.py`.

| # | Parte | O que cobre |
| --- | --- | --- |
| 00 | [Como usar e como funciona](docs/partes/00-como-usar-e-como-funciona.md) | como usar o documento, o caminho e os princípios |
| 01 | [Etapa 0](docs/partes/01-etapa-0.md) | do VS Code ao quadro, legenda, sequência de passos |
| 02 | [Organização das instruções](docs/partes/02-organizacao-das-instrucoes.md) | três camadas, `PLATAFORMA.md`, a Matriz por parte do código, skills e as regras por fase |
| 03 | [Descoberta](docs/partes/03-descoberta.md) | Fase 0: escopo, dados, risco |
| 04 | [Arquitetura](docs/partes/04-arquitetura.md) | Fase 1: estilo, comunicação, filas, banco e multi-tenant, dados, resiliência, cache, fluxos de negócio |
| 05 | [Stack e onde roda](docs/partes/05-stack-e-onde-roda.md) | linguagem, padrão de stack, peças de deploy e provedores conferidos |
| 06 | [Canvas e segurança por decisão](docs/partes/06-canvas-e-seguranca-por-decisao.md) | o quadro, a ordem de montagem e os controles que cada escolha ativa |
| 07 | [Dados, banco e RLS](docs/partes/07-dados-banco-e-rls.md) | Fases 2 e 3 |
| 08 | [Autenticação e APIs](docs/partes/08-autenticacao-e-apis.md) | Fases 4 e 5 |
| 09 | [Segredos e criptografia](docs/partes/09-segredos-e-criptografia.md) | Fase 6, cofres, API keys, ambientes, .env cifrado |
| 10 | [Frontend e infraestrutura](docs/partes/10-frontend-e-infraestrutura.md) | Fases 7 e 8, controles para agentes de desenvolvimento |
| 11 | [Testes e gate](docs/partes/11-testes-e-gate.md) | Fase 9, suíte de erros, testes ofensivos internos, gate final |
| 12 | [Produção e IA](docs/partes/12-producao-e-ia.md) | Fase 10 e regras para agentes de IA |
| 13 | [Entregáveis](docs/partes/13-entregaveis.md) | o que cada plataforma guarda, e onde |
| 14 | [Segurança](docs/partes/14-seguranca.md) | como a Matriz entra em cada plataforma: modelos, IDs e quando cada coisa nasce |
| 15 | [Fontes](docs/partes/15-fontes.md) | documentação oficial usada nas decisões |
| — | [Matriz de Segurança](https://github.com/mathpr9-code/matriz-seguranca) | controles A–T, modelos, cobertura OWASP e ANPD |

## 11. O que tem aqui

```txt
README.md                              este arquivo
AGENTS.md                              regras para agentes de código neste repositório (o CLAUDE.md importa)
CLAUDE.md                              @AGENTS.md e só o que é do Claude Code
LICENSE                                CC BY 4.0 (texto oficial)
.claude/rules/                         regras por caminho: framework, referência, diagramas
docs/
  FRAMEWORK.md                         o framework inteiro, documento único
  partes/                              o mesmo texto por tema, gerado
  architecture/diagrams/
    canvas-plataforma.excalidraw.json  quadro de arquitetura de plataforma (template editável)
    canvas-plataforma.png              prévia do quadro para leitura no GitHub
  plans/ decisoes/                     planos aprovados e decisões do framework
  historico.md pendencias.md           o que mudou e o que está em aberto
referencia/                            modelo de projeto de plataforma, para copiar no passo 0.5
scripts/
  dividir_framework.py                 gera docs/partes/
  diagramas/                           gerador do canvas
```

## 12. Família MP AI Platform

| Frente | Para quem | Repositório |
| --- | --- | --- |
| M e G · Agentes de IA | Atendimento que consulta sistemas, executa processos e resolve sozinho | [MP-AI](https://github.com/mathpr9-code/MP-AI) |
| Plataformas | Framework para construir plataformas | este |
| Segurança | Toda plataforma e agente: controles de P0 a P3, cada um com evidência | [matriz-seguranca](https://github.com/mathpr9-code/matriz-seguranca) |

---

**Autor:** Matheus Pereira Ribeiro · [LinkedIn](https://www.linkedin.com/in/matheuspereiraribeiro) · [GitHub](https://github.com/mathpr9-code)

Licença [CC BY 4.0](LICENSE): pode copiar, adaptar e usar, inclusive comercialmente, desde que dê o crédito a Matheus Pereira Ribeiro, indique o link deste repositório e diga se fez alterações. A matriz organiza controles técnicos e não substitui orientação jurídica.
