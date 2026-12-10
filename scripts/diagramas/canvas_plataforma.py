"""Gera o Canvas de Arquitetura de Plataforma (Etapa 0).

Saída: docs/architecture/diagrams/canvas-plataforma.excalidraw.json (fonte) e um SVG ao lado, que vira a prévia PNG:
    python scripts/diagramas/canvas_plataforma.py
    rsvg-convert -z 1.5 docs/architecture/diagrams/canvas-plataforma.svg -o docs/architecture/diagrams/canvas-plataforma.png

O SVG não é versionado. Mudança de peça, seção da Matriz ou faixa muda também o docs/FRAMEWORK.md.
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from quadro import Board, wrap  # noqa: E402

RAIZ = Path(__file__).resolve().parents[2]
DESTINO = RAIZ / "docs" / "architecture" / "diagrams"

ESCURO = "#0f172a"
TEXTO = "#334155"
CINZA = "#64748b"
VERMELHO = "#b91c1c"
VERMELHO_ESCURO = "#7f1d1d"

COLUNAS = [
    ("1 · Usuários", "#64748b", "Quem usa, com que papel e permissão, de que tenant", "Descoberta (Fase 0)",
     ["Papéis e permissões", "Tenants", "Login + MFA", "Painel admin", "Acesso de suporte", "Sessão e revogação"],
     "Seções C · D · Q", "MFA em todo perfil privilegiado; usuário removido perde o acesso"),
    ("2 · Frontend", "#2563eb", "Aplicação web e o que roda no navegador", "Tipo de interface; tempo real ou não",
     ["Aplicação web (SPA)", "Renderização no servidor", "Estático + CDN", "Tempo real", "Headers e CSP", "Uploads"],
     "Seções G · B", "Nenhuma chave privada no código que vai para o navegador"),
    ("3 · Borda", "#0891b2", "CDN, WAF, limite de taxa, TLS", "Exposição pública; perfil de tráfego",
     ["CDN", "WAF", "Limite de taxa", "Bot protection", "TLS / HSTS", "Gateway"],
     "Seções I · O", "Limite de taxa no login e na API; resposta privada nunca em cache público"),
    ("4 · Backend", "#7c3aed", "Estilo, módulos, linguagem e regras de negócio", "Complexidade da regra; time",
     ["Frontend + BaaS", "Monolito", "Monolito modular", "Microsserviços", "Funções serverless", "Webhooks"],
     "Seções C · D · F · N · S", "Autorização e transição de estado no servidor; valor calculado no servidor; erro nega"),
    ("5 · Assíncrono", "#059669", "Fila, jobs e agendador", "Operações longas, picos, integrações instáveis",
     ["Q1 Fila no Postgres", "Q2 Fila em Redis", "Q3 Broker gerenciado", "Q4 Stream de eventos", "Q5 Agendador",
      "Outbox + fila de mortas"],
     "Seções M", "A mensagem leva tenant e usuário; mensagem repetida não repete o efeito"),
    ("6 · Dados", "#d97706", "Banco, multi-tenant, pool, storage e cache", "Número de clientes; isolamento exigido",
     ["Tabelas + tenant_id + RLS", "Schema por cliente", "Banco por cliente", "Pool sessão / transação", "Cache",
      "Storage + URL assinada"],
     "Seções E · H · O · P", "RLS em toda tabela privada; inventário criptográfico e plano pós-quântico"),
    ("7 · Integrações", "#dc2626", "APIs externas, webhooks, n8n e IA", "Mapa de integrações da Fase 0",
     ["APIs externas", "Webhooks de terceiros", "n8n", "IA (quadro de agentes)", "E-mail / SMS", "Pagamentos"],
     "Seções F · B · K", "Webhook com assinatura; uma chave por serviço, com teto de gasto"),
]

FAIXAS = [
    ("Onde roda", "#065f46",
     "D1 frontend gerenciado · D2 estático + CDN · D3 VPS com containers · D4 PaaS próprio · D5 containers gerenciados · "
     "D6 serverless · D7 Kubernetes · ambientes local, dev e produção, cada um com seu .env cifrado"),
    ("Cofre", "#1e40af",
     "V1 variáveis do provedor · V2 Supabase Vault · V3 Bitwarden Secrets Manager · V4 cloud + KMS · V5 cofre próprio · "
     "V6 n8n · V7 pessoas · .env cifrado (dotenvx) · inventário em docs/seguranca, nunca o valor"),
    ("Legenda da Matriz", TEXTO,
     "A governança · B segredos · B.1 agentes de desenvolvimento · C autenticação · D autorização · E banco · F APIs · "
     "G navegador · H criptografia e pós-quântica · I infra · J operação · K IA · M filas · N serviços · O cache · "
     "P LGPD · Q admin · R testes ofensivos · S regras de negócio · T plano da revisão · L resultado"),
    ("Instruções e registro", "#4338ca",
     "AGENTS.md (regras por fase), importado pelo CLAUDE.md · .claude/rules: a Matriz por coluna, com paths: · "
     "PLATAFORMA.md resume este quadro · PRODUCT.md (Impeccable) · DESIGN.md: direção visual e referências (0.7b) · docs/seguranca: matriz, ameaças, "
     "evidências e revisões, com os modelos do repositório matriz-seguranca"),
    ("Testes ofensivos", VERMELHO_ESCURO,
     "TestSprite (funcional e API) · Gobuster (rotas, arquivos e subdomínios expostos) · Burp Suite ou ZAP (sessão, "
     "IDOR, injeção, salto e replay de regra de negócio) — só no que é seu, em staging; cada resultado vira evidência"),
    ("Gate", ESCURO,
     "P0 da Matriz conferidos com evidência · suíte de erros verde · revisão de segurança em sessão separada, assinada "
     "em docs/seguranca/revisoes/"),
]


def gerar() -> Board:
    b = Board(seed=11)
    b.text(40, 16, "Canvas de Arquitetura de Plataforma — Etapa 0", size=28, color=ESCURO, bold=True)
    b.text(40, 57, "Sete colunas fixas, uma peça por coluna, cada escolha com ADR. A arquitetura mais simples que atende "
                   "vence. O PLATAFORMA.md resume este quadro.", size=15, color="#475569")

    b.rect(40, 92, 1720, 64, stroke=ESCURO, bg="#f8fafc", sw=2)
    b.text(56, 102, "Faixa da plataforma", size=16, color=ESCURO, bold=True)
    b.text(56, 128, "Objetivo · usuários e tenants · dados e classificação · operações críticas e longas · fluxos de "
                    "negócio e invariantes · integrações · riscos · exigências do cliente → PRODUCT.md e PLATAFORMA.md",
           size=14, color=TEXTO)

    x0, larg, passo = 40, 235, 247
    for i, (titulo, cor, decide, direciona, pecas, secoes, controle) in enumerate(COLUNAS):
        x = x0 + i * passo
        b.rect(x, 180, larg, 600, stroke=cor, bg="transparent", sw=2)
        b.rect(x, 180, larg, 42, stroke=cor, bg=cor, sw=2)
        b.text(x + larg / 2, 191, titulo, size=17, color="#ffffff", align="center", bold=True)
        if i < len(COLUNAS) - 1:
            b.arrow([(x + larg + 1, 201), (x + passo - 1, 201)], color="#475569", sw=2)
        b.text(x + 12, 229, "O QUE SE DECIDE", size=11, color=CINZA, bold=True)
        h = b.text(x + 12, 246, decide, size=12, color=ESCURO, max_w=larg - 24)
        y = 246 + h + 12
        b.text(x + 12, y, "O QUE DIRECIONA", size=11, color=CINZA, bold=True)
        b.text(x + 12, y + 17, direciona, size=12, color="#475569", max_w=larg - 24)
        b.rect(x + 10, 352, larg - 20, 86, stroke=cor, bg="transparent", sw=2, dashed=True)
        b.text(x + 20, 363, "PEÇA ESCOLHIDA", size=11, color=CINZA, bold=True)
        for k, linha in enumerate(["Peça · por quê", "Hipótese · o que confirma", "Descartadas · ADR"]):
            b.text(x + 20, 383 + 16 * k, linha, size=11, color=CINZA)
        for k, peca in enumerate(pecas):
            yy = 452 + 38 * k
            b.rect(x + 10, yy, larg - 20, 32, stroke=cor, bg="#f8fafc", sw=1.2, radius=6)
            b.text(x + larg / 2, yy + 9, peca, size=12, color=ESCURO, align="center")
        b.rect(x + 10, 684, larg - 20, 100, stroke=VERMELHO, bg="#fef2f2", sw=1.2, radius=6)
        b.text(x + 20, 693, "MATRIZ DE SEGURANÇA", size=11, color=VERMELHO, bold=True)
        b.text(x + 20, 711, secoes, size=13, color=VERMELHO_ESCURO, bold=True)
        b.text(x + 20, 733, controle, size=11, color=VERMELHO_ESCURO, max_w=larg - 40)

    b.text(900, 796, "Em cada coluna, as seções da Matriz de Segurança que ela ativa e o controle que não pode faltar · "
                     "toda seta entre colunas passa por autorização", size=14, color=VERMELHO_ESCURO, align="center")

    y = 830
    for rotulo, cor, texto in FAIXAS:
        corpo = wrap(texto, 1720 - 210, 13)
        linhas = corpo.count("\n") + 1
        alt = max(46, 18 + linhas * 13 * 1.25 + 10)
        b.rect(40, y, 1720, alt, stroke=cor, bg="transparent", sw=2, radius=8)
        b.text(56, y + 14, rotulo, size=15, color=cor, bold=True)
        b.text(230, y + 16, corpo, size=13, color=TEXTO)
        y += alt + 10
    return b


def main() -> None:
    DESTINO.mkdir(parents=True, exist_ok=True)
    b = gerar()
    b.save(str(DESTINO / "canvas-plataforma.excalidraw.json"), str(DESTINO / "canvas-plataforma.svg"))
    print(f"canvas gerado: {len(b.els)} elementos")


if __name__ == "__main__":
    main()
