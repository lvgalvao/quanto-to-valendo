"""Protocolo dos renderers: AnaliseCompleta → formato do canal."""

from typing import Any, Protocol

from core.schema import AnaliseCompleta


class Renderer(Protocol):
    def render(self, analise: AnaliseCompleta) -> Any: ...


def formatar_reais(valor: float) -> str:
    """R$ 9302.0 → 'R$ 9.302' (padrão brasileiro, sem centavos)."""
    return f"R$ {valor:,.0f}".replace(",", ".")


def formatar_dolares(valor: float) -> str:
    """120000.0 → 'US$ 120.000' (separador de milhar brasileiro, sem centavos)."""
    return f"US$ {valor:,.0f}".replace(",", ".")


def formatar_multiplo(valor_internacional: float, valor_local: float) -> str | None:
    """Razão internacional/local em texto humano: 'cerca de 3,2×'. None se não fizer sentido."""
    if valor_local <= 0:
        return None
    return f"cerca de {valor_internacional / valor_local:.1f}×".replace(".", ",")
