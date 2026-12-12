# AGENTS.md — <nome da plataforma>

Regras deste repositório para qualquer agente de código (Claude Code, Codex, Cursor e outros). Leia este arquivo
inteiro antes de qualquer passo. Ele é curto de propósito: junto com o CLAUDE.md, até 200 linhas. O detalhe fica nos
arquivos do mapa, no fim, que você abre quando o assunto aparece.

Plataforma <nome> do cliente <cliente>, feita com o Framework de Plataformas (`docs/FRAMEWORK.md`) e protegida pela
Matriz de Segurança (`docs/seguranca/`). O que ela é por dentro está no `PLATAFORMA.md`.

## Como trabalhar

- Fale sempre em português com o responsável.
- O plano em execução é `docs/plano-ativo.json`. Execute só o passo ativo, nos arquivos que ele permite. Fora disso a
  trava bloqueia: não tente contornar; explique na conversa o que precisa e por quê.
- Este arquivo, o CLAUDE.md, `.claude/`, o plano aprovado e o plano ativo só o responsável muda. Mudança de escopo,
  passo novo ou plano novo: proponha na conversa e espere a aprovação.
- Toda decisão do responsável ou do cliente é registrada em `docs/decisoes/` antes de qualquer execução que dependa
  dela; escolha de peça vira ADR em `docs/architecture/decisions/` e uma linha no `PLATAFORMA.md`. Decisão nunca
  entra aqui nem no CLAUDE.md.
- Antes de perguntar, consulte `docs/decisoes/` e o plano: o que já foi decidido não se pergunta de novo.
- Terminou o passo: mostre a evidência pedida e pare. Quem muda o estado (implementado → validado → autorizado) é o
  responsável. Testes verdes não autorizam publicar.
- Ao fim da sessão: `docs/plans/handoff.md`, `docs/historico.md` e `docs/pendencias.md` atualizados.

## Princípios da Matriz que valem sempre

Negar por padrão; regra no servidor, nunca só na tela; menor privilégio; segredo fora do código, do navegador e dos
documentos; falhar fechado; evidência antes de declarar seguro; P0 não conforme bloqueia a publicação. O status de
cada controle está em `docs/seguranca/matriz.md`; o P0 e o P1 de cada parte do código, em `.claude/rules/`.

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

## Stack e comandos

```
<instalar dependências>                            # versões fixas
<rodar os testes>                                  # precisa estar verde
python scripts/conferir_instrucoes.py              # três camadas, mapa, plano e docs/seguranca
bash .claude/hooks/prova.sh                        # prova de bloqueio das travas
cp scripts/pre-commit .git/hooks/pre-commit        # uma vez por clone: trava do commit
```

## Commits — regra obrigatória

Todo commit deste repositório sai com a identidade do responsável:
- autor e committer: <Nome do responsável> <<e-mail noreply do GitHub>>
- antes do primeiro commit da sessão, conferir com git config user.name e git config user.email;
  se estiver diferente, configurar no repositório com git config user.name e git config user.email
- co-autoria também no nome do responsável: a mensagem termina com a linha
  Co-Authored-By: <Nome do responsável> <<e-mail noreply do GitHub>>;
  nenhum outro nome, nenhuma linha de co-autoria do agente, sem link de sessão e sem
  assinatura de ferramenta, na mensagem de commit e na descrição de PR;
- mensagem de commit em português, dizendo o que mudou e por quê.

## Segredos — regra obrigatória

Este projeto usa .env cifrado com dotenvx. As chaves privadas ficam no Bitwarden Secrets Manager (projeto: <nome-do-projeto>, id: <id-do-projeto>). O id não é segredo.

O agente:
- pode ler e versionar o .env e o .env.production cifrados (valores "encrypted:");
- nunca abre, lê, imprime, copia ou resume .env.keys, nem qualquer arquivo com chave privada, token ou senha;
- nunca roda comandos que exibem segredos: dotenvx decrypt, dotenvx get, bws secret get, bws secret list, printenv, env, Get-ChildItem Env:, echo de variáveis de ambiente;
- nunca roda bws run nem npm run dev:seguro; quem roda a aplicação com segredos é o responsável, no terminal dele;
- quando precisar de uma variável secreta nova, informa o nome e pede para o responsável rodar: npx dotenvx set NOME_DA_VARIAVEL
- se encontrar um segredo em texto (código, log, documento, commit), para, avisa o responsável e não repete o valor.

## Onde está cada coisa (abra quando o assunto aparecer)

| Assunto | Arquivo |
|---|---|
| O framework inteiro | `docs/FRAMEWORK.md` |
| A plataforma por dentro: peças, onde roda, dados, fronteiras, fluxos críticos, Matriz ativada | `PLATAFORMA.md` |
| O produto (quem usa, marca, tom), da skill Impeccable | `PRODUCT.md` |
| O visual: direção, referências, tokens e o porquê (passo 0.7b) | `DESIGN.md` |
| Vocabulário do domínio | `CONTEXT.md` |
| Passo ativo, arquivos permitidos, critério, estado e plano citado | `docs/plano-ativo.json` |
| Texto inteiro de cada plano aprovado; gate e handoff | `docs/plans/` |
| Decisões do responsável e do cliente, uma por arquivo | `docs/decisoes/` |
| Passos concluídos, com data e prova | `docs/historico.md` |
| O que está em aberto, com responsável | `docs/pendencias.md` |
| Descoberta (Fase 0) e material do cliente | `docs/discovery/`, `docs/sources/` |
| Canvas, tabela do canvas e ADRs | `docs/architecture/` |
| Matriz preenchida, modelo de ameaças, evidências, revisões, inventário de segredos | `docs/seguranca/` |
| Runbook de operação e incidente | `docs/runbook.md` |
| Regras por parte do código, com os controles da Matriz | `.claude/rules/` |
| Revisão de segurança, pré-deploy, testes ofensivos | `.claude/skills/` |
| As travas e o que cada uma bloqueia | `.claude/hooks/` |
| A Matriz completa e os modelos | https://github.com/mathpr9-code/matriz-seguranca |
