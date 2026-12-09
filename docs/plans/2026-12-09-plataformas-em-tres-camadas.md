# Plano — Framework de Plataformas e Matriz de Segurança em três camadas

Data: 09/12/2026 · Estado: **aprovado em 09/12/2026**, com as respostas da seção 11.

## 1. Por quê

As plataformas prontas guardam tudo no `CLAUDE.md`: regras, plano, decisões, histórico, pendências e o
andamento da Matriz de Segurança. Há projetos com mais de 1.000 linhas. O agente de código carrega o arquivo
inteiro em toda sessão: a regra de hoje se perde no meio da de ontem e o agente sai do plano.

O próprio framework de plataformas incentiva isso. O passo 0.5 manda "gravar no `CLAUDE.md`" as regras de
segredos e commits e a seção 8.1 repete os blocos. Em nenhum lugar o framework diz onde ficam o plano, as
decisões, o histórico, a matriz preenchida, as evidências e as revisões assinadas. O MP-AI resolveu isso em
08/12 com as três camadas. Este plano leva a mesma organização para as plataformas e junta o framework com a
Matriz, que se complementam.

## 2. O que a documentação oficial diz hoje (conferido em 09/12/2026)

Claude Code, [memória e instruções](https://code.claude.com/docs/en/memory):

- **Tamanho:** cada `CLAUDE.md` deve ficar abaixo de 200 linhas. Arquivo longo consome mais contexto e o agente
  segue menos as regras. Import com `@` não reduz o custo, porque o arquivo importado carrega junto.
- **O que vai no `CLAUDE.md`:** só os fatos que valem em toda sessão. Um procedimento de vários passos, ou uma
  regra que só vale para uma parte do código, vai para uma skill ou para uma regra com `paths:`.
- **Regras com `paths:`:** carregam quando o agente lê, cria ou edita um arquivo que casa com o padrão. Sem
  `paths:`, carregam sempre.
- **`CLAUDE.md` de subpasta:** carrega só quando o agente mexe num arquivo daquela pasta.
- **Mudança desde 08/12 — o `AGENTS.md`:** o Claude Code passou a ler o `AGENTS.md` direto quando não existe
  `CLAUDE.md` (versão 2.1.277 em diante). Em algumas sessões ele não consegue ler o `AGENTS.md`. Para isso a
  documentação manda manter um `CLAUDE.md` com `@AGENTS.md`. O padrão do MP-AI (`CLAUDE.md` começando com
  `@AGENTS.md`) continua sendo o caminho que funciona em todos os casos. A frase do MP-AI "o Claude Code lê o
  `CLAUDE.md`, não o `AGENTS.md`" (`docs/FRAMEWORK.md`, linha 741) ficou imprecisa e precisa de ajuste (seção 9).
- **Auditoria:** o comando `/doctor prompt-audit` procura nos arquivos de instrução três problemas: instrução
  velha, referência a arquivo que não existe e contradição entre arquivos. Ele só relata e propõe edições; não
  muda nada sozinho. Entra na regeneração como conferência extra.

Claude Code, [skills](https://code.claude.com/docs/en/skills):

- O corpo da skill só carrega quando ela é usada. Até lá, só a descrição ocupa contexto. É o lugar de
  procedimento e de material de consulta longo.
- Recomendação de tamanho: `SKILL.md` com menos de 500 linhas; o detalhe vai em arquivos ao lado.
- `disable-model-invocation: true` impede o agente de chamar a skill sozinho. Serve para fluxos com efeito
  colateral, como publicar.

[AGENTS.md](https://agents.md/) é um formato aberto, lido por vários agentes de código. Em repositório com mais
de um pacote, vale o `AGENTS.md` mais próximo do arquivo editado.

Segurança:

- [Modelo de ameaças, OWASP](https://cheatsheetseries.owasp.org/cheatsheets/Threat_Modeling_Cheat_Sheet.html):
  é um artefato do projeto, revisado ao longo do ciclo, não uma vez só.
- [`SECURITY.md`, GitHub](https://docs.github.com/en/code-security/getting-started/adding-a-security-policy-to-your-repository):
  serve para dizer como reportar uma vulnerabilidade. Não é o lugar da matriz preenchida.

## 3. Sobre o `PLATAFORMA.md`

Nenhum agente de código lê um `PLATAFORMA.md` sozinho, então ele não resolve o tamanho das instruções. O que a
ideia pede (um arquivo que diz o que a plataforma é) já existe no framework: o `PRODUCT.md` do passo 0.2, com o
vocabulário em `CONTEXT.md` (passo 0.4). A proposta é fazer dele o documento da plataforma, citado no mapa do
`AGENTS.md`. Se você preferir o nome `PLATAFORMA.md`, troca-se o nome no framework inteiro (pergunta P3).

## 4. Diagnóstico do framework de plataformas e da Matriz

| Onde | O que está | O que muda |
| --- | --- | --- |
| `framework-plataformas/CLAUDE.md` | 20 linhas, sem `AGENTS.md` | `AGENTS.md` com as regras e o mapa; `CLAUDE.md` com `@AGENTS.md` |
| `docs/01-etapa-0.md`, passo 0.5 | "gravar no `CLAUDE.md`" as regras | Montar as três camadas, como no passo 0.5 do MP-AI |
| `docs/08-segredos-e-criptografia.md` | Blocos de segredos e de commits "no `CLAUDE.md`" | Os blocos vão para o `AGENTS.md` do modelo; o texto aponta o modelo |
| `docs/12-entregaveis.md` | Lista de entregáveis sem caminho | Cada entregável ganha o caminho na árvore-alvo (seção 5) |
| Matriz por plataforma | Não diz onde fica a matriz preenchida, a evidência e a revisão assinada | `docs/seguranca/` com matriz, modelo de ameaças, evidências e revisões |
| Notion × repositório | O Notion tem seções que o repositório não tem: "Fluxos de negócio como fronteira de segurança", "Ambientes: local, dev e produção" e "Autoria dos commits" | Resolver antes de tudo (pergunta P1) |
| Formato do repositório | 13 arquivos `docs/NN-*.md` mantidos à mão; o MP-AI usa `docs/FRAMEWORK.md` exportado do Notion mais `docs/partes/` gerado por script | Pergunta P1 |
| Modelos para copiar | Não existem; o MP-AI tem `referencia/` | `referencia/` com o modelo de projeto de plataforma |
| `matriz-seguranca/CLAUDE.md` | Regra de commits antiga ("sem co-autoria") | Regra de 09/12 (autor e co-autor Matheus) e `AGENTS.md` |
| Matriz | Não tem modelo de "matriz preenchida" para copiar | `modelos/matriz-da-plataforma.md` no repositório da matriz (pergunta P2) |

## 5. Estrutura-alvo de uma plataforma

```txt
plataforma/
├── AGENTS.md                 # regras de toda sessão e o mapa "Onde está cada coisa"
├── CLAUDE.md                 # @AGENTS.md e só o que é do Claude Code
├── PRODUCT.md                # o que a plataforma é, para quem, escopo (passo 0.2)
├── CONTEXT.md                # vocabulário do domínio (passo 0.4)
├── .claude/
│   ├── settings.json         # permissions.deny do .env.keys; hooks
│   ├── hooks/                # início de sessão, arquivos protegidos, plano ativo, prova
│   ├── rules/                # cada uma com paths: — a Matriz por parte do código
│   └── skills/               # procedimentos: revisão de segurança, pré-deploy, testes ofensivos
└── docs/
    ├── FRAMEWORK.md          # o framework exportado (ou as partes)
    ├── plano-ativo.json      # passo ativo, arquivos permitidos, critério, plano citado
    ├── plans/                # planos aprovados; gate-0.md; handoff.md
    ├── decisoes/             # uma decisão sua ou do cliente por arquivo
    ├── historico.md          # passos concluídos, com prova
    ├── pendencias.md         # o que está em aberto, com responsável
    ├── discovery/            # Fase 0: escopo, mapa de dados, papéis, operações críticas
    ├── sources/              # material do cliente
    ├── architecture/
    │   ├── canvas.md
    │   ├── diagrams/         # canvas-plataforma.excalidraw.json (e o do agente, se houver IA)
    │   └── decisions/        # ADR, um por escolha material
    └── seguranca/
        ├── matriz.md         # só as seções ativadas: status, responsável, evidência, data
        ├── modelo-de-ameacas.md
        ├── inventario-segredos.md   # nomes e onde ficam, nunca valores
        ├── evidencias/       # um registro por controle, no formato da seção 7 da Matriz, sanitizado
        └── revisoes/         # AAAA-MM-DD-gate-N.md, a revisão assinada (seção L)
```

### Como o framework e a Matriz se juntam

| Camada | Arquivo | Carrega | Do framework | Da Matriz |
| --- | --- | --- | --- | --- |
| 1. Toda sessão | `AGENTS.md` | Sempre (importado pelo `CLAUDE.md`) | Uma regra por fase, com o arquivo que a prova | Os princípios que valem sempre: negar por padrão, regra no servidor, segredo fora do código, P0 bloqueia publicação |
| 2. Parte do código | `.claude/rules/banco.md` | Migrações, SQL, policies | Fases 3 e 4 | E, D (RLS, isolamento entre tenants) |
|  | `.claude/rules/api.md` | Rotas, Server Actions, handlers | Fase 5 | F, D, S (validação, BOLA, regra de negócio no servidor) |
|  | `.claude/rules/frontend.md` | Componentes, páginas | Fase 7 | G (headers, cookies, XSS) |
|  | `.claude/rules/infra.md` | Dockerfile, pipeline, deploy | Fase 8 | I, B.1 (cadeia de suprimentos, agentes) |
|  | `.claude/rules/filas.md` | Workers, jobs | Seção 3.3 | M |
|  | `.claude/rules/ia.md` (se houver IA) | Prompts, chamadas de modelo | MP-AI | K |
|  | `.claude/rules/testes.md` | `tests/**` | 11.1 | R, suíte de erros |
| 2. Procedimento | `.claude/skills/revisao-seguranca/` | Quando chamada; com `disable-model-invocation: true` | Gate (seção 14) | L, T e o registro de evidência |
|  | `.claude/skills/pre-deploy/` | Quando chamada | "O que todo deploy precisa ter" | P0 de I e J |
| 3. Registro | `docs/seguranca/`, `docs/plans/`, `docs/decisoes/`... | Quando o agente abre | Plano, decisões, histórico | Matriz preenchida, evidências, revisões |

Cada regra de `.claude/rules/` é curta: os controles P0 e P1 daquela parte do código, cada um com a letra da
seção, e o link para a Matriz. O texto completo da Matriz não é copiado para a regra.

A revisão de segurança continua em sessão separada da construção, como manda a Matriz ("Quem revisa"). A skill
só organiza o roteiro dessa sessão; não é o agente que construiu se revisando.

Limite: até 200 linhas somando `CLAUDE.md`, `AGENTS.md` e as regras sem `paths:`. A conferência é
`scripts/conferir_instrucoes.py`, copiado do MP-AI com o mapa de plataforma.

## 6. Regras do framework de plataformas — rascunho, uma por fase

Cada regra fica curta no `AGENTS.md`. Esta lista é rascunho para a sua conferência.

0. Etapa 0 antes de código: nada de tabela, tela ou rota antes do gate (`docs/plans/gate-0.md` assinado).
   Toda mudança termina com a releitura de `docs/FRAMEWORK.md`.
1. Descoberta antes de construir: escopo, papéis, mapa de dados, operações críticas e modelo de ameaças
   (`docs/discovery/`, `docs/seguranca/modelo-de-ameacas.md`).
2. A arquitetura mais simples que atende: cada peça do catálogo com por quê e ADR; o canvas é a fonte
   (`docs/architecture/`).
3. Cada peça ativa seções da Matriz; as seções ativas e o status de cada controle ficam em
   `docs/seguranca/matriz.md`.
4. Dados: classificar e minimizar; dado pessoal ativa P; desenvolvimento e testes só com dado fictício.
5. Banco: RLS em toda tabela exposta e negar por padrão; o teste de isolamento entre tenants existe antes da
   funcionalidade.
6. Autenticação e autorização no servidor; o frontend não é barreira.
7. API: validar por schema, devolver o mínimo; Server Action é endpoint público; transição de estado e valor
   calculados no servidor (S).
8. Segredos: dotenvx com chaves no cofre; nunca ler `.env.keys` nem imprimir segredo; nenhum valor em
   documento ou commit.
9. Frontend e infraestrutura: headers, dependências fixas, secret scanning no pipeline.
10. Todo erro vira teste na suíte antes da correção; suíte vermelha não publica.
11. Testes ofensivos só no que é seu ou autorizado, em staging, com dado fictício.
12. Gate: revisão de segurança assinada em sessão separada da construção; todo P0 com evidência
    (`docs/seguranca/revisoes/`).
13. Produção: logs sem segredo, runbook de incidente, restauração testada.
14. Com IA: o desenho do agente segue o MP-AI; a seção K da Matriz é obrigatória.
15. Commits: autor e co-autor (Co-Authored-By) Matheus Pereira Ribeiro; nenhum outro nome.
16. Instruções em três camadas desde o primeiro arquivo, até 200 linhas no que carrega sempre.

## 7. O que muda em cada repositório

**framework-plataformas**

1. `AGENTS.md` (regras de como editar o framework, commits, segredos e o mapa) e `CLAUDE.md` com `@AGENTS.md`.
2. `.claude/rules/` próprias do repositório: edição do framework e diagramas.
3. `docs/plans/`, `docs/decisoes/`, `docs/historico.md`, `docs/pendencias.md`.
4. Etapa 0: o passo 0.5 passa a montar as três camadas, as pastas `docs/seguranca/` e o modelo de ameaças.
   O gate confere tudo isso.
5. Seção 8.1: os blocos de segredos e commits passam a apontar o `AGENTS.md` do modelo.
6. Entregáveis (seção 15): cada um ganha o caminho da árvore-alvo.
7. Nova seção "Organização das instruções — passo 0.5" e o bloco "Regras do framework — uma por fase".
8. `referencia/` com o modelo de projeto, para copiar:
   - `AGENTS.md`, `CLAUDE.md` e `.claude/` (rules, skills, settings, hooks);
   - o esqueleto de `docs/`;
   - `scripts/conferir_instrucoes.py`;
   - `tests/test_instrucoes.py`.
9. README: seções 3, 9 e 11 atualizadas.
10. Notion, no mesmo dia.

**matriz-seguranca**

1. `AGENTS.md` e `CLAUDE.md` com `@AGENTS.md`; regra de commits de 09/12.
2. `modelos/matriz-da-plataforma.md`: a tabela para preencher (seção, controle, prioridade, status,
   responsável, evidência, data), copiada para `docs/seguranca/matriz.md` de cada plataforma.
3. `modelos/revisao.md`: a revisão assinada (seção L) e o registro de evidência (seção 7 do README).
4. README seção 9 e Notion, no mesmo dia.

**Material de regenerar plataformas — à parte**

Página própria no Notion, dentro de Mesa, como a do regenerar IA, e fora do GitHub. Leva:

- a Etapa 0 (diagnóstico), os passos R1 a R8, "para onde vai cada trecho", "pronto quando" e o prompt de
  copiar e colar;
- **segredo no `CLAUDE.md`:** se o diagnóstico achar valor de segredo no `CLAUDE.md` ou no histórico do Git, a
  regeneração para. O segredo é tratado como incidente: rotacionar e revogar antes de mover qualquer texto.
  Apagar a linha não torna a chave segura de novo (seção 10.1 do framework);
- **andamento da Matriz no `CLAUDE.md`:** vai para `docs/seguranca/matriz.md`. Evidência vai para
  `docs/seguranca/evidencias/`; revisão assinada vai para `docs/seguranca/revisoes/`;
- **achado de segurança:** o local exato do achado (rota, cookie, tenant) nunca vai para o repositório público
  da Matriz. Só vai para o repositório da plataforma, que é privado;
- **conflitos com o framework:** viram pendência e não são corrigidos na regeneração. Exemplos: tabela sem
  RLS, segredo no frontend, regra de autorização só na tela;
- **conferências finais:** a conferência das 200 linhas, a prova das travas e o `/doctor prompt-audit`.

## 8. Ordem de execução

| Passo | O quê | Prova |
| --- | --- | --- |
| 1 | Resolver Notion × repositório (P1) | Diferenças listadas e resolvidas; o Notion e o repositório dizem o mesmo |
| 2 | Matriz: `AGENTS.md`, commits, modelos (P2) | Conferência de instruções verde; Notion igual |
| 3 | Framework: `AGENTS.md` do repositório, decisões, plano, histórico | Conferência verde |
| 4 | Framework: Etapa 0, 8.1, entregáveis, seção nova, bloco de regras | Releitura do framework inteiro |
| 5 | `referencia/` com o modelo de projeto e os testes | `pytest` verde; prova de bloqueio dos hooks |
| 6 | README e Notion | Notion e repositório iguais |
| 7 | Página do regenerar plataformas no Notion | Revisão sua |
| 8 | Piloto: regenerar uma plataforma real (você escolhe qual) | Diagnóstico, R1 a R8 e sessão de prova com `/context` |

Um commit por passo, com autor e co-autor Matheus.

## 9. Fora deste plano, mas encontrado

- MP-AI `docs/FRAMEWORK.md`, linha 741, e a página do regenerar IA: a frase "o Claude Code lê o `CLAUDE.md`, não
  o `AGENTS.md`" ficou imprecisa desde a mudança da documentação. A regra continua a mesma (`CLAUDE.md` com
  `@AGENTS.md`); o que muda é o motivo. Ajuste pontual, com o seu ok.
- O `/doctor prompt-audit` pode entrar também na T4 do MP-AI e no regenerar IA.

## 10. Perguntas para você

- **P1.** Formato do repositório de plataformas: (a) igual ao MP-AI, com o Notion exportado em
  `docs/FRAMEWORK.md` e `docs/partes/` gerado por script, ou (b) manter os 13 arquivos `docs/NN-*.md` mantidos
  à mão. Recomendo (a): uma fonte só, a mesma rotina dos dois frameworks e o fim da divergência com o Notion.
- **P2.** O modelo da matriz preenchida fica no repositório da Matriz (recomendado: é a fonte dos controles) ou
  no `referencia/` do framework?
- **P3.** O documento da plataforma continua como `PRODUCT.md` (recomendado: o passo 0.2 do framework já usa esse
  nome) ou passa a se chamar `PLATAFORMA.md`?
- **P4.** Qual plataforma pronta serve de piloto da regeneração?

## 11. Respostas do Matheus (09/12/2026)

- **P1:** "seguir os outros padrões" e "atualizar tudo": documento único `docs/FRAMEWORK.md` com `docs/partes/`
  gerado (recomendação do plano; ver `docs/decisoes/2026-12-09-tres-camadas-e-documento-unico.md`).
- **P2:** o modelo da matriz fica no repositório da Matriz; o framework tem uma parte de segurança apontando para
  lá (seção 16).
- **P3:** `PRODUCT.md` vem da skill Impeccable e continua; o `PLATAFORMA.md` existe também, como outro documento.
- **P4:** a primeira plataforma pronta a regenerar é a de um cliente de distribuição; o prompt dela fica numa
  página própria no Notion.
- Pedido junto: atualizar o canvas e a imagem do GitHub, o README e o Notion, e criar na Mesa do Notion a página do
  regenerar plataformas e outra, separada, com o prompt da plataforma piloto.
