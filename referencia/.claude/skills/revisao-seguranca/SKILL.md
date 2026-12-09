---
name: revisao-seguranca
description: Roteiro da revisão de segurança assinada de um gate (Etapa 0, Fase 9 ou mudança de permissão, integração ou operação de escrita), com a Matriz de Segurança. Só o responsável chama, em sessão separada da construção.
disable-model-invocation: true
---

# Revisão de segurança assinada

Esta sessão é a do revisor. Ela não constrói nada e não corrige nada: lê, testa em staging e registra.

1. Confirme o gate e a versão: commit avaliado, versão do canvas, commit da Matriz anotado em
   `docs/seguranca/matriz.md`.
2. Confira as seções ativadas em `docs/seguranca/matriz.md` contra o canvas e o `PLATAFORMA.md` (seção 3.11 do
   framework). Seção que deveria estar ativa e não está é o primeiro achado.
3. Para cada P0 das seções ativas: há evidência em `docs/seguranca/evidencias/`, no formato do modelo da Matriz
   (`modelos/evidencia.md`)? Sem evidência, o status é Não avaliado, nunca Conforme. Observação não é conformidade
   (seção T.2 da Matriz).
4. Plataforma que já estava pronta, ou primeira revisão: siga as frentes T-01 a T-17 da Matriz, na ordem sugerida
   por ela.
5. Cada achado: ID do controle, prioridade, correção, responsável, prazo e o caso `SEC-<ID>-<nnn>` que entra na suíte
   antes da correção.
6. Escreva a revisão em `docs/seguranca/revisoes/AAAA-MM-DD-<gate>.md`, no modelo `modelos/revisao.md` da Matriz,
   e atualize o status em `docs/seguranca/matriz.md`.
7. P0 não conforme bloqueia o release. O dono do projeto não pode dispensar um P0.

Nunca registre valor de token, cookie, senha, chave ou dado pessoal real, nem no chat.
