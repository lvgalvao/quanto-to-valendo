"""Agente PydanticAI — analisa o currículo e devolve a AnaliseCompleta."""

import logging
from functools import lru_cache

from pydantic_ai import Agent
from pydantic_ai.models.anthropic import AnthropicModel
from pydantic_ai.providers.anthropic import AnthropicProvider

from core.config import obter_configuracao
from core.prompts import system_prompt
from core.schema import AnaliseCompleta
from core.tools import consultar_faixa_salarial, consultar_faixa_salarial_internacional

logger = logging.getLogger(__name__)


@lru_cache
def obter_agente() -> Agent[None, AnaliseCompleta]:
    configuracao = obter_configuracao()
    modelo = AnthropicModel(
        configuracao.modelo_agente,
        provider=AnthropicProvider(api_key=configuracao.anthropic_api_key),
    )
    agente = Agent(
        modelo,
        output_type=AnaliseCompleta,
        system_prompt=system_prompt(),
        retries=2,
    )
    agente.tool_plain(consultar_faixa_salarial)
    agente.tool_plain(consultar_faixa_salarial_internacional)
    return agente


def analisar_curriculo(texto: str) -> AnaliseCompleta:
    """Analisa o texto de um currículo e responde: quanto tô valendo?"""
    logger.info("Analisando currículo com %d caracteres", len(texto))
    resultado = obter_agente().run_sync(
        f"Analise este currículo e responda quanto esse perfil está valendo:\n\n{texto}"
    )
    return resultado.output
