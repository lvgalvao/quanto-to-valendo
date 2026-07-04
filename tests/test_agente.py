"""Testes do agente com TestModel do PydanticAI — sem gastar API."""

import pytest
from pydantic_ai.models.test import TestModel

import core.agente
import core.config
from core.schema import AnaliseCompleta


@pytest.fixture(autouse=True)
def ambiente_de_teste(monkeypatch):
    monkeypatch.setenv("ANTHROPIC_API_KEY", "chave-de-teste")
    core.config.obter_configuracao.cache_clear()
    core.agente.obter_agente.cache_clear()
    yield
    core.config.obter_configuracao.cache_clear()
    core.agente.obter_agente.cache_clear()


def test_agente_retorna_analise_completa_validada():
    agente = core.agente.obter_agente()
    with agente.override(model=TestModel()):
        analise = core.agente.analisar_curriculo(
            "Engenheiro de dados, 3 anos de experiência com Python, Airflow e Spark."
        )
    assert isinstance(analise, AnaliseCompleta)


def test_tool_registrada_e_chamada_pelo_test_model():
    agente = core.agente.obter_agente()
    modelo = TestModel()
    with agente.override(model=modelo):
        core.agente.analisar_curriculo("Analista de BI, 1 ano de experiência.")
    # TestModel chama todas as tools registradas — prova que a tool está no agente
    assert modelo.last_model_request_parameters is not None
    nomes = [t.name for t in modelo.last_model_request_parameters.function_tools]
    assert "consultar_faixa_salarial" in nomes
    assert "consultar_faixa_salarial_internacional" in nomes
