> Parte do [Framework de Plataformas](../../README.md). Gerada de [`docs/FRAMEWORK.md`](../FRAMEWORK.md), o documento único: edite lá, não aqui.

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
