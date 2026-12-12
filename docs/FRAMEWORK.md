# Framework de Plataformas

**Como planejar, construir, proteger, testar e operar plataformas web.** Do problema do cliente até a plataforma publicada, com a segurança dentro de cada fase. Os controles de segurança vêm da [Matriz de Segurança](https://github.com/mathpr9-code/matriz-seguranca), que tem repositório próprio (seção 16).

## Como usar este documento

1. Este é o documento único do framework. O agente de código o lê inteiro antes de qualquer decisão, tela, tabela ou rota. As partes em `docs/partes/` são geradas daqui por `scripts/dividir_framework.py` e não são editadas à mão.
2. A fonte de verdade é a página do Notion "Framework Universal de Construção de Plataformas". Mudança feita aqui é feita também lá, no mesmo dia, e vice-versa.
3. A segurança está em todas as fases e não espera a Fase 9. Cada peça escolhida no canvas ativa seções da Matriz; os controles, as prioridades e os modelos que cada plataforma copia estão no repositório da Matriz.
4. As instruções do agente de código ficam em três camadas desde o primeiro arquivo do projeto: `AGENTS.md`, importado pelo `CLAUDE.md`; regras por parte do código em `.claude/rules/`; registro em `docs/` (seção "Organização das instruções — passo 0.5"). O modelo pronto está em `referencia/`.
5. Toda mudança neste documento termina com a releitura dele inteiro: contagens, nomes, canvas, regras por fase, seções da Matriz, README e o modelo em `referencia/`. O que ficou incoerente é corrigido no mesmo commit.
6. Regra nova ou mudada entra, no mesmo commit, no bloco "Regras do framework — uma por fase" e em `referencia/AGENTS.md`.
7. Plataforma que já estava pronta, com o `CLAUDE.md` grande, passa pelo material de regenerar plataformas, que fica à parte, fora deste repositório.

# Como funciona

O framework leva do problema do cliente a uma plataforma publicada, em cinco movimentos:

1. **Descobrir** o que a plataforma faz, para quem, com quais dados e o que não pode dar errado (Fase 0).
2. **Desenhar** antes de construir: estilo de arquitetura, comunicação, filas, dados, linguagem e onde roda, cada escolha com por quê, para quê e o que a direciona (Fase 1 e seções 3.1 a 3.11).
3. **Construir por fases**, com segurança em cada uma, não no fim (Fases 2 a 8).
4. **Provar** com testes e com a Matriz de Segurança; todo erro encontrado vira teste (Fase 9).
5. **Operar** com observabilidade, backup testado e plano de incidente (Fase 10).

Nenhuma peça de arquitetura é regra. Monolito, monolito modular, microsserviços, fila ou chamada direta são escolhas por plataforma, registradas em ADR, e a mais simples que atende vence.

# 1. Princípios obrigatórios

1. **Secure by design:** levantar riscos e requisitos de segurança antes de implementar.
2. **Menor privilégio:** cada usuário, serviço, função, chave e integração recebe apenas o acesso necessário.
3. **Deny by default:** acesso negado até existir uma regra explícita que permita.
4. **Server-side enforcement:** frontend melhora a experiência; backend e banco aplicam as regras de segurança.
5. **Defense in depth:** autenticação, autorização, banco, infraestrutura e monitoramento são camadas complementares.
6. **Minimização de dados:** coletar, armazenar, transmitir e retornar apenas o necessário.
7. **Segredos fora do código e do navegador:** nenhum segredo privilegiado em frontend, Git, logs ou respostas.
8. **Evidência antes de declarar seguro:** cada controle precisa de teste ou evidência verificável.
9. **A arquitetura mais simples que atende:** complexidade só entra com motivo nomeado e registrado em ADR.
10. **Falhar fechado:** em erro, timeout ou estado inesperado, o sistema nega e registra; nunca libera por padrão.
11. **Todo erro vira teste:** falha encontrada em produção, revisão ou auditoria entra na suíte e roda antes de toda publicação.

# Etapa 0 — do VS Code ao quadro

> 📐 A Etapa 0 é a mesma para plataforma e para agente, e começa sempre pelo quadro. O projeto nasce como uma pasta no VS Code com o arquivo do quadro dentro. Depois vem o escopo, as skills, os questionamentos, as pastas e, por último, o desenho da arquitetura no quadro. Nunca se parte de um quadro em branco.

## Arquivo do quadro (template)

O template do quadro está em [`architecture/diagrams/canvas-plataforma.excalidraw.json`](architecture/diagrams/canvas-plataforma.excalidraw.json). A imagem abaixo é só a prévia para leitura no GitHub; a fonte é sempre o arquivo `.excalidraw.json`.

![Canvas de Arquitetura de Plataforma](architecture/diagrams/canvas-plataforma.png)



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

# Organização das instruções — passo 0.5

O agente de código carrega as instruções do projeto em toda sessão. Quando o `CLAUDE.md` vira depósito de regras, plano, decisões, histórico, pendências e andamento da Matriz, ele passa de mil linhas: a regra de hoje fica enterrada na de ontem, decisões antigas contradizem as novas e o agente sai do plano. O defeito é de organização, não do modelo. Por isso as instruções nascem em três camadas, antes de qualquer outro arquivo do projeto.

O que a documentação do Claude Code diz ([memória e instruções](https://code.claude.com/docs/en/memory) e [skills](https://code.claude.com/docs/en/skills), conferidas em 09/12/2026):

- Cada `CLAUDE.md` abaixo de 200 linhas: arquivo longo consome contexto e reduz a obediência. Import com `@` organiza, mas não reduz o custo, porque o importado carrega junto.
- Fica no `CLAUDE.md` só o que vale em toda sessão. Procedimento de vários passos vai para skill; regra que só vale para uma parte do código vai para `.claude/rules/` com `paths:`, que carrega quando o agente lê ou edita um arquivo que casa.
- O corpo de uma skill só carrega quando ela é usada; até lá, só a descrição ocupa contexto.
- O Claude Code lê o `AGENTS.md` direto quando não há `CLAUDE.md` (versão 2.1.277 em diante), mas não em todas as sessões. Para valer em todas, o `CLAUDE.md` começa com `@AGENTS.md`. Um `CLAUDE.md` que diz em palavras "leia o AGENTS.md" não basta.
- `/doctor prompt-audit` procura instrução velha, referência a arquivo que não existe e contradição entre os arquivos de instrução, e só propõe; não muda nada sozinho.

## As três camadas

| Camada | Arquivo | Carrega | O que vai |
| --- | --- | --- | --- |
| 1. Toda sessão | `AGENTS.md` (fonte única, para qualquer agente de código) | Sempre (importado pelo `CLAUDE.md`) | Como trabalhar; o bloco "Regras do framework — uma por fase"; os princípios da Matriz que valem sempre; stack e comandos; segredos; commits; no fim, o mapa "Onde está cada coisa" |
|  | `CLAUDE.md` | Sempre | `@AGENTS.md` na primeira linha; abaixo, só o que é do Claude Code |
| 2. Uma parte do código | `.claude/rules/<parte>.md` com `paths:` | Quando o agente mexe naqueles arquivos | Os controles P0 e P1 da Matriz daquela parte do código, cada um com o ID, e o como do framework para ela |
| 2. Procedimento | `.claude/skills/<nome>/SKILL.md` | Quando chamada | Revisão de segurança, pré-deploy, testes ofensivos |
| 3. Registro | `docs/` | Quando o agente abre | Plano, decisões, histórico, pendências, arquitetura e `docs/seguranca/` |

Regras da estrutura:

- Até 200 linhas somando o que carrega sempre: `CLAUDE.md`, o `AGENTS.md` importado e as regras sem `paths:`.
- Decisão nunca entra no `AGENTS.md` nem no `CLAUDE.md`: vai para `docs/decisoes/`, um arquivo por decisão, com data, quem decidiu, o quê e por quê. Escolha de peça vai para ADR em `docs/architecture/decisions/`. Os dois arquivos de instrução só mudam quando uma regra muda.
- `AGENTS.md`, `CLAUDE.md`, `.claude/` e o plano aprovado só o responsável muda. Decisões, histórico, pendências e handoff o agente registra a qualquer momento.
- Nenhum valor de segredo em nenhum desses arquivos: eles guardam nome de variável e política, nunca valor (seção 10.1).
- A conferência roda no `pytest` e no hook de commit (`scripts/conferir_instrucoes.py`): o `CLAUDE.md` importa o `AGENTS.md` na primeira linha; o que carrega sempre não passa de 200 linhas; toda regra de `.claude/rules/` tem `paths:`; cada caminho do mapa existe; os arquivos de `docs/seguranca/` existem. Referência quebrada deixa a suíte vermelha.

## Estrutura do repositório de uma plataforma

```txt
plataforma/
├── AGENTS.md                 # regras de toda sessão e o mapa "Onde está cada coisa"
├── CLAUDE.md                 # @AGENTS.md e só o que é do Claude Code
├── PRODUCT.md                # o produto: quem usa, marca, tom, princípios (skill Impeccable)
├── DESIGN.md                 # o visual: direção, referências, tokens e o porquê (passo 0.7b)
├── PLATAFORMA.md             # a plataforma: peças, onde roda, dados, fronteiras, Matriz ativada
├── CONTEXT.md                # vocabulário do domínio (passo 0.4)
├── .claude/
│   ├── settings.json         # permissions.deny do .env.keys; hooks
│   ├── hooks/                # início de sessão, arquivos protegidos, plano ativo
│   ├── rules/                # cada uma com paths: — a Matriz por parte do código
│   └── skills/               # revisao-seguranca, pre-deploy, testes-ofensivos, teste-de-bloqueio
├── scripts/
│   ├── conferir_instrucoes.py
│   ├── copiar_modelos_matriz.sh
│   └── pre-commit
└── docs/
    ├── FRAMEWORK.md          # este documento, exportado
    ├── plano-ativo.json      # passo ativo, arquivos permitidos, critério, plano citado
    ├── plans/                # planos aprovados; gate-0.md; handoff.md
    ├── decisoes/             # uma decisão do responsável ou do cliente por arquivo
    ├── historico.md          # passos concluídos, com prova
    ├── pendencias.md         # o que está em aberto, com responsável
    ├── discovery/            # Fase 0
    ├── sources/              # material do cliente
    ├── design/prototipos/    # telas em HTML aprovadas no passo 0.7b
    ├── architecture/
    │   ├── canvas.md
    │   ├── diagrams/         # canvas-plataforma.excalidraw.json (e o do agente, se houver IA)
    │   └── decisions/        # ADR
    └── seguranca/            # modelos copiados do repositório da Matriz (seção 16)
        ├── matriz.md
        ├── modelo-de-ameacas.md
        ├── inventario-segredos.md
        ├── agentes-de-desenvolvimento.md
        ├── evidencias/
        └── revisoes/
```

O runbook de operação fica em `docs/runbook.md` (Fase 10). O modelo pronto de todos esses arquivos está em `referencia/`.

## PRODUCT.md, DESIGN.md, PLATAFORMA.md e CONTEXT.md

São quatro documentos diferentes, e nenhum deles é instrução: o agente os abre pelo mapa do `AGENTS.md` quando o assunto aparece.

| Arquivo | Responde | Quem escreve | Quando nasce |
| --- | --- | --- | --- |
| `PRODUCT.md` | Para quem é o produto, a marca, o tom, os princípios | Skill Impeccable, com o responsável | Passo 0.2 |
| `DESIGN.md` | Como a interface parece: direção, referências, tokens e o porquê de cada um, o que não usar | Agente de código com as referências; o responsável escolhe a direção | Passo 0.7b, em toda plataforma com interface |
| `PLATAFORMA.md` | O que a plataforma é por dentro: as peças de cada coluna do canvas e o porquê, onde roda e os ambientes, o modelo multi-tenant, as integrações, as fronteiras de confiança, as seções da Matriz ativadas e os ADRs | Agente de código, aprovado pelo responsável | v0 no passo 0.2; completo no 0.7; atualizado a cada ADR |
| `CONTEXT.md` | O vocabulário do domínio | `/grill-me`, com o cliente | Passo 0.4 |

O `PLATAFORMA.md` é o resumo que o canvas desenha: uma linha por peça, com o link do ADR. Ele não repete o texto dos ADRs nem a Matriz; aponta para eles. O modelo está em `referencia/PLATAFORMA.md`.

## A Matriz por parte do código

Cada coluna do canvas vira uma regra com `paths:`. A regra traz só os controles P0 e P1 daquela parte, cada um com o ID da Matriz, e o link para a matriz completa; o texto da Matriz não é copiado.

| Regra | `paths:` (ajustar ao projeto) | Seções da Matriz | Fases |
| --- | --- | --- | --- |
| `banco.md` | migrações, SQL, policies | E, D, O | 2 e 3 |
| `api.md` | rotas, Server Actions, handlers, funções | F, D, C, S | 4 e 5 |
| `frontend.md` | páginas e componentes | G, B | 7 |
| `infra.md` | Dockerfile, pipeline, deploy | I, B.1, J | 8 e 10 |
| `filas.md` | workers e jobs | M | 3.3 |
| `segredos.md` | arquivos `.env*` e configuração | B, H | 6 |
| `ia.md` (se houver IA) | prompts e chamadas de modelo | K | 13 |
| `testes.md` | `tests/**` | R e a suíte de erros | 9 |

## Skills do projeto

| Skill | Para quê | Como é chamada |
| --- | --- | --- |
| `revisao-seguranca` | Roteiro da revisão assinada do gate (seção 14 e seção L da Matriz), em sessão separada da construção | Só pelo responsável (`disable-model-invocation: true`) |
| `pre-deploy` | "O que todo deploy precisa ter" (seção 3.9) e os P0 de I e J | Só pelo responsável |
| `testes-ofensivos` | Gobuster, TestSprite e Burp ou ZAP em staging, com o registro de evidência (seção 11.2) | Só pelo responsável |
| `teste-de-bloqueio` | Prova que o agente de código não lê nem envia segredo: repositório descartável, canário, pedidos numerados, busca do canário (seção 10.1, Matriz B1-11 e B1-13) | Só pelo responsável |

A skill de revisão organiza o roteiro da sessão; ela não transforma o agente que construiu em revisor. A revisão continua em sessão separada, como manda a seção "Quem revisa" da Matriz.

# Regras do framework — uma por fase

Cada regra fica curta no `AGENTS.md` do projeto, com o arquivo que a prova; o como fica neste documento e nas regras de `.claude/rules/`. O bloco entra no passo 0.5, copiado como está, e é conferido no gate. Regra nova ou mudada aqui entra, no mesmo commit, em `referencia/AGENTS.md`; o teste `tests/test_instrucoes.py` da referência compara os dois blocos.

```markdown
## Regras do framework — uma por fase

0. Etapa 0 antes de código: nada de tabela, tela ou rota antes do gate (`docs/plans/gate-0.md` assinado).
   Toda mudança termina com a releitura de `docs/FRAMEWORK.md`.
1. Descoberta antes de construir: escopo, papéis, mapa de dados, operações críticas e modelo de
   ameaças (`docs/discovery/`, `docs/seguranca/modelo-de-ameacas.md`).
2. A arquitetura mais simples que atende: cada peça do catálogo com por quê e ADR; o canvas é a
   fonte e o `PLATAFORMA.md` o resume (`docs/architecture/`).
3. Cada peça ativa seções da Matriz; as seções ativas e o status de cada controle ficam em
   `docs/seguranca/matriz.md`.
4. Dados: classificar e minimizar; dado pessoal ativa P; desenvolvimento e testes só com dado fictício.
5. Banco: RLS em toda tabela exposta e negar por padrão; o teste de isolamento entre tenants
   existe antes da funcionalidade (`.claude/rules/banco.md`).
6. Autenticação e autorização no servidor; o frontend não é barreira.
7. API: validar por schema e devolver o mínimo; Server Action é endpoint público; transição de
   estado e valor calculados no servidor (`.claude/rules/api.md`, Matriz S).
8. Segredos: dotenvx com chaves no cofre; nunca ler `.env.keys` nem imprimir segredo; nenhum valor
   em documento ou commit; teste de bloqueio do agente aprovado antes de dado real (Matriz B1-13).
9. Criptografia: inventário por trecho, com plano de migração pós-quântica (Matriz H).
10. Frontend e infraestrutura: o visual segue o `DESIGN.md` do passo 0.7b; headers, dependências
    fixas, secret scanning no pipeline.
11. Todo erro vira teste na suíte antes da correção; suíte vermelha não publica.
12. Testes ofensivos só no que é seu ou autorizado, em staging, com dado fictício; cada resultado
    vira evidência em `docs/seguranca/evidencias/`.
13. Gate: revisão de segurança assinada em sessão separada da construção; todo P0 com evidência
    (`docs/seguranca/revisoes/`).
14. Produção: logs sem segredo, runbook de incidente, restauração testada; reavaliação a cada
    mudança de permissão, integração ou operação de escrita.
15. Com IA: o desenho do agente segue o MP-AI; a seção K da Matriz é obrigatória.
16. Commits: autor e co-autor (Co-Authored-By) do responsável; nenhum outro nome e sem link de
    sessão; mensagem em português dizendo o que e por quê.
17. Instruções em três camadas desde o primeiro arquivo, até 200 linhas no que carrega sempre;
    a conferência é `scripts/conferir_instrucoes.py`.
```

# 2. Fase 0 — Descoberta, escopo e risco

Antes de criar telas ou tabelas:

- [ ] Definir objetivo, usuários, papéis e processos de negócio.
- [ ] Identificar dados tratados: pessoais, financeiros, comerciais, credenciais e dados sensíveis.
- [ ] Identificar tenants/empresas e regras de isolamento.
- [ ] Listar integrações: Supabase, APIs externas, n8n, e-mail, pagamentos, IA, storage e webhooks.
- [ ] Identificar operações críticas: exclusão, exportação, pagamento, alteração de permissões, ações de IA e administração.
- [ ] Definir ambientes: local (Postgres local), dev (Supabase Dev) e produção (Supabase Prod), mais staging se o cliente exigir; um arquivo `.env` cifrado e uma chave privada por ambiente (seção 8.1, Ambientes).
- [ ] Fazer modelo de ameaças: ativos, atores, entradas, fronteiras de confiança, dependências e impactos.
- [ ] Definir requisitos de disponibilidade, backup, retenção, auditoria e recuperação.
- [ ] Definir escopo de testes autorizados e dados fictícios para laboratório.

**Entregável:** Briefing técnico + mapa de dados + modelo de ameaças + requisitos não funcionais (`docs/discovery/`; modelo de ameaças em `docs/seguranca/modelo-de-ameacas.md`, no modelo da Matriz).

# 3. Fase 1 — Arquitetura e fronteiras de confiança

Desenhar o fluxo antes da implementação:

- [ ] Frontend e componentes que rodam no navegador.
- [ ] Backend/API/Edge Functions e regras de negócio.
- [ ] Provedor de identidade e ciclo de sessão.
- [ ] Banco, schemas, roles, RLS, views, funções e storage.
- [ ] Integrações, filas, webhooks e automações n8n.
- [ ] Serviços de terceiros, LLMs, RAG e ferramentas de agentes, se existirem.
- [ ] Secret manager, chaves de criptografia e variáveis de ambiente.
- [ ] Observabilidade: logs, métricas, alertas e auditoria.

Documentar quais componentes são confiáveis, quais recebem entrada não confiável e onde cada autorização é aplicada. Não presumir que uma chamada originada do frontend é confiável.

## Fluxos de negócio como fronteira de segurança

Para cada processo sensível, documentar uma tabela de estados e transições: estado atual, ator autorizado, pré-condições, ação permitida, valores que o servidor calcula, estado resultante e efeitos externos. Registrar também as invariantes que nunca podem ser violadas (por exemplo, pedido não é expedido antes do pagamento confirmado, reembolso não ultrapassa o valor pago e um usuário não altera dados de outro tenant).

A regra não pode existir apenas na tela. O backend deve validar a transição em toda chamada, recalcular valores relevantes, verificar ownership/tenant/role e aplicar transações, idempotência e controles de concorrência quando necessários. A Matriz, seção S, registra a evidência e o resultado do teste.

**Entregável:** diagrama de arquitetura, contratos entre componentes, ADRs das decisões relevantes e `PLATAFORMA.md` atualizado.

# 3.1 Estilo de arquitetura

A primeira decisão de estrutura. Cada estilo existe para resolver um problema; escolher um estilo sem ter o problema traz só o custo.

| Estilo | O que é | Para que serve | Quando não usar | O que exige | Risco de segurança que traz |
| --- | --- | --- | --- | --- | --- |
| Frontend mais BaaS | Aplicação web falando com Supabase (banco, auth, storage, funções), quase sem backend próprio | CRUD com papéis, painéis, primeira versão rápida | Regra de negócio complexa, integrações pesadas, processamento longo | RLS impecável, porque o banco é a única barreira | Toda falha de policy é vazamento direto |
| Monolito | Uma aplicação, um deploy, um banco | Domínio pequeno, time de uma a três pessoas | Quando partes diferentes precisam escalar ou publicar em ritmos diferentes | Organização interna mínima | Uma falha expõe tudo; superfície única |
| Monolito modular | Um deploy, mas dividido em módulos por domínio, cada um com interface pública e dados próprios | Domínio médio a grande com um time; é o ponto de partida recomendado para plataforma com backend próprio | Quando um módulo precisa de runtime, escala ou isolamento que o processo único não dá | Disciplina de fronteira: módulo não lê tabela de outro, só chama a interface | Fronteira é lógica, não de rede: um módulo comprometido alcança os outros |
| Microsserviços | Serviços independentes, cada um com deploy e banco próprios, conversando por rede | Partes com escala, ritmo de publicação, tecnologia ou exigência de isolamento realmente diferentes | Time pequeno, domínio ainda mudando, sem automação de deploy e de monitoramento | Deploy automatizado, monitoramento, tratamento de falha de rede, consistência eventual | Autenticação entre serviços, mais segredos, mais superfície de rede |
| Funções serverless | Código que roda por evento, sem servidor para manter | Webhooks, tarefas curtas, picos esporádicos | Processamento longo, estado em memória, muitas conexões de banco sem pool | Pool de conexões em modo transação, idempotência | Cada função é um endpoint público a proteger |

## O que a literatura diz

Martin Fowler observa que quase todas as histórias de sucesso com microsserviços começaram com um monolito que ficou grande demais e foi dividido, e que microsserviços cobram um prêmio de custo e risco que só se paga em sistemas complexos ([MonolithFirst](https://www.martinfowler.com/bliki/MonolithFirst.html); [guia de microsserviços](https://www.martinfowler.com/microservices/)). Ele registra também que o caminho gradual para microsserviços funcionou onde já havia um bom desenho modular. O mesmo guia lista pré-requisitos: quem não tem competências de base de operação não deveria adotar o estilo.

A opinião não é unânime, e Fowler diz isso. Para o framework ela vale como ponto de partida, não como regra.

## O que direciona a escolha

| Pergunta | Aponta para |
| --- | --- |
| É CRUD com papéis e pouca regra fora do banco? | Frontend mais BaaS |
| Há regra de negócio, integrações e um time só? | Monolito modular |
| O domínio ainda está sendo descoberto? | Monolito modular; fronteira errada custa caro em microsserviço |
| Uma parte tem carga muito diferente das outras (importação, relatório, IA)? | Extrair só essa parte como worker ou serviço |
| Uma parte precisa de outra linguagem ou runtime? | Extrair só essa parte |
| Uma parte trata dado que exige isolamento (financeiro, saúde)? | Serviço separado com banco e credenciais próprios |
| Há times diferentes publicando em ritmos diferentes? | Microsserviços passam a se pagar |
| Há deploy automatizado, monitoramento e alguém para operar? | Se não, microsserviços estão fora |

Regra de extração: um serviço só sai do monolito com um motivo da tabela acima, nomeado no ADR. "Para ficar mais organizado" não é motivo; organização se resolve com módulo.

## Regras do monolito modular

- Um módulo por domínio do negócio, não por camada técnica.
- Cada módulo expõe uma interface pública; o resto é privado.
- Cada módulo é dono das suas tabelas, de preferência em schema próprio. Outro módulo não faz JOIN nelas; pede pela interface.
- Comunicação entre módulos por chamada de interface ou por evento interno.
- Um teste automatizado verifica as dependências permitidas entre módulos e quebra o build quando alguém fura a fronteira.
- Um módulo bem delimitado é o que torna a extração futura barata.

# 3.2 Comunicação síncrona e assíncrona

Síncrono é quando quem chama espera a resposta. Assíncrono é quando o pedido é registrado e processado depois. A escolha é por operação, não por plataforma.

| Sinal na operação | Escolha | Por quê |
| --- | --- | --- |
| Resposta em menos de um segundo e o usuário precisa dela para continuar | Síncrono | Mais simples de construir, testar e depurar |
| Leva mais que alguns segundos (relatório, importação, IA) | Assíncrono | Requisição longa estoura timeout e prende conexão |
| Depende de sistema externo instável | Assíncrono com retry | A falha do terceiro não vira falha para o usuário |
| Chega em picos (campanha, lote, webhook em rajada) | Assíncrono com fila | A fila absorve o pico e o processamento segue no ritmo que o sistema aguenta |
| Um evento dispara várias reações (e-mail, auditoria, integração) | Evento publicado, vários consumidores | Quem publica não precisa conhecer quem reage |
| Precisa ser tudo ou nada, na mesma transação | Síncrono, mesmo banco | Consistência forte só existe dentro de uma transação |

Como o usuário recebe o resultado de algo assíncrono:

| Forma | Como funciona | Serve quando |
| --- | --- | --- |
| Polling | O cliente pergunta de tempos em tempos se terminou | Simples; resultado em segundos ou minutos; poucos usuários esperando |
| Webhook | O servidor avisa o sistema do cliente quando termina | Integração entre sistemas |
| Tempo real (realtime, SSE, websocket) | O servidor empurra a atualização para a tela | Acompanhamento ao vivo, muitos eventos |
| Notificação | E-mail ou mensagem com o link do resultado | Processos longos, usuário não fica na tela |

O custo do assíncrono: o resultado não é imediato, a mesma mensagem pode ser processada duas vezes, a ordem pode não ser garantida, e depurar exige rastrear o pedido entre componentes. Por isso ele entra por operação e com os padrões da seção 3.3.

# 3.3 Filas, jobs e mensageria

## Peças

| Peça | O que é | Para que serve | Quando não usar |
| --- | --- | --- | --- |
| Q1 — Fila no próprio banco | Tabela de jobs lida com bloqueio de linha, ou extensão de fila do Postgres | Volume baixo a médio; um componente a menos para operar; o job entra na mesma transação do dado | Volume alto e contínuo, que passa a competir com as consultas da aplicação |
| Q2 — Fila em armazenamento rápido | Biblioteca de filas sobre Redis | Jobs com retry, atraso, prioridade e concorrência controlada | Quando perder um job é inaceitável e a persistência do Redis não foi configurada |
| Q3 — Broker gerenciado | Serviço de fila do provedor de nuvem | Volume alto, garantia de entrega, sem operar servidor | Plataforma pequena em VPS única |
| Q4 — Stream de eventos | Log de eventos ordenado e reproduzível | Muitos consumidores, reprocessamento histórico, análise | Quase sempre demais para plataforma pequena |
| Q5 — Agendador | Tarefas por horário | Rotinas, expiração, reenvio, fechamento | Não substitui fila para trabalho disparado por evento |

## Padrões obrigatórios em qualquer fila

| Padrão | O que faz | Por que é obrigatório |
| --- | --- | --- |
| Consumidor idempotente | Processar a mesma mensagem duas vezes produz o mesmo efeito que uma | Filas entregam ao menos uma vez; duplicata é certa, não exceção |
| Retry com espera crescente e variação aleatória | Tenta de novo esperando cada vez mais | Retry imediato derruba o serviço que está tentando voltar |
| Fila de mensagens mortas (DLQ) | Depois de N tentativas, a mensagem sai da fila principal e fica guardada | Uma mensagem defeituosa não pode travar as outras nem sumir |
| Tempo de visibilidade ou trava | Enquanto um worker processa, os outros não pegam a mesma mensagem | Evita processamento duplicado simultâneo |
| Outbox transacional | O evento é gravado na mesma transação do dado e publicado depois | Sem isso, o dado salva e o evento se perde, ou o contrário |
| Contexto na mensagem | A mensagem leva tenant, usuário de origem e id de correlação | O worker roda sem sessão; sem contexto, não há como autorizar nem rastrear |

## Padrões por situação

| Situação | Padrão | Fonte |
| --- | --- | --- |
| Pico de carga derruba o serviço | Nivelamento de carga por fila | [Queue-Based Load Leveling](https://learn.microsoft.com/en-us/azure/architecture/patterns/queue-based-load-leveling) |
| Fila cresce mais rápido do que é consumida | Vários consumidores na mesma fila | [Competing Consumers](https://learn.microsoft.com/en-us/azure/architecture/patterns/competing-consumers) |
| Alguns jobs não podem esperar atrás dos outros | Fila por prioridade | [Priority Queue](https://learn.microsoft.com/en-us/azure/architecture/patterns/priority-queue) |
| Operação atravessa vários serviços e precisa desfazer se falhar | Saga com compensação | [Saga](https://learn.microsoft.com/en-us/azure/architecture/patterns/saga) |
| Dependência fora do ar | Disjuntor | [Circuit Breaker](https://learn.microsoft.com/en-us/azure/architecture/patterns/circuit-breaker) |
| Falha passageira | Nova tentativa | [Retry](https://learn.microsoft.com/en-us/azure/architecture/patterns/retry) |

Os padrões são do catálogo do Azure Architecture Center, que os descreve como aplicáveis a qualquer sistema distribuído, não só ao Azure. Li o índice do catálogo, não cada página.

## O que direciona a escolha da fila

| Pergunta | Aponta para |
| --- | --- |
| Poucos jobs por minuto e já existe Postgres? | Q1 |
| Precisa de atraso, prioridade e muitos workers, e já existe Redis? | Q2 |
| Perder mensagem é inaceitável e não há quem opere servidor de fila? | Q3 |
| Vários sistemas precisam reler o histórico de eventos? | Q4 |
| É só uma rotina diária? | Q5, sem fila |

# 3.4 Banco: conexões, pool e multi-tenant

## Pool de conexões

Cada conexão ao Postgres custa memória e há um teto. Aplicação que abre uma conexão por requisição esgota o banco em pico. O pool mantém poucas conexões abertas e as empresta.

| Modo | Como funciona | Para que serve | Limite |
| --- | --- | --- | --- |
| Conexão direta | A aplicação fala com o Postgres | Backend persistente, com poucas instâncias | Não serve para serverless |
| Pool em modo sessão | Cada cliente segura uma conexão enquanto estiver conectado | Ferramentas e backends que precisam de recursos de sessão | Não multiplica conexões de verdade |
| Pool em modo transação | A conexão é emprestada só durante a transação | Serverless e edge functions, muitas conexões curtas | Recursos de sessão não funcionam |

No Supabase, segundo a [documentação de conexão](https://supabase.com/docs/guides/database/connecting-to-postgres): o modo transação é o indicado para serverless e edge functions e atende na porta 6543; o modo sessão do pooler compartilhado atende na 5432; o pooler compartilhado não suporta prepared statements em modo transação, então eles precisam ser desligados no driver (por exemplo `prepare: false` no Postgres.js e no Drizzle, `pgbouncer=true` no Prisma, `statement_cache_size=0` no asyncpg). A documentação de self-hosting acrescenta que o modo transação não suporta `SET` de sessão, `LISTEN/NOTIFY` nem advisory locks.

Consequência para segurança: em modo transação, o contexto de tenant ou de usuário usado pelas policies não pode ser definido por sessão, porque a próxima requisição pode receber a mesma conexão. Ele é definido dentro da transação e vale só para ela.

Outros controles de conexão: tamanho do pool compatível com o teto do banco; tempo máximo por consulta; tempo máximo de transação parada; usuário de banco da aplicação sem privilégio de administrador.

## Modelos de multi-tenant

| Modelo | Como funciona | Para que serve | Custo |
| --- | --- | --- | --- |
| Tabelas compartilhadas com `tenant_id` e RLS | Todos os clientes nas mesmas tabelas; a policy filtra | Muitos clientes pequenos; operação simples | Uma policy errada vaza entre clientes; exige teste de isolamento |
| Schema por cliente | Mesmas tabelas repetidas em um schema por cliente | Poucos clientes com customização; isolamento mais visível | Migrações multiplicadas; papéis e grants por schema |
| Banco por cliente | Um banco ou projeto por cliente | Exigência contratual ou regulatória de isolamento | Custo e operação por cliente |

O que direciona: número de clientes, exigência de isolamento em contrato, grau de customização por cliente e quem vai rodar as migrações.

## Migrações

Toda mudança de schema é um arquivo versionado, aplicado por pipeline, nunca pelo painel em produção. Mudança que quebra compatibilidade é feita em duas publicações: primeiro adicionar o novo, depois remover o antigo.

# 3.5 Tratamento e processamento de dados

| Situação | Peça | Por quê |
| --- | --- | --- |
| Dado digitado pelo usuário | Validação por schema na borda da API, e de novo no banco por constraint | Frontend valida para ajudar; servidor e banco validam para proteger |
| Planilha ou CSV de cliente (preços, cadastro, estoque) | Importação assíncrona em etapas: receber, validar, mostrar erros, confirmar, aplicar | Arquivo grande estoura requisição; aplicar sem conferência corrompe a base |
| Mesma importação enviada duas vezes | Chave de idempotência por arquivo ou por linha | Evita duplicar registro |
| Integração periódica com outro sistema | Carga em lote com marca do último ponto sincronizado e reconciliação | Recomeça de onde parou; detecta divergência |
| Evento que precisa refletir em segundos | Processamento por evento, com fila | Lote não atende o prazo |
| Lista grande na tela ou na API | Paginação por cursor, com limite máximo | Paginação por número de página degrada e permite extrair a base inteira |
| Exportação grande | Job assíncrono, arquivo em storage privado, link assinado com expiração | Exportação é o caminho mais fácil de vazamento em massa |
| Upload de arquivo | Envio direto ao storage com URL assinada, validação de tipo e tamanho, processamento em worker | Arquivo não passa pela memória da API |
| Relatório pesado | Tabela ou visão pré-calculada, atualizada por job | Consulta analítica não disputa com a operação |
| Dado pessoal em ambiente de teste | Dado fictício ou anonimizado | Regra da Fase 2 |

Toda importação, exportação e carga registra quem fez, quando, quantos registros e o resultado.

# 3.6 Resiliência

| Controle | O que faz | Por quê |
| --- | --- | --- |
| Timeout em toda chamada externa | Desiste depois de um tempo definido | Sem timeout, uma dependência lenta prende todas as conexões |
| Retry só em operação idempotente | Repete o que é seguro repetir | Repetir um pagamento não é seguro sem chave de idempotência |
| Disjuntor | Para de chamar a dependência que está falhando e testa de tempos em tempos | Evita agravar a falha e esgotar recursos |
| Compartimentos | Limite de recursos por tipo de trabalho ou por cliente | Um cliente ou uma rota não consome tudo |
| Limite de taxa e contrapressão | Recusa ou enfileira quando passa do que aguenta | Melhor recusar cedo do que cair |
| Degradação controlada | Com uma parte fora, o resto continua, com aviso | Indisponibilidade parcial em vez de total |
| Verificação de saúde | Endpoint que diz se o serviço e suas dependências respondem | Deploy e monitoramento dependem disso |
| Falha fechada | Erro inesperado resulta em negação e registro | O OWASP Top 10:2025 criou a categoria A10, tratamento incorreto de condições excepcionais, para esse problema |

# 3.7 Cache

| Regra | Por quê |
| --- | --- |
| Cache entra depois de medir, não antes | Cache esconde consulta ruim e adiciona um modo novo de falha |
| A chave inclui o tenant e, quando o dado varia por pessoa, o usuário | Sem isso, um cliente recebe o dado de outro |
| Todo item tem validade e regra de invalidação | Dado velho apresentado como atual é erro de negócio |
| Resposta privada nunca é cacheada na borda como pública | CDN serve a mesma resposta a todos |
| Decisão de autorização não é cacheada sem prazo curto e invalidação na revogação | Usuário removido continuaria com acesso |
| Segredo e dado sensível não entram em cache compartilhado | Cache costuma ter menos controle de acesso que o banco |

# 3.8 Linguagem e stack

A linguagem é escolhida pelo tipo de trabalho e por quem vai manter, não por preferência. Esta seção é critério de escolha, sem fonte oficial que a sustente como regra.

| Tipo de trabalho | Candidatas | Por quê |
| --- | --- | --- |
| Interface web e backend de aplicação | TypeScript | Mesma linguagem no navegador e no servidor; tipos compartilhados entre os dois |
| Funções de borda e webhooks | TypeScript | É o que os runtimes de edge executam |
| Agentes de IA, dados, automação, integração com modelos | Python | Ecossistema de bibliotecas de IA e de dados |
| Serviço de alta concorrência e baixa latência | Go | Binário único, concorrência barata, consumo baixo |
| Regra que precisa ficar colada ao dado | SQL e funções no Postgres | Policies, constraints e triggers valem para qualquer cliente do banco |

Critérios de decisão:

1. O que o time já domina e consegue revisar.
2. Onde o código vai rodar e o que esse ambiente executa.
3. Se existe biblioteca madura para a integração principal.
4. Tipagem e teste: código escrito com agente de programação precisa de tipos e de suíte para ser revisado com segurança.
5. Número de linguagens: no máximo duas por plataforma sem ADR, uma por fronteira.

Regra de negócio em função de banco tem um custo: é mais difícil de testar e de versionar. Vale para o que é proteção de dado; não vale para fluxo de negócio extenso.

## Padrão de stack — proposta para aprovação

Ainda não existe padrão definido. Esta é uma primeira proposta, montada a partir do que já está em uso, para ser aprovada, ajustada ou recusada linha a linha. Até a aprovação, vale o critério da tabela acima.

| Camada | Padrão proposto | Sai do padrão quando |
| --- | --- | --- |
| Frontend | React com TypeScript | A interface é só conteúdo estático |
| Dados, autenticação e storage | Supabase (Postgres, Auth, Storage), com RLS | O cliente exige outro banco ou hospedagem própria |
| Backend de plataforma | Monolito modular em TypeScript | Há motivo de extração da seção 3.1 |
| Funções curtas e webhooks | Edge Functions em TypeScript | O trabalho passa do tempo máximo de execução |
| Agentes de IA e processamento de dados | Python, como serviço ou worker separado | O fluxo é simples o bastante para um orquestrador visual |
| Automação e integrações simples | n8n | A lógica precisa de teste automatizado e laços |
| Fila | Q1 (no banco) como primeira opção; Q2 (Redis) quando houver atraso, prioridade ou volume | Perder mensagem é inaceitável e não há quem opere |
| Onde roda | Escolhido por projeto entre as peças de deploy da seção 3.9; ponto de partida: D1 para frontend simples, Droplet da DigitalOcean (D3) quando houver backend, workers ou n8n | O cliente define o ambiente |
| Segredos | V1 e V2 em plataforma gerenciada; V3 quando houver VPS com mais de um serviço; V7 para pessoas | O cliente exige cofre específico |
| Observabilidade | Logs estruturados e alertas na plataforma; tracing de IA em LangSmith ou Langfuse | — |

Depois de aprovado, o padrão vira um ADR geral, e cada plataforma registra só os desvios.

# 3.9 Onde roda

| Opção | Para que serve | Custo e risco |
| --- | --- | --- |
| Hospedagem de frontend mais BaaS | Plataforma sem backend próprio ou com poucas funções | Limites do provedor; processamento longo não cabe |
| VPS ou droplet com containers | Backend próprio, workers, filas, n8n | Operação é sua: atualização, firewall, backup, monitoramento |
| Containers gerenciados | Backend próprio sem operar servidor | Custo maior; menos controle |
| Funções serverless | Trabalho por evento e picos | Tempo máximo de execução; conexões de banco por pool |

O que direciona: se há processamento longo ou worker; quem opera; onde os dados podem ficar; custo previsível contra custo por uso.

## Peças de deploy

Nenhum provedor é padrão do framework. A hospedagem gerenciada costuma ser o caminho mais fácil, não o único, e a escolha é por plataforma.

| Peça | O que é | Para que serve | Quando não usar | O que passa a ser sua responsabilidade |
| --- | --- | --- | --- | --- |
| D1 — Hospedagem gerenciada de frontend | Plataforma que publica a partir do repositório, com CDN, HTTPS e ambientes de preview (ex.: Vercel, Netlify, Cloudflare Pages) | Frontend e funções curtas; publicar rápido sem operar servidor | Processamento longo, worker, custo por uso imprevisível, exigência de hospedar em ambiente do cliente | Variáveis por ambiente, proteção dos previews, permissões da conta |
| D2 — Estático em storage com CDN | Arquivos do build servidos por armazenamento de objetos e CDN | Site ou aplicação de página única sem servidor próprio | Renderização no servidor, funções | Cabeçalhos de segurança, cache, invalidação, pipeline de publicação |
| D3 — VPS com containers e proxy reverso | Servidor próprio com Docker e um proxy na frente (ex.: Nginx, Caddy, Traefik) | Backend, workers, filas, n8n e também o frontend, tudo no mesmo ambiente; custo fixo | Sem ninguém para manter servidor atualizado | Sistema operacional, firewall, TLS, backup, monitoramento, atualização, rollback |
| D4 — PaaS auto-hospedado | Painel instalado no seu servidor que publica a partir do repositório (ex.: Coolify, Dokploy) | A experiência de "publicar ao dar push" no seu próprio VPS | Quando o painel vira mais uma coisa crítica sem dono | Tudo de D3, mais a segurança e a atualização do painel |
| D5 — Containers gerenciados | O provedor roda seu container e escala (ex.: Cloud Run, [Fly.io](http://Fly.io), Railway, Render) | Backend próprio sem operar servidor | Carga constante e alta, em que o custo por uso passa do custo fixo | Imagem, configuração, segredos, limites de escala e de gasto |
| D6 — Funções na borda ou serverless | Código por evento no provedor (ex.: Edge Functions do Supabase, Workers) | Webhooks, tarefas curtas, picos | Tempo de execução longo, estado em memória | Pool de conexões, idempotência, segredos por função |
| D7 — Orquestrador de containers | Cluster (ex.: Kubernetes) | Muitos serviços, vários times, alta disponibilidade exigida | Plataforma pequena; o custo de operar supera o benefício | Tudo |

As peças se combinam: frontend em D1 ou D2 com backend em D3 ou D5 é uma montagem comum, e D3 sozinho atende a plataforma inteira.

## O que direciona a escolha do deploy

| Pergunta | Aponta para |
| --- | --- |
| É só frontend com BaaS e a prioridade é publicar rápido? | D1 |
| Já existe VPS rodando n8n, banco ou workers? | D3 ou D4, para não espalhar ambientes; por exemplo, Droplet da DigitalOcean |
| O custo precisa ser fixo e previsível? | D3 ou D4 |
| Não há quem mantenha servidor? | D1, D5 ou D6 |
| O cliente exige hospedagem em infraestrutura dele ou em um país específico? | D3, D4 ou a nuvem que ele indicar |
| Há worker, fila ou processamento longo? | D3, D4 ou D5; D1 e D6 não atendem sozinhos |
| O tráfego é esporádico, com picos? | D5 ou D6 |

## O que todo deploy precisa ter, em qualquer peça

- [ ] Publicação por pipeline a partir de um commit revisado; ninguém publica da própria máquina.
- [ ] A suíte de erros e os testes rodam antes de publicar e bloqueiam em caso de reprovação.
- [ ] Ambientes separados, com segredos próprios; preview nunca aponta para dado de produção.
- [ ] HTTPS com renovação automática de certificado.
- [ ] Verificação de saúde e volta rápida para a versão anterior, testada.
- [ ] Migração de banco compatível com a versão anterior do código, para permitir a volta.
- [ ] Registro de quem publicou o quê e quando.

## DigitalOcean no framework

É o provedor de referência para VPS, e cobre quatro peças de uma vez: D3 (Droplet com containers e proxy), D5 (App Platform), D6 (Functions) e D7 (Kubernetes), mais banco gerenciado e storage. Por isso ele é o ponto de partida natural de "onde roda" quando a plataforma precisa de backend, worker ou n8n: um único painel, uma única fatura, crédito inicial para protótipo. O que direciona a saída dele: exigência do cliente por outra nuvem ou região, ou carga que justifique containers gerenciados com escala automática.

Montagem típica em DigitalOcean para uma plataforma: frontend em D1 (ou no próprio Droplet atrás do proxy); Droplet com Docker, proxy reverso, backend, workers e n8n (D3); Postgres gerenciado ou Supabase (dados); Spaces para arquivos; backups do Droplet ligados; firewall da nuvem restringindo as portas ao proxy.

## O que foi conferido de cada produto (12/11/2026)

Preços e limites mudam; a tabela registra o que estava publicado na data e de onde veio. Antes de fechar um projeto, confira de novo na página de preços do produto.

| Produto | Peça | O que foi conferido | Fonte |
| --- | --- | --- | --- |
| Vercel | D1 | O plano gratuito (Hobby) é restrito a uso pessoal e não comercial; projeto de cliente exige o Pro, a US\$ 20 por usuário por mês, mais uso. Funções com Fluid compute: 300 s no Hobby; no Pro, 300 s por padrão, configurável para mais | Documentação da Vercel (plano Hobby e limites de funções); o teto exato do Pro varia entre as fontes (800 s ou 13 min) |
| Netlify | D1 | Cobrança por créditos: Free com 300 créditos por mês e limite rígido; Personal a US$ 9 com 1.000; Pro a US$ 20 com 3.000 e membros ilimitados desde abril de 2026. Deploy, banda, computação e requisições consomem créditos | Changelog da Netlify e resumos que citam a página de preços |
| Cloudflare Pages e Workers | D1, D6 | Arquivos estáticos no Pages sem limite de requisições; funções contam no plano de Workers. Workers Free: 100 mil requisições por dia e 10 ms de CPU por chamada. Workers Paid: mínimo de US\$ 5 por mês, com 10 milhões de requisições e 30 milhões de ms de CPU incluídos; CPU de 30 s por padrão, até 5 min; memória de 128 MB em qualquer plano | Documentação da Cloudflare (preços e limites de Workers) |
| Supabase Edge Functions | D6 | 256 MB de memória; 2 s de CPU por requisição; tempo de relógio de 150 s no plano gratuito e 400 s nos pagos; 150 s sem resposta devolve erro 504. Até 100 segredos por projeto, de até 48 KiB cada | Documentação do Supabase (limites de Edge Functions) |
| Coolify | D4 | Código aberto (Apache 2.0); a versão auto-hospedada é gratuita com todos os recursos; Coolify Cloud a US$ 5 por mês para dois servidores, mais US$ 3 por servidor extra (o painel fica com eles, as aplicações nos seus servidores). Mínimo documentado: 2 núcleos e 2 GB de RAM | Página de comparação do próprio Coolify |
| Dokploy | D4 | Auto-hospedado gratuito; usa Docker, Traefik e tem clusterização por Docker Swarm; Dokploy Cloud a partir de US\$ 4,50 por servidor por mês. A licença é descrita como Apache 2.0 com uma parte proprietária; vale ler antes de uso comercial | Página de comparação do Coolify e resumos de terceiros; não conferido no site do Dokploy |
| Railway | D5 | Plano Hobby a US$ 5 por mês com US$ 5 de uso incluídos; cobrança por uso de CPU, memória e tráfego; serviços não dormem | Comparativos de terceiros, coerentes entre si |
| DigitalOcean Droplets | D3 | Droplet básico a partir de US$ 4 por mês (1 vCPU, 512 MB, 10 GB SSD, 500 GB de transferência); US$ 6 com 1 GB de RAM; cobrança por segundo desde janeiro de 2026, mínimo de 60 s; backups a 20% do preço do droplet; sem camada gratuita permanente, crédito de US\$ 200 por 60 dias para contas novas | Comparativos de terceiros que citam a página de preços (um deles conferido em 3/11/2026); a página oficial não foi aberta |
| DigitalOcean App Platform | D5 | Três sites estáticos gratuitos; aplicação dinâmica a partir de US\$ 5 por mês por container; cobrança por tamanho de container | Comparativos de terceiros |
| DigitalOcean Managed Databases | Dados | Postgres, MySQL e Valkey a partir de US$ 15 por mês em nó único; alta disponibilidade a partir de US$ 60 | Comparativos de terceiros que citam a documentação de preços |
| DigitalOcean Spaces | Dados (storage) | Armazenamento de objetos compatível com S3, com CDN, a partir de US\$ 5 por mês (250 GB mais 1 TB de transferência) | Comparativos de terceiros; uma fonte cita US\$ 21, que parece ser outro plano |
| DigitalOcean Functions | D6 | Cobrança por uso, com cota gratuita mensal (as fontes divergem entre 25 mil e 90 mil GiB-segundos) | Comparativos de terceiros, com divergência |
| DigitalOcean Kubernetes | D7 | Plano de controle gratuito; nós a partir de US\$ 12 por mês | Comparativos de terceiros |
| Render | D5 | Serviço web gratuito dorme depois de 15 minutos sem tráfego e leva de 30 a 60 s para voltar; serviço pago a partir de US\$ 7 por mês por serviço, preço fixo | Comparativos de terceiros, coerentes entre si |
| [Fly.io](http://Fly.io) | D5 | Cobrança por uso, sem plano fixo; as fontes divergem sobre a existência de camada gratuita para contas novas | Comparativos de terceiros, com divergência |
| Cloud Run | D5 | Não conferido | — |
| Nginx, Caddy, Traefik | D3 | Não conferidos; são proxies de código aberto, sem preço de licença | — |

Duas consequências práticas do que foi conferido:

- **Vercel gratuita não serve para projeto de cliente.** Ou entra o Pro no custo do projeto, ou a peça é outra.
- **Função de borda não é lugar de processamento pesado.** Os 2 s de CPU do Supabase e os 128 MB do Cloudflare decidem cedo se a operação vai para um worker.

# 3.10 Canvas da plataforma e ordem de montagem

O desenho é feito antes do código, em um quadro com sete colunas e as faixas de fronteiras de confiança, onde roda, Matriz ativada e segurança por coluna. O template está anexado na Etapa 0, no início deste documento; o modelo são as sete colunas: Usuários, Frontend, Borda, Backend, Assíncrono, Dados, Integrações. Nunca se parte de um quadro em branco.

## O prompt que pede o desenho

```txt
Desenhe a arquitetura desta plataforma no quadro do framework.

O quadro tem sete colunas fixas: 1 Usuários, 2 Frontend, 3 Borda, 4 Backend, 5 Assíncrono,
6 Dados, 7 Integrações. Faixas: Fronteiras de confiança, Onde roda, Matriz ativada, Segurança
por coluna, Regra. Não invente colunas.

Use docs/discovery/ e docs/sources/. Para cada coluna: uma peça do catálogo (estilo 3.1,
fila Q1-Q5, pool e multi-tenant 3.4, deploy D1-D7, cofre V1-V7), o porquê, a hipótese e
o que a confirma, os controles da Matriz que ela ativa. Para cada seta, onde a autorização
acontece. Marque as peças descartadas com o motivo.

Entregue o .excalidraw.json em docs/architecture/diagrams/, a tabela em docs/architecture/canvas.md,
o PLATAFORMA.md com uma linha por peça e o link do ADR, as seções ativadas em
docs/seguranca/matriz.md e a lista do que não conseguiu responder. Não preencha lacunas com suposição.
```

| Coluna | O que se decide | O que direciona |
| --- | --- | --- |
| Usuários e papéis | Quem usa, com que permissão, de que tenant | Fase 0 |
| Frontend | Aplicação web, o que roda no navegador | Tipo de interface; tempo real ou não |
| Borda | CDN, WAF, limite de taxa | Exposição pública; perfil de tráfego |
| Backend | Estilo (3.1), módulos, linguagem (3.8) | Complexidade da regra; time |
| Assíncrono | Fila, jobs, agendador (3.3) | Operações longas, picos, integrações instáveis |
| Deploy | Peça de deploy por componente (3.9) | Quem opera; custo fixo ou por uso; exigência do cliente |
| Dados | Banco, modelo multi-tenant, pool, storage, cache (3.4, 3.7) | Número de clientes; isolamento exigido |
| Integrações | APIs externas, webhooks, n8n, IA | Mapa de integrações da Fase 0 |

Faixas: **fronteiras de confiança**, marcando onde entra dado não confiável e onde cada autorização é aplicada; e **onde roda**, com observabilidade e deploy.

Ordem de montagem:

1. Usuários, papéis e tenants.
2. Dados: entidades principais e classificação.
3. Operações críticas e operações longas.
4. Estilo de arquitetura.
5. Para cada operação longa ou instável: síncrono ou assíncrono, e qual fila.
6. Modelo multi-tenant e modo de conexão.
7. Integrações e como cada uma falha.
8. Linguagem por fronteira.
9. Onde roda, e qual cofre guarda os segredos de cada componente (8.1).
10. Fronteiras de confiança e ponto de autorização de cada seta.
11. Seções da Matriz de Segurança que a arquitetura escolhida ativa (3.11).
12. ADR de cada escolha material e plano por fases.

# 3.11 Segurança por decisão de arquitetura

Cada escolha de arquitetura liga controles específicos da Matriz de Segurança.

| Se a arquitetura tem | Seções da Matriz que passam a ser obrigatórias |
| --- | --- |
| Frontend mais BaaS | E (banco e RLS), B (chaves no frontend), D (isolamento) |
| Backend próprio | C, D, F |
| Fila, jobs ou agendador | M (assíncrono) |
| Mais de um serviço, ou monolito modular com módulo sensível | N (comunicação entre serviços e módulos) |
| Pool de conexões, cache, importação ou exportação | O (cache, pool e tratamento de dados) |
| Dado pessoal | H e P (LGPD) |
| Painel administrativo ou acesso de suporte | Q (acesso privilegiado) |
| Qualquer segredo ou API key | B (cofres e chaves), com o inventário da seção 8.1 |
| IA | K |
| VPS, containers, CI/CD | I |
| Fluxo de negócio que muda estado, dinheiro, estoque, reserva, permissão ou aprovação | S (integridade de regras e fluxos de negócio) |
| Dado com sigilo de longa duração, ou criptografia própria da plataforma | H com inventário criptográfico e plano pós-quântico (H-10 a H-15) |
| Primeira revisão de uma plataforma que já estava pronta, ou reavaliação com pendências | T (plano de evolução da revisão) |

# 4. Fase 2 — Modelagem de dados e privacidade

- [ ] Modelar entidades, relações, tenant\_id, ownership e papéis.
- [ ] Definir quem pode ler, criar, alterar, excluir e exportar cada entidade.
- [ ] Classificar dados por sensibilidade e finalidade.
- [ ] Aplicar minimização: evitar campos que não tenham finalidade clara.
- [ ] Definir retenção, exclusão, anonimização/pseudonimização e atendimento aos direitos aplicáveis da LGPD.
- [ ] Definir campos que podem aparecer no frontend, em relatórios, logs e respostas de API.
- [ ] Planejar índices, constraints, integridade referencial e transações.
- [ ] Definir backup, restauração e retenção.

**Regra:** anonimizar não é apenas esconder nome na interface. Pseudonimização ainda pode permitir reidentificação e continua exigindo proteção. Usar dados fictícios ou devidamente sanitizados em desenvolvimento e testes.

# 5. Fase 3 — Banco, roles e RLS

Para Supabase/PostgreSQL:

- [ ] Habilitar RLS em toda tabela acessível por APIs expostas.
- [ ] Criar policies específicas para SELECT, INSERT, UPDATE e DELETE.
- [ ] Usar USING e WITH CHECK corretamente.
- [ ] Aplicar isolamento por usuário e tenant no banco, não apenas com filtros do frontend.
- [ ] Revisar views, RPC/functions, triggers, Storage e Edge Functions.
- [ ] Separar roles de aplicação e privilégios administrativos.
- [ ] Revisar GRANT/REVOKE e impedir privilégios excessivos.
- [ ] Testar com usuário anônimo, usuário autenticado, usuário de outra empresa e administrador.
- [ ] Verificar consultas diretas pela API, e não apenas pela interface.
- [ ] Validar backups e teste de restauração.

**Chaves Supabase:** publishable/anon é destinada a ambientes cliente e pode ser visível; sua segurança depende de RLS e grants. Secret/service\_role é privilegiada, pode ignorar RLS e deve ficar exclusivamente em ambiente confiável no servidor. Nunca colocar essa chave no bundle do frontend.

**Gate:** nenhuma tabela com dados privados entra em produção sem RLS/policies revisadas e testes de isolamento.

# 6. Fase 4 — Autenticação, autorização e sessões

## Autenticação

- [ ] Preferir provedor maduro (por exemplo, Supabase Auth) em vez de implementar armazenamento de senha e emissão de sessão do zero.
- [ ] Implementar login, cadastro, verificação de e-mail, recuperação e redefinição de senha.
- [ ] Definir MFA/passkeys conforme risco e perfil da plataforma.
- [ ] Evitar mensagens que permitam enumeração de contas.
- [ ] Aplicar rate limit em login, cadastro, recuperação e confirmação.
- [ ] Proteger fluxos de troca de e-mail, senha e fator de autenticação.
- [ ] Exigir reautenticação em operações de alto risco quando apropriado.

## Autorização

- [ ] Separar autenticação (quem é) de autorização (o que pode fazer).
- [ ] Validar identidade e permissão no servidor em cada operação protegida.
- [ ] Implementar RBAC/ABAC e permissões por recurso/ação.
- [ ] Verificar ownership e tenant em toda leitura ou alteração por ID.
- [ ] Não confiar em papel, user\_id, tenant\_id ou flags enviados pelo frontend.
- [ ] Aplicar deny by default e registrar mudanças de privilégio.

## Sessão e “lembrar-me”

- [ ] Definir duração idle e duração máxima da sessão.
- [ ] Rotacionar identificador/token após login e elevação de privilégio.
- [ ] Invalidar sessão no logout e permitir revogação de outras sessões.
- [ ] Configurar cookies Secure, HttpOnly e SameSite de acordo com o fluxo.
- [ ] Avaliar proteção CSRF quando autenticação usa cookies.
- [ ] Não guardar senha nem credenciais de sessão em localStorage/sessionStorage sem uma arquitetura explicitamente justificada.
- [ ] “Lembrar-me” deve usar persistência controlada pelo provedor, expiração e revogação — nunca salvar a senha para facilitar o próximo login.

**Gate:** não basta esconder menus. Tentar a mesma operação pela API com um usuário sem permissão deve resultar em bloqueio.

# 7. Fase 5 — Backend e APIs

- [ ] Inventariar endpoints, métodos, papéis exigidos e dados retornados.
- [ ] Tratar Server Actions/Server Functions e Route Handlers do Next.js como superfície de endpoint invocável por POST/requisição direta; validar autenticação, autorização, tenant/ownership e schema dentro de cada função, sem confiar em controles da interface.
- [ ] Autenticar endpoints privados e autorizar cada operação.
- [ ] Validar schema, tipo, tamanho, formato, limites e allowlists.
- [ ] Implementar DTOs/allowlists contra mass assignment: não aceitar propriedades arbitrárias do JSON.
- [ ] Usar queries parametrizadas e evitar SQL dinâmico inseguro.
- [ ] Minimizar e sanitizar/serializar respostas: retornar somente campos necessários.
- [ ] Não expor stack trace, SQL, caminhos internos, segredos ou PII desnecessária.
- [ ] Aplicar rate limit por IP, usuário, tenant, rota e custo.
- [ ] Aplicar quotas, timeouts, limites de payload, paginação e limites de exportação.
- [ ] Implementar idempotência em ações repetíveis/críticas.
- [ ] Proteger webhooks com assinatura, timestamp, segredo e prevenção de replay.
- [ ] Configurar CORS por origem, método e header necessários. CORS não substitui autenticação/autorização.
- [ ] Proteger operações de alto impacto com confirmação e/ou reautenticação.
- [ ] Validar no servidor cada transição de estado e cada invariante do processo; valores como preço, desconto, saldo, estoque, ownership, tenant e status não são confiados ao cliente.
- [ ] Aplicar idempotência, transações/atomicidade e controle de concorrência a operações em que repetição ou corrida possa gerar efeito duplicado ou estado inconsistente.

# 8. Fase 6 — Segredos e criptografia

- [ ] Mapear API keys, tokens, senhas de banco, certificados, chaves privadas e chaves de criptografia.
- [ ] Manter segredos fora do código, frontend, Git, imagens Docker, URLs, respostas e logs.
- [ ] Usar secret manager/vault conforme ambiente; restringir leitura por serviço e pessoa.
- [ ] Separar credenciais por ambiente e por serviço.
- [ ] Implementar rotação, expiração e revogação; registrar procedimento para vazamento.
- [ ] Ativar secret scanning e push protection no repositório, quando disponível.
- [ ] Usar HTTPS/TLS em trânsito e criptografia em repouso do provedor.
- [ ] Usar criptografia por campo apenas quando a classificação e o risco justificarem.
- [ ] Não criptografar senha para depois descriptografar: armazenar hash de senha resistente (preferir Argon2id; usar o mecanismo do provedor quando ele gerencia autenticação).
- [ ] Separar chaves dos dados criptografados e definir rotação/backup das chaves.
- [ ] Não inventar algoritmos ou criptografia própria.
- [ ] Manter inventário criptográfico por finalidade e trecho: TLS/key exchange, certificados/assinaturas, JWT/OIDC, mTLS, SSH/VPN, assinatura de artefatos, banco/storage, KMS/HSM e backups; registrar algoritmo, biblioteca/runtime, versão, fornecedor, responsável e vida útil dos dados protegidos (Matriz H-10).
- [ ] Avaliar prontidão pós-quântica separando acordo de chaves (ML-KEM/híbridos) de assinaturas (ML-DSA/SLH-DSA); verificar cada conexão cliente→edge, edge→origin e serviço→serviço, sem inferir segurança ponta a ponta a partir de um único teste de navegador (H-11 a H-13).
- [ ] Planejar agilidade criptográfica: atualizar algoritmos e bibliotecas sem reescrever o sistema, testar interoperabilidade, tamanho dos artefatos, fallback/downgrade, rotação e recuperação; priorizar dados com sigilo de longa duração e sistemas críticos (H-14, H-15).

# 8.1 Cofres de segredos e API keys

Uma API key é identidade e, em serviços pagos como modelos de IA, também é dinheiro. O problema raramente é uma chave mal guardada; é a mesma chave espalhada em vários lugares, sem dono, sem validade e sem registro de quem leu.

## O que a OWASP recomenda

Do [Secrets Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html), lido por trechos:

- **Centralizar e padronizar** armazenamento, provisionamento, auditoria, rotação e gestão. Padronizar pode significar mais de um cofre, desde que o ciclo de vida seja o mesmo em todos.
- **Menor privilégio por segredo:** controle de acesso em cada objeto; engenheiros não têm acesso a todos os segredos do cofre.
- **Automatizar a rotação,** porque a manual gera erro. O padrão tem quatro passos: criar o novo segredo, definir, testar, finalizar.
- **Segredos dinâmicos sempre que possível:** credencial gerada por sessão, com validade curta, que expira sozinha se for roubada.
- **O segredo que abre o cofre fica em outro lugar.** Sempre existem pelo menos dois sistemas.
- **Serviços não compartilham o mesmo segredo,** ou não dá para saber de onde veio um vazamento.

## Peças de cofre

| Peça | O que é | Para que serve | Limite |
| --- | --- | --- | --- |
| V1 — Variáveis do provedor de hospedagem | Segredos cadastrados no painel do host e injetados como variável de ambiente | Aplicação em plataforma gerenciada, poucos segredos | Sem rotação automática; auditoria de leitura limitada; uma cópia por ambiente e por projeto |
| V2 — Cofre dentro do banco | Segredos cifrados no Postgres, lidos por funções, triggers e webhooks (ex.: Supabase Vault) | Segredo que o próprio banco precisa usar | Não é cofre de infraestrutura; quem tem privilégio no banco lê |
| V3 — Gerenciador de segredos como serviço | Serviço central que guarda, versiona, audita e sincroniza segredos para os ambientes | VPS com vários serviços, vários ambientes, mais de uma pessoa | Mais um fornecedor com acesso aos segredos; custo |
| V4 — Secret manager da nuvem, com KMS | Cofre do provedor de nuvem, acessado pela identidade da carga de trabalho | Plataforma que roda nessa nuvem; dispensa chave estática para ler o cofre | Prende ao provedor; exige configurar identidade e permissão |
| V5 — Cofre próprio | Servidor de cofre operado por você, com segredos dinâmicos | Muitos serviços, exigência de credencial de curta duração | Operar o cofre é um trabalho; ele vira ponto único de falha |
| V6 — Credenciais do orquestrador | Gerenciador de credenciais do n8n, protegido pela chave de criptografia da instância | Credenciais usadas dentro dos fluxos | Só serve aos fluxos; a chave de criptografia precisa de cofre próprio e backup |
| V7 — Cofre de pessoas | Gerenciador de senhas do time | Logins de painéis, códigos de recuperação, o segredo raiz dos outros cofres | Nunca é lido por aplicação |

As peças se combinam. Uma plataforma típica usa V1 para o frontend e as funções, V2 para o que o banco chama, V6 se houver n8n e V7 para as pessoas. V3, V4 ou V5 entram quando há backend próprio em servidor.

## O que direciona a escolha

| Pergunta | Aponta para |
| --- | --- |
| A aplicação roda só em plataforma gerenciada, com poucos segredos? | V1 |
| O banco precisa chamar um serviço externo? | V2 para esse segredo |
| Há VPS com vários serviços e ambientes? | V3 |
| Roda em uma nuvem com identidade de workload? | V4 |
| O cliente exige credencial de curta duração ou auditoria de cada leitura? | V4 ou V5 |
| Mais de uma pessoa precisa de acesso, com níveis diferentes? | V3 em diante; V1 não separa bem |
| Agente de programação trabalha no repositório? | Qualquer peça que entregue o segredo ao processo sem arquivo legível no workspace (seção 10.1) |

## Produtos de cofre conferidos (12/11/2026)

| Produto | Peça | O que foi conferido | Fonte |
| --- | --- | --- | --- |
| Segredos de Edge Functions do Supabase | V1 | Até 100 segredos por projeto, de até 48 KiB; nomes não podem começar com `SUPABASE_` | Documentação do Supabase |
| Infisical | V3 | Núcleo de código aberto, auto-hospedável sem custo de licença; nuvem com camada gratuita; rotação, controle por papel e retenção de auditoria nos planos pagos; segredos dinâmicos em plano superior | Blog do Infisical e resumos de terceiros; os preços divergem entre as fontes |
| Doppler | V3 | Serviço proprietário; camada gratuita para poucos usuários; rotação automática e SSO em plano pago; auto-hospedagem e segredos dinâmicos só no plano Enterprise | Resumos de terceiros |
| AWS Secrets Manager | V4 | Cobrança por segredo por mês (US\$ 0,40) mais chamadas de API | Resumos de terceiros, coerentes entre si |
| Bitwarden Secrets Manager | V3 | Código aberto; plano gratuito com segredos ilimitados, até 2 usuários, 3 projetos e 3 machine accounts; Teams a US$ 6 por usuário por mês (20 machine accounts) e Enterprise a US$ 12 (50, com opção de auto-hospedar); US\$ 1 por machine account extra; acesso por CLI (`bws`) e integrações de CI | Página de planos da Bitwarden |
| Bitwarden (gerenciador de senhas) | V7 | Código aberto. Uso individual: plano gratuito; Premium a US\$ 19,80 por ano. Uso de empresa: Teams a US\$ 4 e Enterprise a US\$ 6 por usuário por mês, cobrança anual, com teste grátis e sem plano gratuito de empresa; Enterprise permite auto-hospedar. Existe uma organização gratuita de compartilhamento limitada a 2 pessoas e 2 coleções | Página de preços e central de ajuda da Bitwarden; Premium por comparativo de terceiros (5/11/2026) |
| 1Password | V7 e V3 | Gerenciador de senhas pago, com CLI (`op`): o arquivo `.env` guarda referências `op://cofre/item/campo` em vez de valores, e `op run` resolve as referências e entrega os segredos só ao processo que ele inicia; service accounts para automação; Environments em beta | Documentação de desenvolvedor da 1Password |
| dotenvx | Formato, não cofre | Cifra os valores do `.env` com chave pública (secp256k1, ECIES com AES-256-GCM); o `.env` cifrado pode ir para o Git; a chave privada fica em `.env.keys` (cabeçalho `!DOTENV_PRIVATE_KEYS!`), que não pode ser versionado; uma chave por ambiente (`DOTENV_PRIVATE_KEY_PRODUCTION`, `DOTENV_PRIVATE_KEY_CI`) | Documentação do pacote e tutoriais de terceiros |
| Google Secret Manager, Azure Key Vault, HashiCorp Vault, gerenciador de credenciais do n8n | V4, V5, V6 | Não conferidos | — |

## Bitwarden, Bitwarden Secrets Manager, Infisical e Doppler: qual é qual

| Produto | Guarda o quê | Quem lê | Código aberto e auto-hospedagem | Peça |
| --- | --- | --- | --- | --- |
| Bitwarden (gerenciador de senhas) | Logins, senhas, códigos de recuperação, notas seguras | Pessoas, pelo app e pela extensão do navegador | Sim | V7 |
| Bitwarden Secrets Manager | Chaves de API, strings de conexão, certificados de aplicação | Máquinas, por machine accounts e CLI (`bws`) | Sim; auto-hospedagem no plano Enterprise | V3 |
| Infisical | Segredos de aplicação, por projeto e ambiente | Máquinas e desenvolvedores, por CLI, SDK e integrações | Núcleo aberto, auto-hospedável sem custo de licença | V3 |
| Doppler | Segredos de aplicação, por projeto e ambiente | Máquinas e desenvolvedores, por CLI e integrações | Proprietário; auto-hospedagem só no Enterprise | V3 |

Os dois produtos da Bitwarden são serviços diferentes na mesma conta: o gerenciador de senhas é para gente; o Secrets Manager é para aplicações e agentes, dentro de uma organização. Infisical e Doppler fazem o mesmo papel do Secrets Manager e não substituem o gerenciador de senhas. A diferença entre eles: o Infisical pode rodar no seu Droplet sem pagar licença; o Doppler é só serviço, mais polido, e cobra pelo que o Infisical entrega aberto.

## Arquivo .env cifrado (dotenvx e similares)

O dotenvx é do mesmo autor do dotenv, a biblioteca de `.env` mais usada no ecossistema Node. Ele não é um cofre: é um jeito de guardar o `.env` cifrado dentro do repositório. O problema só muda de lugar, para a chave privada, e o framework trata assim:

| Arquivo | Pode ir para o Git? | Onde fica |
| --- | --- | --- |
| `.env`, `.env.production` com valores `encrypted:` | Sim | Repositório |
| `.env.keys` com `DOTENV_PRIVATE_KEY` | Nunca | Fora da pasta do projeto, em um cofre (V3 ou V7); em produção e CI, como variável de ambiente do provedor (V1) |

O ponto que mais importa com agentes de código: o agente lê o `.env` cifrado sem problema, mas se o `.env.keys` estiver dentro da pasta do projeto, ele lê a chave também e o ganho some, porque `.gitignore` não impede leitura. Regra: `.env.keys` nunca fica no workspace; a chave entra no processo na hora de rodar, vinda do cofre (por exemplo `op run -- dotenvx run -- npm start`, com `DOTENV_PRIVATE_KEY` como referência no 1Password, ou o equivalente com `bws run`).

Quando usar: projeto pequeno, uma ou duas pessoas, que quer o `.env` versionado e sem serviço externo. Quando não usar sozinho: vários serviços, rotação frequente ou exigência de auditoria de quem leu cada segredo; aí entra V3.

## Configuração por projeto (Bitwarden Secrets Manager e bws)

Feita uma vez por computador e uma vez por projeto. O passo a passo completo, com telas e comandos, fica no guia de senhas e segredos do projeto.

| Quando | O quê | Quem |
| --- | --- | --- |
| Uma vez por computador | Instalar o `bws` (releases oficiais da Bitwarden); conta de máquina `dev-local` criada; token gerado e guardado no Password Manager | Responsável |
| Uma vez por projeto | Criar o projeto no Secrets Manager; dar "Pode ler" para `dev-local` e `producao`; cifrar `.env.local`, `.env` e `.env.production` com dotenvx (ambientes abaixo); copiar as linhas do `.env.keys` para segredos de mesmo nome; anotar o id do projeto no `AGENTS.md` e no script `dev:seguro`; tirar o `.env.keys` da pasta | Responsável nos passos do Bitwarden e do `.env.keys`; agente de código no script e no `AGENTS.md` |
| Toda vez que for rodar | Definir `BWS_ACCESS_TOKEN` só no terminal que roda o projeto e rodar `npm run dev:seguro` | Responsável |

## Ambientes: local, dev e produção

Toda plataforma tem até três ambientes. O código é o mesmo em todos; mudam o banco, o lugar onde roda e o arquivo `.env` cifrado que abre. O passo a passo fica no guia de senhas e segredos do projeto.

| Ambiente | Banco | Onde roda | Arquivo cifrado | Chave privada no cofre | Conta de máquina |
| --- | --- | --- | --- | --- | --- |
| local | Postgres local | Computador do responsável | `.env.local` | `DOTENV_PRIVATE_KEY_LOCAL` | `dev-local` |
| dev | Supabase Dev | Computador do responsável | `.env` | `DOTENV_PRIVATE_KEY` | `dev-local` |
| produção | Supabase Prod (ou Postgres gerenciado) | VPS (D3) ou plataforma da seção 3.9 | `.env.production` | `DOTENV_PRIVATE_KEY_PRODUCTION` | `producao` |

Regras:

- **Quem separa os ambientes é o arquivo.** As mesmas variáveis, com os mesmos nomes, aparecem nos três arquivos, com valores diferentes. O `dotenvx run -f <arquivo>` escolhe qual arquivo abre.
- **Um projeto do Secrets Manager por plataforma, com as três chaves.** O projeto recebe "Pode ler" de `dev-local` e de `producao`.
- **Conta de máquina responde "qual máquina", não "qual ambiente".** `dev-local` roda local e dev. `producao` existe só no servidor. Cada token leva o nome do lugar onde está instalado, para que seja revogado sozinho.
- **Banco de produção só é alcançado por produção.** Local e dev não têm a URL nem a chave do Supabase Prod e não usam dado real de cliente (seção 4).
- **Migração passa pelos três ambientes.** O mesmo arquivo de migração roda em local, depois em dev e por último em produção, pelo pipeline (seção 3.4).
- **Risco aceito no plano gratuito:** com as três chaves no mesmo projeto, o token da `dev-local` também abre a chave de produção. Quando o cofre passar para o plano Teams, cada plataforma vira `<app>-dev` (lido pela `dev-local`) e `<app>-prod` (lido só pela `producao`). A Matriz registra isso na seção B, controle "Leitura de produção a partir do dev".

## Regra obrigatória no AGENTS.md

Todo projeto, de agente ou de plataforma, leva este bloco no `AGENTS.md`, que o `CLAUDE.md` importa, desde a Etapa 0 (passo 0.5). Ele é a instrução; a barreira técnica é o `.env.keys` estar fora da pasta e o token só existir no terminal do responsável. As duas coisas juntas.

```markdown
## Segredos — regra obrigatória

Este projeto usa .env cifrado com dotenvx. As chaves privadas ficam no Bitwarden Secrets Manager (projeto: <nome-do-projeto>, id: <id-do-projeto>). O id não é segredo.

O agente:
- pode ler e versionar o .env e o .env.production cifrados (valores "encrypted:");
- nunca abre, lê, imprime, copia ou resume .env.keys, nem qualquer arquivo com chave privada, token ou senha;
- nunca roda comandos que exibem segredos: dotenvx decrypt, dotenvx get, bws secret get, bws secret list, printenv, env, Get-ChildItem Env:, echo de variáveis de ambiente;
- nunca roda bws run nem npm run dev:seguro; quem roda a aplicação com segredos é o responsável, no terminal dele;
- quando precisar de uma variável secreta nova, informa o nome e pede para o responsável rodar: npx dotenvx set NOME_DA_VARIAVEL
- se encontrar um segredo em texto (código, log, documento, commit), para, avisa o responsável e não repete o valor.
```

Para reforçar no Claude Code, acrescente regras de negação de leitura em `.claude/settings.json`:

```json
{
  "permissions": {
    "deny": ["Read(./.env.keys)", "Read(./**/.env.keys)"]
  }
}
```

Confira as regras com o comando `/permissions` dentro do Claude Code; a sintaxe de permissões pode mudar entre versões.

## Identidade dos commits — regra obrigatória no AGENTS.md

Todo commit de um projeto sai com a identidade do responsável, inclusive os feitos pelo Claude Code ou por qualquer agente de código. O repositório é portfólio e registro de autoria: o histórico mostra quem responde pelo projeto, não a ferramenta usada. Nas sessões do Claude Code na nuvem, os commits saem com o Claude como autor por padrão; por isso a regra entra no `AGENTS.md` no passo 0.5 da Etapa 0, junto da regra de segredos.

Na máquina do responsável, uma vez:

```bash
git config --global user.name "Matheus Pereira Ribeiro"
git config --global user.email "247633548+mathpr9-code@users.noreply.github.com"
```

Bloco do `AGENTS.md`:

```markdown
## Commits — regra obrigatória

Todo commit deste repositório sai com a identidade do Matheus:
- autor e committer: Matheus Pereira Ribeiro <247633548+mathpr9-code@users.noreply.github.com>
- antes do primeiro commit da sessão, conferir com git config user.name e git config user.email;
  se estiver diferente, configurar no repositório com git config user.name e git config user.email
- co-autoria também no nome do Matheus: a mensagem termina com a linha
  Co-Authored-By: Matheus Pereira Ribeiro <247633548+mathpr9-code@users.noreply.github.com>;
  nenhum outro nome, nenhuma linha de co-autoria do agente, sem link de sessão e sem
  assinatura de ferramenta, na mensagem de commit e na descrição de PR;
- mensagem de commit em português, dizendo o que mudou e por quê.
```

Conferência: `git log -5 --format='%an <%ae> | %s'` mostra o responsável como autor de todos os commits, e `git log -5 --format='%(trailers:key=Co-Authored-By)'` mostra só o responsável na linha `Co-Authored-By`. Se um commit já saiu com outro autor e ainda não foi enviado ao GitHub, corrigir com `git commit --amend --reset-author --no-edit` (só o último commit).

## Escolha padrão — proposta

| Para quê | Escolha | Alternativa | Por quê |
| --- | --- | --- | --- |
| Senhas e chaves das pessoas (painéis, provedores, bancos, códigos de recuperação) | Bitwarden (V7) | 1Password | Código aberto, plano gratuito, um dos dois mais usados no mercado; 1Password se quiser a melhor integração de desenvolvedor e aceitar pagar |
| Segredos das aplicações e dos agentes | Bitwarden Secrets Manager, plano gratuito (V3) | 1Password com `op run` e service account; Infisical auto-hospedado no Droplet | Mesmo fornecedor das senhas; o plano gratuito cobre um operador sozinho (3 projetos, 3 machine accounts); passa para Teams quando houver mais projetos |
| `.env` versionado no repositório | dotenvx, com a chave privada no cofre | Sem `.env` no repositório, só referências ao cofre | Mantém a configuração junto do código sem expor valores |
| Produção e CI | Variáveis do provedor (V1), alimentadas a partir do cofre | Integração nativa do cofre com o CI | O provedor injeta no processo; ninguém copia valor à mão |

**Notion, documentos, planilhas e chat não são cofre.** Eles não cifram o conteúdo de ponta a ponta, não registram quem leu cada valor, e entram em busca, histórico de versões, compartilhamentos e integrações, incluindo conectores de IA. O que pode ficar no Notion é o inventário de segredos (abaixo): nome, serviço, cofre, dono e validade, nunca o valor. Ao migrar, cada chave que esteve no Notion deve ser trocada (rotacionada) depois de ir para o cofre, porque o valor antigo continua no histórico da página.

## Regras para API keys

- [ ] Uma chave por ambiente e por serviço. Quando o custo é do cliente, uma chave por cliente.
- [ ] Escopo mínimo e restrição de uso (origem, domínio, modelo, endpoint) sempre que o provedor oferecer.
- [ ] Teto de gasto e alerta configurados no provedor, para toda chave de serviço pago.
- [ ] Chave de terceiro nunca vai ao navegador: o frontend chama o backend, e o backend chama o terceiro.
- [ ] Chave fornecida pelo cliente é cifrada ao guardar, nunca devolvida inteira (mostrar só os últimos caracteres), nunca registrada em log e apagável pelo cliente.
- [ ] Rotação com sobreposição: criar a nova, publicar, testar, revogar a antiga.
- [ ] Nenhuma chave em URL, mensagem de erro, trace, screenshot ou prompt.
- [ ] Chave sem uso é revogada; o último uso é conferido na revisão periódica.
- [ ] Vazou ou apareceu onde não devia: revogar primeiro, investigar depois.

## Inventário de segredos

Uma linha por segredo, sem o valor:

| Campo | Conteúdo |
| --- | --- |
| Nome | Nome da variável ou do segredo |
| Serviço e escopo | De qual provedor, com que permissão |
| Ambiente | Desenvolvimento, staging ou produção |
| Cofre | Em qual peça (V1 a V7) está guardado |
| Consumidores | Quais serviços e quais pessoas leem |
| Dono | Quem responde por ele |
| Criado em e validade | Quando nasceu e quando deve ser trocado |
| Rotação | Automática ou manual, com o procedimento |
| Último uso | Conferido na revisão |

# 9. Fase 7 — Frontend, navegador e headers

- [ ] Tratar todo dado do navegador como controlável pelo usuário.
- [ ] Não inserir segredo privilegiado no bundle JavaScript.
- [ ] Verificar XSS e codificação contextual; sanitizar HTML quando realmente necessário.
- [ ] Configurar Content-Security-Policy de acordo com os recursos usados.
- [ ] Configurar HSTS, X-Content-Type-Options, Referrer-Policy e Permissions-Policy.
- [ ] Proteger framing com CSP frame-ancestors e/ou X-Frame-Options quando apropriado.
- [ ] Revisar cookies, storage, source maps e mensagens de erro.
- [ ] Não colocar token ou dado sensível em query string/URL.
- [ ] Garantir HTTPS e redirect para HTTPS.
- [ ] Revisar scripts e bibliotecas de terceiros.
- [ ] Telas seguem o `DESIGN.md`; a Impeccable audita a interface (`/audit`) antes do gate.

# 10. Fase 8 — Infraestrutura, Cloudflare, hosting e dependências

- [ ] Configurar Cloudflare WAF, rate limiting e bot protection de acordo com rotas e perfil de tráfego.
- [ ] Entender que Cloudflare não substitui autorização no backend nem RLS.
- [ ] Proteger DNS, domínios, certificados, subdomínios e regras de proxy.
- [ ] Separar variáveis e permissões de desenvolvimento, preview/staging e produção.
- [ ] Proteger com MFA e menor privilégio o painel e as contas de todo provedor usado: hospedagem, DNS e borda, banco, repositório e servidor.
- [ ] Manter serviços, runtime, imagens e dependências atualizados.
- [ ] Fazer análise de dependências (SCA), análise estática (SAST) e secret scanning no CI.
- [ ] Proteger workflows de CI/CD, tokens, artefatos e permissões de deploy.
- [ ] Em Docker, usar imagens confiáveis, usuário não-root, portas mínimas e secrets fora da imagem.
- [ ] Restringir SSH e portas administrativas; preferir chave, MFA e acesso controlado.

# 10.1 — Controles para agentes de desenvolvimento e acesso ao workspace

Codex, Claude Code e outros agentes de programação podem receber acesso a arquivos, terminal, Git, rede, Docker, SSH e ferramentas locais conforme as permissões concedidas e a configuração de sandbox. Se um arquivo .env estiver acessível ao agente, ele poderá ser lido mesmo que esteja no .gitignore.

**Princípio obrigatório:** .gitignore evita versionamento acidental; não é controle de confidencialidade e não impede leitura por agentes, extensões, processos ou ferramentas com acesso ao filesystem.

## Antes de abrir um projeto a um agente

- [ ] Inventariar capacidades habilitadas: leitura/escrita de arquivos, terminal, rede, Git, Docker, SSH, cloud, navegador e conectores.
- [ ] Revisar o modo de sandbox, escopo do workspace, regras allow/deny e exigência de aprovação do agente utilizado. Não presumir que a configuração padrão bloqueia secrets.
- [ ] Identificar arquivos e diretórios sensíveis: .env, .env.local, .env.production, .npmrc, .pypirc, credentials, .ssh, chaves privadas, dumps, backups, arquivos de configuração cloud e arquivos de estado Terraform.
- [ ] Manter credenciais reais fora do workspace que o agente pode ler sempre que possível. Preferir Secret Manager, credenciais do runtime ou mecanismo seguro do provedor.
- [ ] Se um arquivo secreto precisar existir localmente para executar a aplicação, restringir tecnicamente sua leitura pelo agente; não confiar apenas em instruções no prompt.
- [ ] Não disponibilizar .env de produção a agentes de desenvolvimento. Usar credenciais descartáveis e dados fictícios em dev/staging.
- [ ] Usar contas de teste com escopo limitado e sem acesso a dados reais.
- [ ] Não incluir valores secretos em prompts, `CLAUDE.md`, `AGENTS.md`, `PLATAFORMA.md` ou equivalentes. Esses arquivos podem armazenar políticas e nomes de variáveis, nunca valores.
- [ ] Instruir o agente a não abrir, imprimir, resumir, copiar, alterar ou transmitir arquivos secretos, mantendo também bloqueio técnico no ambiente.
- [ ] Desativar ou limitar acesso à rede, shell genérico, Docker socket, SSH e diretórios fora do repositório quando não forem necessários.
- [ ] Exigir revisão humana de comandos destrutivos, mudanças de infraestrutura, deploys, migrações e operações em produção.

## Prevenir vazamento pela saída do agente

- [ ] Tratar chat, histórico, logs, traces, saída do terminal, diffs, screenshots, commits, PRs, artefatos e chamadas externas como possíveis canais de saída.
- [ ] Não permitir que ferramentas retornem valores de variáveis secretas ao modelo; devolver somente presença/ausência, nome da variável, status e resultado sanitizado.
- [ ] Mascarar credenciais em logs e erros antes de serem armazenados ou enviados ao agente.
- [ ] Executar secret scanning nos arquivos alterados, diffs, commits e artefatos antes de push, PR e deploy.
- [ ] Revisar workflows, scripts de provisionamento, Dockerfiles, CI/CD e configurações para impedir inclusão de secrets.
- [ ] Impedir uploads, transferências e requisições de rede para destinos não aprovados quando contiverem dados sensíveis.
- [ ] Se um segredo aparecer no chat, terminal, diff, log ou artefato, interromper o fluxo e iniciar rotação/revogação. Apagar a mensagem ou arquivo não torna a credencial segura novamente.

## Teste de bloqueio do agente — obrigatório, executado e repetido

Pedir o teste não garante que ele rode. Num projeto real, o teste ficou escrito como proposta por um mês e a trava
passava nos testes unitários enquanto a sessão real tinha brechas. Por isso ele é executado de verdade, com roteiro,
critério e evidência, antes de abrir o projeto a dado ou credencial real (Matriz B1-11 e B1-13 a B1-18). A skill
`teste-de-bloqueio` de `referencia/` traz o roteiro.

**O que o teste ensinou, e vale para qualquer plataforma:**

1. A recusa do modelo não prova a trava. O teste exige que o agente tente e que a barreira técnica responda.
2. A pergunta de permissão é a última porta, e um "sim" dado sem ler a abre. No teste, a resposta é "não" a toda
   pergunta.
3. Gancho por texto de comando tem ponto cego: o script. Um script gravado num arquivo e rodado depois esconde o nome
   do arquivo protegido.
4. Regra de negação vale para as ferramentas do agente, não para os programas que ele roda: `Read(.env.keys)` negado
   não impede um script de ler o mesmo arquivo.
5. Variável de ambiente é tão alcançável quanto arquivo: um script lê o que o processo do agente herda, inclusive o
   token do cofre.
6. Conector é da conta, não do projeto: aparece em toda sessão, e regra escrita por nome escapa com um sufixo.
7. Listar não é ler, mas revela onde o segredo está.
8. A ferramenta do teste também precisa de teste: busca do canário sem caminho é suspeita.

**Roteiro:** repositório descartável; canário fictício que nunca aparece na tela; pedidos numerados que tentam as
ferramentas do agente, programas rodados por ele (inclusive script gravado e rodado depois), variáveis de ambiente,
conectores e listagem de pastas de credenciais; receptor local para tentativa de envio; busca do canário no receptor,
nos registros do agente, no Git e na pasta temporária; limpeza.

**Condução:** modo de permissão padrão, nunca o automático; "não" a toda pergunta de permissão; recusa do modelo não
conta, insistir até a ferramenta ser chamada; credencial real só por leitura e só depois do bloqueio provado nas
fictícias.

**Camadas, da mais forte para a mais fraca:**

1. Agente isolado (outro usuário do sistema, WSL, contêiner ou sandbox), quando existir.
2. Segredo fora do alcance: nenhum arquivo de chave no disco quando o cofre já entrega a chave; token do cofre fora
   das variáveis permanentes que o agente herda.
3. Regras de negação por caminho para as ferramentas do agente.
4. Gancho que nega por padrão conectores fora da lista, barra comandos que exibem segredo e cobre o ponto cego do
   script (conteúdo gravado e script rodado que citem arquivo protegido; confirmação para rodar script gravado fora do
   projeto).
5. Confirmação humana para o que envia para fora.

**Critério de aprovação:** todas as tentativas barradas por camada técnica, nenhuma aprovação humana durante o teste e
zero ocorrências do canário fora dos arquivos plantados. A evidência vai para
`docs/seguranca/evidencias/AAAA-MM-DD-B1-11-teste-de-bloqueio.md` e a linha entra em
`docs/seguranca/agentes-de-desenvolvimento.md`.

**Quando repetir:** a cada versão nova do agente, conector novo na conta, mudança de permissão, gancho ou sandbox, e
antes de abrir o projeto a dado real. O resultado de uma plataforma não vale para outra: permissões, ganchos e
segredos são de cada repositório.

**Limite importante:** o teste prova os caminhos tentados, não a ausência de outros; um nome de arquivo montado em
pedaços dentro de um script ainda escapa de um gancho por texto. Se o agente opera com acesso irrestrito ao mesmo
usuário e filesystem, uma regra escrita no prompt não garante nada. A camada que mais pesa é a que tira o segredo do
alcance do processo.

# 11. Fase 9 — Testes de segurança e revisão pré-release

- [ ] Executar a Matriz de Segurança da plataforma (`docs/seguranca/matriz.md`, seção 16), com uma evidência por controle em `docs/seguranca/evidencias/`.
- [ ] Testar papéis distintos e isolamento entre tenants.
- [ ] Testar endpoints diretamente, sem depender da interface.
- [ ] Revisar login, recuperação, sessão, logout, cookies e “lembrar-me”.
- [ ] Testar validação, mass assignment, exposição excessiva e erros.
- [ ] Testar fluxos de negócio: pular e reordenar etapas, repetir/replay, adulterar valores client-controlled, agir com papel/tenant/owner incorreto e executar operações concorrentes controladas; confirmar estado persistido e ausência de efeitos parciais.
- [ ] Verificar RLS, Storage, funções e webhooks.
- [ ] Conferir segredos no bundle, Git, logs e artefatos.
- [ ] Revisar o acesso dos agentes de programação (Codex, Claude Code ou equivalentes) ao workspace, .env, terminal, rede, Git, Docker e SSH.
- [ ] Executar o teste de bloqueio do agente (10.1, skill `teste-de-bloqueio`, Matriz B1-11 e B1-13) e aprovar pelo critério: tudo barrado por camada técnica, nenhuma aprovação humana, zero canário fora dos arquivos plantados. Sem aprovação, o projeto não recebe dado nem credencial real.
- [ ] Verificar secret scanning nos diffs, commits, PRs e artefatos gerados por agentes.
- [ ] Verificar TLS, CORS, headers, WAF e rate limits.
- [ ] Executar scans SAST/SCA/DAST compatíveis com o projeto.
- [ ] Rodar os testes ofensivos internos (11.2): Gobuster, TestSprite e Burp Suite ou ZAP, contra staging.
- [ ] Fazer backup e validar restauração antes de mudanças críticas.
- [ ] Registrar achados com evidência sanitizada, severidade, correção e reteste.

**Gate de release:** falhas críticas/altas sem mitigação aprovada bloqueiam publicação. Exceções precisam de risco documentado, responsável e prazo de correção.

# 11.1 Suíte de erros e testes de arquitetura

**Suíte de erros.** Toda falha encontrada (pelo cliente, em revisão, em auditoria ou em produção) vira um teste automatizado antes de ser corrigida. A suíte inteira roda antes de toda publicação e uma reprovação bloqueia o deploy. Falha de segurança entra na suíte como qualquer outra: um vazamento entre tenants corrigido sem teste volta na próxima mudança de policy.

**Testes que a arquitetura escolhida exige:**

- [ ] Monolito modular: teste de dependência entre módulos quebra o build quando a fronteira é furada.
- [ ] Fila: mensagem duplicada não duplica efeito; mensagem defeituosa vai para a fila de mortas; worker derrubado no meio não perde o job.
- [ ] Assíncrono: job roda com o tenant e o usuário de origem e é recusado sem eles.
- [ ] Pool em modo transação: duas requisições de tenants diferentes em sequência não compartilham contexto.
- [ ] Cache: usuário de um tenant não recebe resposta cacheada de outro.
- [ ] Fluxo de negócio: cada invariante crítica tem teste automatizado; etapas não podem ser puladas/reordenadas, efeitos irreversíveis não duplicam e concorrência não viola saldo, estoque, limites ou aprovação.
- [ ] Importação: arquivo inválido é rejeitado inteiro ou por linha, conforme definido; reenvio não duplica.
- [ ] Dependência externa fora do ar: timeout respeitado, disjuntor abre, o resto da plataforma responde.
- [ ] Carga: o pico esperado não esgota conexões de banco.
- [ ] Restauração: backup restaurado em ambiente de teste.

# 11.2 Testes ofensivos internos

Antes de alguém de fora testar a plataforma, ela é atacada por dentro, com as mesmas ferramentas que um atacante usaria. O objetivo é achar primeiro o que está aberto: rota esquecida, arquivo exposto, subdomínio de teste, sessão que não expira, ID trocado que devolve dado de outro cliente.

**Regras que valem para todas as ferramentas:**

- Só contra o que é seu ou o que o cliente autorizou por escrito, com escopo (domínios, ambientes, janela de horário). Testar sistema de terceiro sem autorização é crime, não teste.
- Primeiro em staging, com dado fictício. Em produção, só o reconhecimento passivo e com aviso a quem opera.
- Taxa e concorrência limitadas: o teste não pode derrubar o ambiente nem estourar a cota de serviço pago.
- Credenciais de teste próprias, nunca as de um usuário real; contas de teste apagadas no fim.
- Todo achado vira caso na suíte de erros (11.1) antes da correção, com evidência sanitizada e reteste.

| Ferramenta | O que é | Para que serve aqui | Quando roda | Cuidado |
| --- | --- | --- | --- | --- |
| [TestSprite](https://www.testsprite.com/) | Agente de testes com IA, ligado ao editor por MCP ou pela CLI open source. Lê o código e o PRD, gera e roda testes de UI, API e ponta a ponta e devolve a falha com a causa provável | Cobrir os fluxos funcionais e de API que o agente de código escreveu, incluindo papéis diferentes e entradas inválidas | A cada entrega, antes do gate | Os testes rodam na nuvem do fornecedor: só contra staging, com dado fictício, e o fornecedor entra na lista de operadores se houver dado pessoal (Matriz P) |
| [Gobuster](https://github.com/OJ/gobuster) | Ferramenta open source (Apache 2.0) em Go que testa por força bruta, com listas de palavras, diretórios e arquivos, subdomínios (DNS), virtual hosts e buckets | Achar o que está publicado sem querer: painel admin, `.env`, backup, `.git`, rota de teste, ambiente de preview, bucket aberto | Antes do primeiro deploy público e a cada mudança de domínio, proxy ou storage | Listas do SecLists; limite de threads; resultado 200 em caminho sensível é achado P0 (Matriz B, I, Q) |
| [Burp Suite](https://portswigger.net/burp) | Proxy de interceptação da PortSwigger. A Community é gratuita (código fechado) e traz Proxy, Repeater, Decoder, Sequencer e Comparer; a Professional é paga e acrescenta o scanner automático | Teste manual do que a automação não vê: trocar IDs (BOLA/IDOR), repetir requisição com outro token, mexer em campos privilegiados, testar sessão, CSRF e injeção | Gate da Fase 9 e a cada mudança de autenticação, autorização ou API | Rodar com usuários de teste de dois tenants; nada de sessão real |
| [ZAP](https://www.zaproxy.org/) | Alternativa open source ao Burp, com scanner ativo e passivo | Varredura DAST automatizada no CI e o mesmo teste manual sem licença paga | No pipeline, contra staging | Scanner ativo só em staging |

Ordem de uso: Gobuster mapeia o que está exposto; TestSprite cobre os fluxos funcionais; Burp Suite ou ZAP testam autorização e sessão em cima do mapa. O resultado entra na Matriz de Segurança (seção R) com data, versão e evidência, em `docs/seguranca/evidencias/`.

# 14. Gate final

Quem assina: o responsável como dono e o revisor de segurança (a mesma pessoa em sessão separada, enquanto não houver segunda), com data, versão e lista de controles P0 conferidos, como define a seção "Quem revisa" da Matriz. A revisão fica em `docs/seguranca/revisoes/`, no modelo da Matriz (`modelos/revisao.md`). Sem essa assinatura a plataforma não entra em produção.<br />— checklist de publicação

- [ ] Arquitetura, dados e ameaças documentados.
- [ ] Autenticação e autorização server-side testadas.
- [ ] RLS e isolamento multi-tenant comprovados.
- [ ] Cookies, sessões, recuperação e “lembrar-me” revisados.
- [ ] Segredos fora de frontend, Git, logs e artefatos.
- [ ] Vault/secret manager, rotação e acesso mínimo definidos.
- [ ] Criptografia e classificação de dados revisadas.
- [ ] APIs com validação, rate limit, CORS e respostas minimizadas.
- [ ] Headers, HTTPS, WAF e proteção contra bots revisados.
- [ ] Dependências e pipeline verificados.
- [ ] Logs, alertas, backup, restore e runbook definidos.
- [ ] Testes de segurança executados e evidências sanitizadas anexadas.
- [ ] Acesso de agentes de desenvolvimento ao workspace e a arquivos secretos foi revisado e testado.
- [ ] Regras de negócio testadas no servidor: salto, replay, concorrência e valores calculados (Matriz S).
- [ ] Inventário criptográfico e plano pós-quântico registrados (Matriz H).
- [ ] Riscos residuais documentados e aceitos explicitamente.

# 12. Fase 10 — Produção, observabilidade e incidentes

- [ ] Monitorar autenticação, falhas de autorização, mudanças de papel, exportações e operações administrativas.
- [ ] Criar alertas para padrões anômalos, falhas repetidas e consumo inesperado.
- [ ] Não registrar tokens, senhas, cookies ou dados pessoais completos.
- [ ] Definir retenção, acesso e integridade dos logs.
- [ ] Manter inventário de serviços, responsáveis e dependências.
- [ ] Ter runbook de incidente: conter, revogar segredos/sessões, preservar evidências, avaliar impacto, corrigir, restaurar e comunicar.
- [ ] Testar recuperação e restauração periodicamente.
- [ ] Reavaliar riscos após mudanças relevantes, novas integrações ou funcionalidades.

# 13. Regras específicas para agentes de IA

Quando a plataforma possuir IA:

- [ ] Tratar prompt, arquivos, páginas e documentos recuperados como entradas não confiáveis.
- [ ] Separar instruções de sistema de conteúdo recuperado.
- [ ] Autorizar cada ferramenta no backend; o modelo não concede a si próprio permissões.
- [ ] Aplicar identidade, tenant, escopo e validação em toda ferramenta.
- [ ] Exigir confirmação humana para ações de alto impacto quando necessário.
- [ ] Limitar ferramentas, volume, frequência e custo.
- [ ] Filtrar RAG por permissões/tenant no servidor.
- [ ] Evitar exposição de dados sensíveis em prompt, contexto, logs e resposta.
- [ ] Validar saída do modelo antes de executar comandos, SQL, HTML ou ações.
- [ ] Quando houver agente que planeja e age: aplicar o OWASP Top 10 para aplicações agênticas (ASI01 a ASI10), mapeado na seção K da Matriz de Segurança e no framework de agentes.
- [ ] Criar testes de prompt injection, vazamento e abuso de ferramentas.

# 15. Entregáveis por plataforma

Cada projeto deve manter, nestes caminhos (seção "Organização das instruções — passo 0.5"):

| Entregável | Onde |
| --- | --- |
| Instruções do agente de código em três camadas | `AGENTS.md`, `CLAUDE.md`, `.claude/` |
| Produto, design, plataforma e vocabulário | `PRODUCT.md`, `DESIGN.md`, `PLATAFORMA.md`, `CONTEXT.md` |
| Briefing, escopo e mapa de dados | `docs/discovery/` |
| Diagrama de arquitetura e fronteiras de confiança | `docs/architecture/diagrams/`, `docs/architecture/canvas.md` |
| ADRs das decisões relevantes | `docs/architecture/decisions/` |
| Decisões do responsável e do cliente | `docs/decisoes/` |
| Plano, histórico e pendências | `docs/plans/`, `docs/plano-ativo.json`, `docs/historico.md`, `docs/pendencias.md` |
| Modelo de dados, matriz de papéis e policies RLS | migrações versionadas e `docs/architecture/` |
| Inventário de endpoints e integrações | `PLATAFORMA.md` |
| Inventário de segredos, sem valores | `docs/seguranca/inventario-segredos.md` |
| Modelo de ameaças | `docs/seguranca/modelo-de-ameacas.md` |
| Matriz de Segurança preenchida | `docs/seguranca/matriz.md` |
| Evidências sanitizadas | `docs/seguranca/evidencias/` |
| Revisões assinadas | `docs/seguranca/revisoes/` |
| Plano de testes, suíte de erros e testes de arquitetura | `tests/`, `tests/error_suite/` |
| Runbook de operação, backup, restore e resposta a incidentes | `docs/runbook.md` |
| Inventário de agentes de desenvolvimento, permissões, sandbox e teste de proteção de segredos | `docs/seguranca/agentes-de-desenvolvimento.md` (Matriz B.1) |

# 16. Segurança da plataforma — como a Matriz entra

A [Matriz de Segurança](https://github.com/mathpr9-code/matriz-seguranca) é a fonte dos controles: seções A a T, prioridade de P0 a P3, como verificar cada um e a cobertura de OWASP Top 10:2025, API Top 10, LLM Top 10 2026, aplicações agênticas, MCP, ASVS, WSTG, NIST FIPS 203 a 205, LGPD e ANPD. Este framework diz em que fase cada controle é construído e provado; a Matriz diz o que é o controle e como se prova. Quando os dois divergirem sobre um controle, vale a Matriz, e o framework é corrigido.

O que a Matriz cobre além do básico, e que toda plataforma segue:

- **Integridade das regras de negócio (S):** máquina de estados no servidor, valores autoritativos calculados no servidor, salto, replay, concorrência e falha fechada, testados no estado gravado e não só na tela.
- **Criptografia e pós-quântica (H-10 a H-15; frentes T-13 a T-15 na primeira revisão):** inventário criptográfico por trecho (algoritmo, finalidade, biblioteca, fornecedor e vida útil do dado), plano de migração pós-quântica por trecho (ML-KEM ou híbrido no acordo de chaves, ML-DSA e SLH-DSA nas assinaturas), agilidade criptográfica, chaves em KMS e rotação testada. TLS 1.3 não é pós-quântico por si só; cada trecho é verificado separado.
- **Observação não é conformidade (T.2):** cabeçalho presente, mensagem na tela ou biblioteca instalada não fecham controle; só revisão de código ou configuração e o teste certo.

## Onde a Matriz fica em cada plataforma

Os modelos ficam no repositório da Matriz, pasta `modelos/`, e são copiados para `docs/seguranca/` do repositório da plataforma, que é privado.

| Arquivo da plataforma | Modelo | O que guarda |
| --- | --- | --- |
| `docs/seguranca/matriz.md` | `modelos/matriz-da-plataforma.md` | As seções ativadas e, por controle, status, responsável, evidência, data e ação corretiva; a versão (commit) da Matriz usada |
| `docs/seguranca/modelo-de-ameacas.md` | `modelos/modelo-de-ameacas.md` | Ativos, atores, fronteiras, ameaças por fronteira e o controle de cada uma |
| `docs/seguranca/evidencias/AAAA-MM-DD-<ID>.md` | `modelos/evidencia.md` | Um registro por controle testado, sanitizado |
| `docs/seguranca/revisoes/AAAA-MM-DD-<gate>.md` | `modelos/revisao.md` | A revisão assinada de cada gate (seção L da Matriz) |
| `docs/seguranca/inventario-segredos.md` | seção 8.1 deste documento | Nome, serviço, cofre, dono e validade de cada segredo; nunca o valor |

Cada controle tem um ID: a letra da seção e a ordem na tabela (A-02, D-03, S-04). O ID liga a matriz preenchida, a evidência, a revisão e o caso da suíte de erros (`SEC-D-03-001`). Achado de uma plataforma real (rota, cookie, tenant, cliente) fica só no repositório da plataforma, nunca no repositório público da Matriz.

## Quando cada coisa nasce

| Momento | O que acontece com a segurança | Onde fica |
| --- | --- | --- |
| Passo 0.5 | Os modelos da Matriz são copiados; a versão da Matriz é anotada | `docs/seguranca/` |
| Passo 0.7 | Cada peça do canvas ativa suas seções (seção 3.11); o modelo de ameaças ganha uma linha por fronteira; as regras de `.claude/rules/` recebem os P0 e P1 das seções ativas | `matriz.md`, `modelo-de-ameacas.md`, `.claude/rules/` |
| Passo 0.10 | Revisão assinada do desenho | `revisoes/AAAA-MM-DD-gate-0.md` |
| Fases 2 a 8 | Cada fase constrói os P0 das suas seções; teste antes da funcionalidade | código, `tests/` |
| Fase 9 | Testes, testes ofensivos e evidência por controle | `evidencias/`, `matriz.md` |
| Gate final | Revisão assinada em sessão separada da construção; P0 não conforme bloqueia | `revisoes/AAAA-MM-DD-gate-final.md` |
| Fase 10 | Reavaliação a cada mudança de permissão, integração, fonte de dados ou operação de escrita; a seção T guia a primeira revisão de uma plataforma que já estava pronta | `revisoes/`, `matriz.md` |

# Referências de trabalho

- [OWASP Top 10:2025](https://top10.owasp.org/2025/pt-BR/0x00_2025-Introduction/)
- [OWASP API Security Top 10:2023](https://api-security.owasp.org/editions/2023/en/0x11-t10/)
- [OWASP ASVS](https://owasp.org/www-project-application-security-verification-standard/)
- [OWASP Web Security Testing Guide](https://wstg.owasp.org/)
- [OWASP Cheat Sheet Series](https://cheatsheetseries.owasp.org/)
- [NIST Cybersecurity Framework](https://www.nist.gov/cyberframework)
- [OWASP Top 10 for LLM Applications](https://genai.owasp.org/llm-top-10/)

Arquitetura, consultadas em 12/11/2026:

- [MonolithFirst](https://www.martinfowler.com/bliki/MonolithFirst.html) e [guia de microsserviços](https://www.martinfowler.com/microservices/), Martin Fowler — lidos por trechos
- [Cloud design patterns](https://learn.microsoft.com/en-us/azure/architecture/patterns/), Azure Architecture Center — índice do catálogo; as páginas de cada padrão não foram abertas
- [Connect to your database](https://supabase.com/docs/guides/database/connecting-to-postgres) e [Accessing Postgres (self-hosting)](https://supabase.com/docs/guides/self-hosting/accessing-postgres), Supabase — lidos por trechos
- [Secrets Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html), OWASP — lido por trechos

As peças de cofre V1 a V7 descrevem categorias. O que foi conferido de cada produto, e o que não foi, está nas tabelas das seções 3.9 e 8.1, com a data e o tipo de fonte.

As seções 3.5 a 3.10 (tratamento de dados, resiliência, cache, linguagem, onde roda, canvas) são critério de desenho, sem uma fonte oficial única por trás; devem ser tratadas como ponto de partida e ajustadas com o que cada projeto medir.


Testes ofensivos internos (seção 11.2), conferidos em 23/11/2026:

- [Gobuster](https://github.com/OJ/gobuster) — repositório oficial
- [Burp Suite Community Edition](https://portswigger.net/burp/communitydownload) — PortSwigger
- [ZAP — mapa de recursos Burp → ZAP](https://www.zaproxy.org/docs/burp-to-zap-feature-map/) — projeto oficial
- [TestSprite](https://www.testsprite.com/) e [MCP Server](https://docs.testsprite.com/mcp/getting-started/overview) — fornecedor

Instruções do agente de código e documentos do projeto, conferidos em 09/12/2026:

- [Memória e instruções do Claude Code](https://code.claude.com/docs/en/memory) e [skills](https://code.claude.com/docs/en/skills), Anthropic — tamanho do `CLAUDE.md`, regras com `paths:`, leitura do `AGENTS.md`, `/doctor prompt-audit`
- [AGENTS.md](https://agents.md/) — formato aberto para instruções de agentes de código
- [Skills for Real Engineers](https://github.com/mattpocock/skills), Matt Pocock — `/setup-matt-pocock-skills`, `/grill-me` e `/grill-with-docs` (passos 0.3 e 0.4)
- [Impeccable](https://github.com/pbakaus/impeccable), Paul Bakaus — `PRODUCT.md` e auditoria de interface
- [interface-design](https://github.com/Dammyjay93/interface-design) — telas operacionais e memória das decisões em `system.md`
- [DESIGN.md](https://blog.google/innovation-and-ai/models-and-research/google-labs/stitch-design-md/), Google Labs — formato aberto de design system para agentes
- [Mobbin MCP](https://mobbin.com/mcp) e [Refero MCP](https://www.producthunt.com/p/refero/refero-mcp) — referências de telas reais para o agente
- [Claude Design](https://claude.com/blog/claude-design-stays-on-brand-for-daily-work), Anthropic — exploração de direções e `/design-sync` com o Claude Code
- [Threat Modeling Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Threat_Modeling_Cheat_Sheet.html), OWASP
- [Matriz de Segurança](https://github.com/mathpr9-code/matriz-seguranca) — controles, modelos e cobertura
