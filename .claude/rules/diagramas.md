---
paths:
  - "scripts/diagramas/**"
  - "docs/architecture/diagrams/**"
---

# Canvas

- O canvas sai de `scripts/diagramas/canvas_plataforma.py` (com `quadro.py`); não editar o `.excalidraw.json` à mão
  sem levar a mudança para o gerador.
- Prévia PNG: `rsvg-convert -z 1.5` sobre o SVG que o gerador escreve; o SVG não é versionado.
- Mudança no canvas que muda uma peça, uma seção da Matriz ou uma faixa muda também o `docs/FRAMEWORK.md` e o anexo
  da página do Notion.
