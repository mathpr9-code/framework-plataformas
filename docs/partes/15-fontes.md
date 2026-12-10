> Parte do [Framework de Plataformas](../../README.md). Gerada de [`docs/FRAMEWORK.md`](../FRAMEWORK.md), o documento único: edite lá, não aqui.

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
