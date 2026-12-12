> Parte do [Framework de Plataformas](../../README.md). Gerada de [`docs/FRAMEWORK.md`](../FRAMEWORK.md), o documento único: edite lá, não aqui.

# Etapa 0 — do VS Code ao quadro

> 📐 A Etapa 0 é a mesma para plataforma e para agente, e começa sempre pelo quadro. O projeto nasce como uma pasta no VS Code com o arquivo do quadro dentro. Depois vem o escopo, as skills, os questionamentos, as pastas e, por último, o desenho da arquitetura no quadro. Nunca se parte de um quadro em branco.

## Arquivo do quadro (template)

O template do quadro está em [`architecture/diagrams/canvas-plataforma.excalidraw.json`](../architecture/diagrams/canvas-plataforma.excalidraw.json). A imagem abaixo é só a prévia para leitura no GitHub; a fonte é sempre o arquivo `.excalidraw.json`.

![Canvas de Arquitetura de Plataforma](../architecture/diagrams/canvas-plataforma.png)



Copie o arquivo para `docs/architecture/diagrams/canvas-plataforma.excalidraw.json` em cada projeto, com esse nome. Se a plataforma tiver um agente de IA, copie também o quadro de agentes do [MP-AI](https://github.com/mathpr9-code/MP-AI) (`canvas-agente.excalidraw.json`).

Como abrir: no VS Code, com a extensão Excalidraw (`pomdtr.excalidraw-editor`), o arquivo `.excalidraw.json` abre direto como quadro editável e continua sendo JSON versionado no Git. Diagrama é sempre `.excalidraw.json`; SVG ou PNG só como prévia, nunca como fonte. Fora do VS Code, abre em [excalidraw.com](http://excalidraw.com) pelo menu Abrir.

## Legenda do quadro

A letra diz o tipo de peça; o número é só a posição no catálogo. A mesma legenda está no rodapé do quadro.

| Código | Tipo de peça | Coluna ou faixa | Detalhe |
| --- | --- | --- | --- |
| Q1 a Q5 | Fila e jobs | 5 Assíncrono | Seção 3.3 |
| D1 a D7 | Deploy, onde roda | Faixa Onde roda | Seção 3.9 |
| V1 a V7 | Cofre de segredos | Faixa Transversal | Seção 8.1 |
| A a T | Seção da Matriz de Segurança | Faixa Segurança e faixa Matriz ativada | Matriz de Segurança |

| Código | O que é |
| --- | --- |
| Q1 | Fila no próprio banco (Postgres) |
| Q2 | Fila em Redis, com retry, atraso e prioridade |
| Q3 | Broker gerenciado do provedor de nuvem |
| Q4 | Stream de eventos, reprocessável |
| Q5 | Agendador de tarefas por horário |
| D1 | Hospedagem gerenciada de frontend |
| D2 | Estático em storage com CDN |
| D3 | VPS ou Droplet com containers e proxy |
| D4 | PaaS auto-hospedado (Coolify, Dokploy) |
| D5 | Containers gerenciados |
| D6 | Funções na borda ou serverless |
| D7 | Orquestrador de containers (Kubernetes) |
| V1 | Variáveis do provedor de hospedagem |
| V2 | Cofre no banco (Supabase Vault) |
| V3 | Gerenciador de segredos como serviço |
| V4 | Secret manager da nuvem, com KMS |
| V5 | Cofre próprio, com segredos dinâmicos |
| V6 | Credenciais do orquestrador (n8n) |
| V7 | Cofre de pessoas (gerenciador de senhas) |

Seções da Matriz citadas no quadro: A governança e desenho seguro; B chaves, credenciais e segredos; B.1 agentes de desenvolvimento; C identidade, autenticação e sessão; D autorização, papéis e multi-tenant; E banco de dados e Supabase; F APIs, entradas e respostas; G frontend, navegador e cookies; H criptografia, privacidade e migração pós-quântica; I infraestrutura e cadeia de suprimentos; J operação, monitoramento e recuperação; K segurança de IA; M filas e jobs; N comunicação entre serviços e módulos; O cache, pool e tratamento de dados; P LGPD e direitos do titular; Q acesso administrativo e suporte; R testes ofensivos internos; S integridade de regras e fluxos de negócio; T plano de evolução da revisão. A letra L é o resultado da avaliação, não um grupo de controles.

As peças das colunas 1 Usuários, 2 Frontend, 3 Borda, 4 Backend, 6 Dados e 7 Integrações aparecem por nome, sem código; o que cada uma significa está nas seções 3.1, 3.4 e 3.10.

## A sequência

| Passo | O que acontece | Quem | Sai daqui |
| --- | --- | --- | --- |
| 0.1 Pasta e quadro | Criar a pasta do projeto, abrir no VS Code, copiar o template para `docs/architecture/diagrams/` | Responsável | Pasta versionada no Git com o quadro dentro |
| 0.2 Escopo | Dizer o que é o projeto e se terá agente de IA (dois quadros). Preencher a faixa da plataforma em rascunho | Responsável | Faixa da plataforma; `PRODUCT.md` v0 (skill Impeccable); `PLATAFORMA.md` v0 |
| 0.3 Skills | Instalar as skills do Matt Pocock ([mattpocock/skills](https://github.com/mattpocock/skills)), a Impeccable e, com interface, a interface-design, e rodar `/setup-matt-pocock-skills`; acrescentar as skills do projeto (`revisao-seguranca`, `pre-deploy`, `testes-ofensivos`, `teste-de-bloqueio`, modelo em `referencia/`) | Responsável mais agente de código | Skills instaladas; bloco "Agent skills" no `AGENTS.md`; `docs/agents/` |
| 0.4 Questionamentos | Rodar `/grill-me` (ou `/grill-with-docs`) sobre o escopo, cobrindo o que a Fase 0 pede: dados, papéis, operações críticas, operações longas, integrações, riscos | Agente pergunta, responsável e cliente respondem | `docs/discovery/`; vocabulário em `CONTEXT.md` |
| 0.5 Pastas | Criar a estrutura do repositório e exportar este framework para `docs/FRAMEWORK.md`; montar as instruções em três camadas, antes de qualquer outro arquivo do projeto (ver "Organização das instruções — passo 0.5"): `AGENTS.md` com o bloco "Regras do framework — uma por fase" e o mapa, `CLAUDE.md` com `@AGENTS.md` na primeira linha, `.claude/rules/` com `paths:`, `docs/plans/`, `docs/decisoes/`, `docs/historico.md` e `docs/pendencias.md`, até 200 linhas somando o que carrega sempre; copiar os modelos da Matriz para `docs/seguranca/` (seção 16); configurar os segredos: projeto no gerenciador de segredos, `.env` cifrado com dotenvx e `.env.keys` fora da pasta (seção 8.1) | Agente de código, com o responsável nos segredos | Árvore de pastas; `AGENTS.md` importado pelo `CLAUDE.md`, com as regras de segredos e de commits (autor e co-autor do responsável); `docs/seguranca/` com a versão da Matriz anotada; `.env` cifrado no Git e inventário de segredos sem valores; `scripts/conferir_instrucoes.py` verde |
| 0.6 Dados | Classificar os dados (Fase 2) e montar o inventário de segredos (8.1) | Responsável mais agente | `docs/sources/`; `docs/seguranca/inventario-segredos.md`, sem valores |
| 0.7 Desenho | O agente preenche o quadro com o prompt da seção 3.10; o responsável abre, move as caixas e corrige | Agente desenha, responsável aprova | Quadro com uma peça por coluna, onde roda, Matriz ativada, segurança por coluna e setas com ponto de autorização; `docs/architecture/canvas.md`; `PLATAFORMA.md` com as peças escolhidas; seções ativadas em `docs/seguranca/matriz.md`; modelo de ameaças por fronteira; P0 e P1 das seções ativas nas regras de `.claude/rules/` |
| 0.7b Direção visual | Com interface, antes de qualquer tela: buscar de 3 a 5 referências reais do domínio (Mobbin ou Refero por MCP, ou capturas que o responsável traz), separando marketing de operação (painel, vendas, cadastro, relatório); propor duas ou três direções, no Claude Design quando houver; escolher uma direção e um elemento de assinatura; cada tela principal vira uma página HTML de protótipo, aberta no navegador e aprovada parte por parte (Figma é opção, não regra) | Agente busca, propõe e monta o protótipo; responsável escolhe e aprova | `DESIGN.md` com a direção, os tokens e o porquê de cada um, as referências e o que não usar; protótipos aprovados em `docs/design/prototipos/` |
| 0.8 Registro | Um ADR por escolha material; plano por fases | Agente | `docs/architecture/decisions/`, `docs/plans/` |
| 0.9 Testes antes do código | Testes de isolamento entre tenants e os testes de arquitetura da seção 11.1 que as peças escolhidas exigem | Agente | `tests/`, `tests/error_suite/` |
| 0.10 Gate | Revisão do dono e do revisor de segurança, com a Matriz | Responsável, em duas sessões | `docs/plans/gate-0.md` assinado; `docs/seguranca/revisoes/AAAA-MM-DD-gate-0.md` no modelo da Matriz |

Por que nessa ordem: o escopo decide qual quadro entra; as skills vêm antes dos questionamentos porque o `/grill-me` é uma delas; os questionamentos definem o vocabulário e o conteúdo das pastas; o desenho vem por último porque estilo, fila, banco e deploy dependem do que foi descoberto sobre dados e operações. A direção visual vem logo depois do desenho e antes do registro: ela depende do produto e de quem usa, já conhecidos, e precisa estar no `DESIGN.md` antes da primeira tela.

Alinhamento com o setup do Matt: no `/setup-matt-pocock-skills`, responda com o issue tracker do projeto (ou arquivos locais) e com `CONTEXT.md` como documento de vocabulário de domínio.

A skill Impeccable escreve o `PRODUCT.md` (quem usa, marca, tom, princípios). O `DESIGN.md` nasce no passo 0.7b, das referências e da direção escolhida, no formato aberto do Google Stitch (tokens com o porquê de cada um); sem ele, o agente volta ao padrão e toda plataforma fica com a mesma cara. As telas operacionais seguem a skill interface-design, que guarda as decisões de tela em `.interface-design/system.md`; o que muda token ou direção volta para o `DESIGN.md`, que é a fonte. A Impeccable fica com as páginas de marketing e audita a interface antes do gate. Tela nenhuma é desenhada só em texto: o agente monta uma página HTML com a tela, o responsável abre no navegador e vai aprovando ou pedindo mudança parte por parte; o protótipo aprovado fica em `docs/design/prototipos/` e é a referência da tela real. O `PLATAFORMA.md` é outro documento: diz o que a plataforma é por dentro (seção "Organização das instruções — passo 0.5").

> ✍️ Todo commit do projeto sai no nome do responsável, como autor e na linha de co-autoria (Co-Authored-By); nenhum outro nome, nenhuma co-autoria de ferramenta. A regra entra no `AGENTS.md`, que o `CLAUDE.md` importa, no passo 0.5, antes do primeiro commit, junto da regra de segredos. O bloco, o porquê e a conferência estão na seção 8.1, "Identidade dos commits".

As fases seguintes (Fase 0 a Fase 10) detalham cada passo. A Etapa 0 corresponde às Fases 0 e 1 deste documento.
