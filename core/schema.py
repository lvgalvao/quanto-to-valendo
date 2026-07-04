"""Contratos de dados do agente — a AnaliseCompleta é o output estruturado."""

from enum import StrEnum

from pydantic import BaseModel, Field


class Senioridade(StrEnum):
    JUNIOR = "junior"
    PLENO = "pleno"
    SENIOR = "senior"
    STAFF = "staff"


class Confianca(StrEnum):
    ALTA = "alta"
    MEDIA = "media"
    BAIXA = "baixa"


PROXIMO_NIVEL: dict[Senioridade, Senioridade | None] = {
    Senioridade.JUNIOR: Senioridade.PLENO,
    Senioridade.PLENO: Senioridade.SENIOR,
    Senioridade.SENIOR: Senioridade.STAFF,
    Senioridade.STAFF: None,
}


class FaixaSalarial(BaseModel):
    """Faixa salarial de um recorte cargo × senioridade, em R$/mês."""

    cargo: str
    senioridade: Senioridade
    p25: float
    mediana: float
    p75: float
    n_respondentes: int
    fonte: str = Field(description='Ex.: "State of Data Brazil 2025-2026"')
    confianca: Confianca = Field(description="Derivada de n_respondentes")


class FaixaInternacional(BaseModel):
    """Faixa salarial internacional de um recorte cargo × senioridade, em US$/ano.

    A mediana convertida para R$/mês vem calculada pela tool (cotação congelada
    na build do dataset) — nunca pelo modelo.
    """

    cargo: str
    senioridade: Senioridade
    regiao: str = Field(description='Ex.: "vagas globais em USD"')
    p25_anual_usd: float
    mediana_anual_usd: float
    p75_anual_usd: float
    mediana_mensal_brl: float = Field(
        description="Equivalente da mediana em R$/mês, convertido pela tool"
    )
    n_respondentes: int
    fonte: str
    confianca: Confianca = Field(description="Derivada de n_respondentes")


class AnaliseCompleta(BaseModel):
    """Resultado da análise em três atos + bônus internacional + one more thing."""

    # Ato 1 — O Veredito
    faixa_salarial: FaixaSalarial
    recorte_utilizado: str = Field(description='Ex.: "Engenheiro de Dados / Pleno"')
    match_exato: bool = Field(description="False → recorte aproximado, sinalizar no render")
    senioridade_estimada: Senioridade
    justificativa_senioridade: str = Field(description="Cita evidências do currículo")

    # Ato 2 — O Delta (clímax do produto)
    faixa_proximo_nivel: FaixaSalarial | None = Field(
        description="None se o perfil já está no topo (staff)"
    )
    delta_mensal: float | None = Field(
        description="mediana(próximo nível) - mediana(atual), em R$/mês; None se staff"
    )

    # Ato 3 — O Caminho
    gap_para_proximo_nivel: list[str] = Field(
        max_length=3, description="Lacunas concretas relativas ao próximo nível"
    )
    roadmap_90_dias: list[str] = Field(description="Ataca diretamente os itens do gap")

    # Bônus — E lá fora?
    faixa_internacional: FaixaInternacional | None = Field(
        description=(
            "Faixa internacional do recorte, copiada da tool "
            "consultar_faixa_salarial_internacional; None apenas se a consulta falhar"
        )
    )

    # One more thing
    resumo_melhorado: str = Field(description="Pronto para colar no LinkedIn")
