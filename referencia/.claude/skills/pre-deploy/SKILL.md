---
name: pre-deploy
description: Conferência antes de publicar uma plataforma (seção 3.9 do framework e P0 de I e J da Matriz). Só o responsável chama.
disable-model-invocation: true
---

# Antes de publicar

Confira e mostre a prova de cada item; não publique nada nesta skill.

1. A publicação sai do pipeline, a partir de um commit revisado.
2. A suíte de erros e os testes estão verdes no commit que vai publicar.
3. Os ambientes estão separados, cada um com os seus segredos; o preview não aponta para dado de produção (I-08).
4. A migração de banco é compatível com a versão anterior do código, para permitir a volta (I-07).
5. HTTPS com renovação automática; a verificação de saúde responde.
6. A volta para a versão anterior foi testada.
7. O acesso administrativo ao servidor está fechado: chave, MFA, só o proxy exposto (I-05, I-06).
8. O backup está ligado e a última restauração testada tem data (J-05).
9. Não há P0 não conforme em `docs/seguranca/matriz.md`, e a última revisão em `docs/seguranca/revisoes/` cobre
   este commit.
10. Fica registrado quem publicou, o quê e quando (`docs/historico.md`).
