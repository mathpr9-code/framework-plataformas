# Modelo de projeto de plataforma

O que toda plataforma copia no passo 0.5 do [Framework de Plataformas](../docs/FRAMEWORK.md): as instruções do
agente de código em três camadas, o `PLATAFORMA.md`, as regras por parte do código com os controles da
[Matriz de Segurança](https://github.com/mathpr9-code/matriz-seguranca), as skills, as travas e o registro.

```txt
AGENTS.md                      regras de toda sessão (0 a 17) e o mapa; o CLAUDE.md importa
CLAUDE.md                      @AGENTS.md e só o que é do Claude Code
PLATAFORMA.md                  a plataforma por dentro: peças, onde roda, fronteiras, fluxos críticos, Matriz ativada
.claude/settings.json          permissions.deny do .env.keys e os hooks
.claude/hooks/                 início de sessão, arquivos protegidos, plano ativo e a prova de bloqueio
.claude/rules/                 banco, api, frontend, infra, filas, segredos, ia, testes — cada uma com paths: e IDs da Matriz
.claude/skills/                revisao-seguranca, pre-deploy, testes-ofensivos, teste-de-bloqueio — só o responsável chama
docs/plano-ativo.json          passo ativo, arquivos permitidos, critério, plano citado
docs/plans/ decisoes/          planos aprovados, handoff e decisões
docs/historico.md pendencias.md
docs/architecture/             canvas, tabela do canvas e ADRs
docs/seguranca/                matriz, modelo de ameaças, evidências, revisões, inventário de segredos, agentes
docs/runbook.md                operação e incidente
scripts/conferir_instrucoes.py três camadas, mapa, plano e docs/seguranca
scripts/copiar_modelos_matriz.sh  copia os modelos da Matriz num commit fixo
scripts/pre-commit             trava do commit
tests/test_instrucoes.py       testes do modelo
```

Como usar numa plataforma nova:

1. Copie esta pasta para a raiz do repositório da plataforma e troque os campos entre `< >`.
2. Exporte o framework para `docs/FRAMEWORK.md` e o canvas para `docs/architecture/diagrams/`.
3. Rode `bash scripts/copiar_modelos_matriz.sh <commit-da-matriz>`.
4. Ajuste os `paths:` das regras de `.claude/rules/` à estrutura do projeto e apague a de `ia.md` se não houver IA, ou a de
   `filas.md` se não houver fila.
5. Rode `python scripts/conferir_instrucoes.py` e `bash .claude/hooks/prova.sh`; instale o `scripts/pre-commit`.

Plataforma que já estava pronta, com o `CLAUDE.md` grande, não começa por aqui: passa pelo material de regenerar,
que fica à parte, no Notion.

Verificação deste modelo, dentro de `referencia/`:

```
python -m pytest -q
python scripts/conferir_instrucoes.py --modelo
bash .claude/hooks/prova.sh
```
