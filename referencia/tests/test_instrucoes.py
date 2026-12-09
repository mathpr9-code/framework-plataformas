"""Testes do modelo de projeto de plataforma: três camadas, docs/seguranca e travas."""
from __future__ import annotations

import re
import shutil
import subprocess
import sys
from pathlib import Path

import pytest

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "scripts"))
from conferir_instrucoes import LIMITE_LINHAS, conferir, tem_paths  # noqa: E402

FRAMEWORK = RAIZ.parent / "docs" / "FRAMEWORK.md"
ID_MATRIZ = re.compile(r"\b(?:[A-KMNOPQRS]|B1)-\d{2}\b")


@pytest.fixture()
def projeto(tmp_path: Path) -> Path:
    """Uma plataforma recém-criada a partir do modelo, com os passos 0.2 a 0.5 feitos."""
    destino = tmp_path / "plataforma"
    shutil.copytree(RAIZ, destino, ignore=shutil.ignore_patterns(".pytest_cache", "__pycache__"))
    for nome in ("PRODUCT.md", "CONTEXT.md", "docs/FRAMEWORK.md"):
        (destino / nome).write_text("# preenchido\n", encoding="utf-8")
    for nome in ("matriz.md", "modelo-de-ameacas.md"):
        (destino / "docs" / "seguranca" / nome).write_text("# copiado da Matriz\n", encoding="utf-8")
    return destino


def test_modelo_passa_na_conferencia():
    assert conferir(RAIZ, modelo=True) == []


def test_projeto_sem_modelos_da_matriz_reprova():
    problemas = conferir(RAIZ)
    assert any("docs/seguranca/matriz.md ainda é o marcador" in p for p in problemas)


def test_projeto_completo_passa(projeto: Path):
    assert conferir(projeto) == []


def test_claude_md_sem_import_reprova(projeto: Path):
    (projeto / "CLAUDE.md").write_text("Leia o AGENTS.md.\n", encoding="utf-8")
    assert any("primeira linha" in p for p in conferir(projeto))


def test_regra_sem_paths_reprova(projeto: Path):
    (projeto / ".claude" / "rules" / "solta.md").write_text("# sem paths\n", encoding="utf-8")
    assert any("sem paths:" in p for p in conferir(projeto))


def test_agents_grande_reprova(projeto: Path):
    agents = projeto / "AGENTS.md"
    agents.write_text(agents.read_text(encoding="utf-8") + "linha\n" * LIMITE_LINHAS, encoding="utf-8")
    assert any("carrega sempre soma" in p for p in conferir(projeto))


def test_sem_plataforma_md_reprova(projeto: Path):
    (projeto / "PLATAFORMA.md").unlink()
    assert "PLATAFORMA.md não existe" in conferir(projeto)


def test_toda_regra_tem_paths_e_cita_a_matriz():
    regras = sorted((RAIZ / ".claude" / "rules").glob("*.md"))
    assert {r.stem for r in regras} >= {"banco", "api", "frontend", "infra", "filas", "segredos", "ia", "testes"}
    for regra in regras:
        assert tem_paths(regra), regra.name
        texto = regra.read_text(encoding="utf-8")
        assert "Matriz" in texto, regra.name
        if regra.stem != "testes":
            assert ID_MATRIZ.search(texto), f"{regra.name} não cita nenhum ID de controle da Matriz"


def test_skills_so_o_responsavel_chama():
    for skill in sorted((RAIZ / ".claude" / "skills").glob("*/SKILL.md")):
        cabecalho = skill.read_text(encoding="utf-8").split("---")[1]
        assert "disable-model-invocation: true" in cabecalho, skill.parent.name


def _bloco(texto: str) -> list[str]:
    """Itens do bloco "Regras do framework — uma por fase" (a última ocorrência do título), com o texto."""
    titulos = list(re.finditer(r"^#+ Regras do framework — uma por fase$", texto, re.MULTILINE))
    resto = texto[titulos[-1].end():]
    fim = re.search(r"^(#|```)", resto, re.MULTILINE)
    resto = resto[: fim.start()] if fim else resto
    itens = re.split(r"^(?=\d{1,2}\. )", resto.strip(), flags=re.MULTILINE)
    return [" ".join(i.split()) for i in itens if re.match(r"\d{1,2}\. ", i)]


@pytest.mark.skipif(not FRAMEWORK.exists(), reason="fora do repositório do framework")
def test_bloco_de_regras_igual_ao_do_framework():
    modelo = _bloco((RAIZ / "AGENTS.md").read_text(encoding="utf-8"))
    framework = _bloco(FRAMEWORK.read_text(encoding="utf-8"))
    assert [i.split(".")[0] for i in modelo] == [str(n) for n in range(18)]
    assert modelo == framework


def test_prova_de_bloqueio():
    r = subprocess.run(["bash", ".claude/hooks/prova.sh"], cwd=RAIZ, capture_output=True, text=True)
    assert r.returncode == 0, r.stdout + r.stderr
