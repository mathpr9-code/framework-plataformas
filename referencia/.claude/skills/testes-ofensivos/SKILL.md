---
name: testes-ofensivos
description: Roteiro dos testes ofensivos internos em staging (Gobuster, TestSprite, Burp Suite ou ZAP), seção 11.2 do framework e seção R da Matriz. Só o responsável chama, com o escopo autorizado por escrito.
disable-model-invocation: true
---

# Testes ofensivos internos

Antes de começar, mostre o escopo e espere a confirmação do responsável: domínios, ambiente (staging), janela,
contas de teste e dados fictícios (R-01, T-01). Sem escopo escrito, nada roda.

1. Gobuster: diretórios, arquivos (`.env`, `.git`, backup), subdomínios e buckets, com threads limitadas. Resultado
   200 em caminho sensível é achado P0 (R-02).
2. TestSprite: fluxos funcionais e de API, com dois papéis e entradas inválidas. Só contra staging e com dado
   fictício; o fornecedor entra na lista de operadores se houver dado pessoal (seção P).
3. Burp Suite ou ZAP: troca de ID entre dois tenants fictícios (D-03), função de outro papel (D-04), campo
   privilegiado (D-05), sessão e CSRF, e os desvios de regra de negócio da seção S: salto, replay e concorrência,
   conferidos no estado gravado.
4. Cada resultado vira evidência em `docs/seguranca/evidencias/AAAA-MM-DD-<ID>.md`, no modelo da Matriz,
   sanitizada.
5. Cada achado vira caso `SEC-<ID>-<nnn>` na suíte de erros antes da correção.

Em produção, só reconhecimento passivo e com aviso a quem opera.
