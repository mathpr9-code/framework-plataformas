# Teste de bloqueio do agente obrigatório em todas as plataformas

- **Data:** 12/12/2026
- **Quem decidiu:** Matheus
- **O quê:** o teste de bloqueio do agente de código deixa de ser só um item de checklist: é executado de verdade,
  com roteiro (skill `teste-de-bloqueio`), regras de condução, camadas mínimas e critério de aprovação, antes de
  abrir qualquer plataforma a dado ou credencial real, e é refeito a cada versão do agente, conector novo, mudança de
  permissão, gancho ou sandbox. Na Matriz, B1-11 fica obrigatório antes de dado real e entram B1-13 a B1-18.
- **Por quê:** num projeto real, o teste ficou escrito como proposta por um mês sem rodar, e a trava passava nos
  testes unitários enquanto a sessão real tinha brechas (script gravado e rodado depois, regra de negação que não vale
  para programas, conector da conta, uma aprovação de permissão que abriu a porta). "Isso é obrigatório."
- **O que muda:** seção 10.1 (o teste reescrito), Fase 9, regra 8 do bloco, skill nova em `referencia/`, regra de
  infra e o registro de agentes em `docs/seguranca/`.
