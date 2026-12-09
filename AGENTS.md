# AGENTS.md — Framework de Plataformas

Regras deste repositório para qualquer agente de código (Claude Code, Codex, Cursor e outros). Leia este arquivo
inteiro antes de qualquer passo. Ele é curto de propósito: junto com o CLAUDE.md, até 200 linhas. O detalhe fica nos
arquivos do mapa, no fim, que você abre quando o assunto aparece.

Este repositório é o framework, não uma plataforma. O que toda plataforma copia (AGENTS.md, CLAUDE.md,
PLATAFORMA.md, `.claude/`, plano ativo, planos, decisões, histórico, pendências, `docs/seguranca/` e a conferência
das instruções) está como modelo em `referencia/`. Os controles de segurança e os modelos da matriz preenchida estão
no repositório [matriz-seguranca](https://github.com/mathpr9-code/matriz-seguranca).

## Como o framework é construído

- A fonte de verdade é a página do Notion "Framework Universal de Construção de Plataformas". O texto no repositório
  é o `docs/FRAMEWORK.md`. Mudança feita aqui é feita também no Notion, no mesmo dia, e vice-versa.
- O repositório é público: o texto fala de "responsável", não de cliente; nada que identifique plataforma real,
  cliente, rota, cookie ou achado de revisão entra aqui.
- Depois de mudar o `docs/FRAMEWORK.md`, rodar `python scripts/dividir_framework.py`; não editar `docs/partes/` à mão.
- O canvas é gerado por `scripts/diagramas/canvas_plataforma.py`; diagrama é sempre `.excalidraw.json`, PNG só como
  prévia.
- Antes de publicar mudança em `referencia/`, rodar `python -m pytest -q` dentro de `referencia/`.

## Como trabalhar

- Fale sempre em português com o Matheus.
- Toda mudança termina com a releitura do `docs/FRAMEWORK.md` inteiro (regra 5 de "Como usar este documento"):
  passos da Etapa 0, regras por fase (0 a 17), seções da Matriz citadas (A a T), canvas, entregáveis, README e o
  modelo em `referencia/`. O que ficou incoerente é corrigido no mesmo commit.
- Regra do framework nova ou mudada entra, no mesmo commit, no bloco "Regras do framework — uma por fase" do
  `docs/FRAMEWORK.md` e no modelo `referencia/AGENTS.md`.
- Controle de segurança muda na Matriz, não aqui: o framework diz em que fase o controle é construído e provado.
- Toda decisão do Matheus é registrada em `docs/decisoes/` antes de qualquer execução que dependa dela; nunca neste
  arquivo nem no CLAUDE.md, que só mudam quando uma regra muda. Antes de perguntar, consulte `docs/decisoes/`.
- Plano de mudança grande: texto inteiro em `docs/plans/`, aprovado antes de executar. Feito, com prova, em
  `docs/historico.md`; em aberto, em `docs/pendencias.md`.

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

## Segredos

- Nunca ler `.env.keys` nem imprimir segredo; nenhum token ou chave entra em documento, exemplo ou commit.

## Onde está cada coisa (abra quando o assunto aparecer)

| Assunto | Arquivo |
|---|---|
| O framework inteiro (fonte no repositório) | `docs/FRAMEWORK.md` |
| O framework em partes, gerado | `docs/partes/` |
| Divisão do framework em partes | `scripts/dividir_framework.py` |
| Canvas da plataforma e prévia | `docs/architecture/diagrams/` |
| Gerador do canvas | `scripts/diagramas/` |
| Modelo de projeto de plataforma, para copiar | `referencia/` |
| Modelo das instruções que toda plataforma copia | `referencia/AGENTS.md` |
| Planos de mudança do framework | `docs/plans/` |
| Decisões do Matheus, uma por arquivo, com data e motivo | `docs/decisoes/` |
| Mudanças concluídas, com data e commit | `docs/historico.md` |
| O que está em aberto | `docs/pendencias.md` |
| Regras que valem só para uma parte do repositório | `.claude/rules/` |
