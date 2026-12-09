---
paths:
  - "prompts/**"
  - "src/ai/**"
  - "src/llm/**"
  - "agent/**"
---

# IA na plataforma — seção 13 · Matriz K

Só vale se a plataforma tem IA (seção K ativada). O desenho do agente segue o MP-AI
(https://github.com/mathpr9-code/MP-AI) e o quadro de agentes em `docs/architecture/diagrams/`.

- Prompt, arquivo, página e documento recuperado são entrada não confiável; instrução de sistema separada do
  conteúdo recuperado.
- Cada ferramenta é autorizada no backend, com identidade e tenant (K-03); o modelo não concede permissão a si
  mesmo. Agente com ação: confirmação humana no que é de alto impacto (K-18).
- RAG filtrado por permissão e tenant no servidor (K-06, K-14); nada de dado sensível em prompt, log ou resposta (K-02).
- Saída do modelo validada antes de virar comando, SQL, HTML ou ação; código gerado não roda sem sandbox (K-21).
- Identidade de IA na primeira mensagem e acesso a humano em canal conversacional (K-10).
