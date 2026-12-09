> Parte do [Framework de Plataformas](../../README.md). Gerada de [`docs/FRAMEWORK.md`](../FRAMEWORK.md), o documento único: edite lá, não aqui.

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
