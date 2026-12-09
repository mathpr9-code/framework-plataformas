# Plataformas em três camadas e framework como documento único

- **Data:** 09/12/2026
- **Quem decidiu:** Matheus
- **O quê:** o framework de plataformas segue o padrão do MP-AI: instruções do agente de código em três camadas
  (`AGENTS.md` importado pelo `CLAUDE.md`, `.claude/rules/` com `paths:`, registro em `docs/`), até 200 linhas no que
  carrega sempre; o framework vira o documento único `docs/FRAMEWORK.md`, com `docs/partes/` gerado por
  `scripts/dividir_framework.py`; modelo de projeto em `referencia/`. Vale para as plataformas novas e para as prontas,
  que passam pelo material de regenerar (à parte, no Notion, fora deste repositório).
- **Por quê:** plataformas prontas passam de mil linhas de `CLAUDE.md`, com framework, Matriz e documentos dentro
  dele; o pedido foi "seguir os outros padrões" e "atualizar tudo". A escolha entre documento único e os 13 arquivos
  mantidos à mão não foi respondida em palavras; foi tomada a recomendação do plano (documento único), por acabar com
  a divergência entre o Notion e o repositório.
- **O que muda:** os 13 arquivos `docs/NN-*.md` saem; entram `docs/FRAMEWORK.md`, `docs/partes/`, `AGENTS.md`,
  `.claude/rules/`, `docs/plans/`, `docs/decisoes/`, `docs/historico.md`, `docs/pendencias.md` e `referencia/`.
  Plano: `docs/plans/2026-12-09-plataformas-em-tres-camadas.md`.
