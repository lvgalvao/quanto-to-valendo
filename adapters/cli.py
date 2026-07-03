"""CLI de desenvolvimento — prova do desacoplamento e teste rápido.

Uso: uv run cli exemplos/profile_example.pdf
     uv run cli curriculo.txt
"""

import argparse
import logging
import sys
from pathlib import Path

from rich.console import Console
from rich.markdown import Markdown

from core.agente import analisar_curriculo
from core.erros import ErroDeDominio
from core.extracao import extrair_texto_de_pdf
from renderers import texto_renderer

console = Console()


def main() -> None:
    logging.basicConfig(level=logging.INFO, stream=sys.stderr)
    parser = argparse.ArgumentParser(
        prog="cli", description="Quanto tô valendo? Análise salarial via terminal."
    )
    parser.add_argument("curriculo", type=Path, help="Caminho do currículo (.pdf ou .txt)")
    argumentos = parser.parse_args()

    if not argumentos.curriculo.exists():
        console.print(f"[red]Arquivo não encontrado: {argumentos.curriculo}[/red]")
        raise SystemExit(1)

    try:
        if argumentos.curriculo.suffix.lower() == ".pdf":
            texto = extrair_texto_de_pdf(argumentos.curriculo)
        else:
            texto = argumentos.curriculo.read_text(encoding="utf-8")

        with console.status("Analisando quanto você tá valendo..."):
            analise = analisar_curriculo(texto)
    except ErroDeDominio as erro:
        console.print(f"[red]{erro}[/red]")
        raise SystemExit(1) from erro

    console.print(Markdown(texto_renderer.render(analise)))


if __name__ == "__main__":
    main()
