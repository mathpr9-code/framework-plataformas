"""Gera docs/partes/ a partir de docs/FRAMEWORK.md.

FRAMEWORK.md é o documento único e a fonte de verdade no repositório (é ele que o agente
de código lê inteiro). As partes existem só para leitura no GitHub. Não edite as partes:
edite o FRAMEWORK.md e rode

    python scripts/dividir_framework.py
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SRC = ROOT / "docs" / "FRAMEWORK.md"
OUT = ROOT / "docs" / "partes"

# (arquivo, títulos de nível 1 que entram nele, pelo começo do título)
PARTES = [
    ("00-como-usar-e-como-funciona.md", ["Framework de Plataformas", "Como funciona", "1. Princípios"]),
    ("01-etapa-0.md", ["Etapa 0"]),
    ("02-organizacao-das-instrucoes.md", ["Organização das instruções", "Regras do framework"]),
    ("03-descoberta.md", ["2. Fase 0"]),
    ("04-arquitetura.md", ["3. Fase 1", "3.1 ", "3.2 ", "3.3 ", "3.4 ", "3.5 ", "3.6 ", "3.7 "]),
    ("05-stack-e-onde-roda.md", ["3.8 ", "3.9 "]),
    ("06-canvas-e-seguranca-por-decisao.md", ["3.10 ", "3.11 "]),
    ("07-dados-banco-e-rls.md", ["4. Fase 2", "5. Fase 3"]),
    ("08-autenticacao-e-apis.md", ["6. Fase 4", "7. Fase 5"]),
    ("09-segredos-e-criptografia.md", ["8. Fase 6", "8.1 "]),
    ("10-frontend-e-infraestrutura.md", ["9. Fase 7", "10. Fase 8", "10.1 "]),
    ("11-testes-e-gate.md", ["11. Fase 9", "11.1 ", "11.2 ", "14. Gate"]),
    ("12-producao-e-ia.md", ["12. Fase 10", "13. Regras"]),
    ("13-entregaveis.md", ["15. Entregáveis"]),
    ("14-seguranca.md", ["16. Segurança"]),
    ("15-fontes.md", ["Referências"]),
]

CABECALHO = (
    "> Parte do [Framework de Plataformas](../../README.md). Gerada de "
    "[`docs/FRAMEWORK.md`](../FRAMEWORK.md), o documento único: edite lá, não aqui.\n\n"
)


def secoes(texto: str) -> list[tuple[str, str]]:
    """Separa o texto em [(título, bloco)] pelos títulos # fora de bloco de código."""
    blocos: list[tuple[str, list[str]]] = []
    dentro_de_codigo = False
    for linha in texto.split("\n"):
        if linha.lstrip().startswith("```"):
            dentro_de_codigo = not dentro_de_codigo
        if not dentro_de_codigo and re.match(r"^# \S", linha):
            blocos.append((linha[2:].strip(), [linha]))
        elif blocos:
            blocos[-1][1].append(linha)
    return [(t, "\n".join(b)) for t, b in blocos]


def gerar() -> dict[str, str]:
    blocos = secoes(SRC.read_text(encoding="utf-8"))
    saida: dict[str, str] = {}
    usados: set[str] = set()
    for arquivo, prefixos in PARTES:
        escolhidos = [(t, b) for t, b in blocos if any(t.startswith(p) for p in prefixos)]
        usados.update(t for t, _ in escolhidos)
        corpo = "\n\n".join(b.strip() for _, b in escolhidos)
        corpo = corpo.replace("](architecture/", "](../architecture/")
        saida[arquivo] = CABECALHO + corpo.strip() + "\n"
    faltando = [t for t, _ in blocos if t not in usados]
    if faltando:
        raise SystemExit(f"Títulos sem parte definida em PARTES: {faltando}")
    return saida


def main() -> int:
    partes = gerar()
    if "--conferir" in sys.argv:
        diferentes = [a for a, c in partes.items() if not (OUT / a).exists() or (OUT / a).read_text(encoding="utf-8") != c]
        extras = [p.name for p in OUT.glob("*.md") if p.name not in partes]
        if diferentes or extras:
            print(f"docs/partes desatualizado: {diferentes + extras}. Rode python scripts/dividir_framework.py")
            return 1
        print("partes em dia")
        return 0
    OUT.mkdir(parents=True, exist_ok=True)
    for antigo in OUT.glob("*.md"):
        antigo.unlink()
    for arquivo, conteudo in partes.items():
        (OUT / arquivo).write_text(conteudo, encoding="utf-8")
    print(f"{len(partes)} partes geradas em {OUT.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
