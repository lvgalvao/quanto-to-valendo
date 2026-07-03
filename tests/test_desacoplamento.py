"""Garante a regra de dependência do ports & adapters (PRD, seção 4).

core/       → não importa nada do projeto além de si mesmo
renderers/  → importa somente core.schema (e a base do próprio pacote)
"""

import ast
from pathlib import Path

RAIZ = Path(__file__).parent.parent


def imports_do_arquivo(caminho: Path) -> set[str]:
    arvore = ast.parse(caminho.read_text(encoding="utf-8"))
    modulos: set[str] = set()
    for no in ast.walk(arvore):
        if isinstance(no, ast.Import):
            modulos.update(alias.name for alias in no.names)
        elif isinstance(no, ast.ImportFrom) and no.module:
            modulos.add(no.module)
    return modulos


def test_core_nao_importa_adapters_nem_renderers():
    for arquivo in (RAIZ / "core").glob("*.py"):
        for modulo in imports_do_arquivo(arquivo):
            assert not modulo.startswith(("adapters", "renderers")), (
                f"{arquivo.name} importa {modulo} — core deve ser independente"
            )


def test_renderers_importam_apenas_core_schema():
    for arquivo in (RAIZ / "renderers").glob("*.py"):
        for modulo in imports_do_arquivo(arquivo):
            if modulo.startswith("core"):
                assert modulo == "core.schema", (
                    f"{arquivo.name} importa {modulo} — renderers só podem usar core.schema"
                )
            assert not modulo.startswith("adapters"), (
                f"{arquivo.name} importa {modulo} — renderers não conhecem adapters"
            )
