# Segurança da plataforma

Os controles vêm da [Matriz de Segurança](https://github.com/mathpr9-code/matriz-seguranca); esta pasta guarda o
que é desta plataforma. Seção 16 do framework (`docs/FRAMEWORK.md`).

| Arquivo | Vem de | O que guarda |
| --- | --- | --- |
| `matriz.md` | `modelos/matriz-da-plataforma.md` da Matriz | Seções ativadas; status, responsável, evidência, data e ação por controle; o commit da Matriz usado |
| `modelo-de-ameacas.md` | `modelos/modelo-de-ameacas.md` da Matriz | Ativos, atores, fronteiras e a ameaça e o controle de cada uma |
| `evidencias/AAAA-MM-DD-<ID>.md` | `modelos/evidencia.md` da Matriz | Um registro por controle testado, sanitizado |
| `revisoes/AAAA-MM-DD-<gate>.md` | `modelos/revisao.md` da Matriz | A revisão assinada de cada gate |
| `inventario-segredos.md` | seção 8.1 do framework | Nome, serviço, cofre, dono e validade de cada segredo; nunca o valor |
| `agentes-de-desenvolvimento.md` | seção 10.1 do framework, Matriz B.1 | Agentes com acesso ao repositório, permissões, sandbox e o teste de bloqueio |

Copiar os modelos (passo 0.5), fixando o commit da Matriz:

```
bash scripts/copiar_modelos_matriz.sh <commit-da-matriz>
```

O ID de cada controle (A-02, D-03, S-04) liga a matriz, a evidência, a revisão e o caso da suíte de erros
(`SEC-D-03-001`). Esta pasta fica no repositório privado da plataforma; nada daqui vai para o repositório público da
Matriz.
