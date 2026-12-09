> Parte do [Framework de Plataformas](../../README.md). Gerada de [`docs/FRAMEWORK.md`](../FRAMEWORK.md), o documento único: edite lá, não aqui.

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
