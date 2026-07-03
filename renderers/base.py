"""Protocolo dos renderers: AnaliseCompleta → formato do canal."""

from typing import Any, Protocol

from core.schema import AnaliseCompleta


class Renderer(Protocol):
    def render(self, analise: AnaliseCompleta) -> Any: ...


def formatar_reais(valor: float) -> str:
    """R$ 9302.0 → 'R$ 9.302' (padrão brasileiro, sem centavos)."""
    return f"R$ {valor:,.0f}".replace(",", ".")
