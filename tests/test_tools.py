"""Testes da tool de consulta salarial contra o dataset real."""

import pytest

from core.schema import Confianca, Senioridade
from core.tools import (
    CARGO_STAFF_GERAL,
    _confianca_por_n,
    consultar_faixa_salarial,
    consultar_faixa_salarial_internacional,
)


def test_match_exato():
    resultado = consultar_faixa_salarial("Engenheiro de Dados", Senioridade.PLENO)
    assert resultado["match_exato"] is True
    assert resultado["faixa"]["cargo"] == "Engenheiro de Dados"
    assert resultado["faixa"]["p25"] < resultado["faixa"]["mediana"] < resultado["faixa"]["p75"]


def test_sinonimo_resolve_para_cargo_canonico():
    resultado = consultar_faixa_salarial("Machine Learning Engineer", Senioridade.SENIOR)
    assert resultado["faixa"]["cargo"] == "Engenheiro de Dados"
    assert resultado["match_exato"] is False
    assert resultado["aviso"] is not None


def test_staff_usa_proxy_geral():
    resultado = consultar_faixa_salarial("Cientista de Dados", Senioridade.STAFF)
    assert resultado["faixa"]["cargo"] == CARGO_STAFF_GERAL
    assert resultado["match_exato"] is False


def test_cargo_irreconhecivel_cai_no_recorte_conservador():
    resultado = consultar_faixa_salarial("Domador de Leões", Senioridade.JUNIOR)
    assert resultado["faixa"]["cargo"] == "Analista de Dados"
    assert resultado["match_exato"] is False


def test_acentos_e_caixa_nao_importam():
    resultado = consultar_faixa_salarial("engenheiro de dados", Senioridade.PLENO)
    assert resultado["match_exato"] is True


@pytest.mark.parametrize(
    ("n", "esperada"),
    [(250, Confianca.ALTA), (120, Confianca.MEDIA), (50, Confianca.BAIXA)],
)
def test_confianca_derivada_de_n(n, esperada):
    assert _confianca_por_n(n) is esperada


def test_internacional_match_exato():
    resultado = consultar_faixa_salarial_internacional("Engenheiro de Dados", Senioridade.PLENO)
    assert resultado["match_exato"] is True
    faixa = resultado["faixa"]
    assert faixa["cargo"] == "Engenheiro de Dados"
    assert faixa["p25_anual_usd"] < faixa["mediana_anual_usd"] < faixa["p75_anual_usd"]


def test_internacional_conversao_usa_cotacao_do_dataset():
    resultado = consultar_faixa_salarial_internacional("Cientista de Dados", Senioridade.SENIOR)
    faixa = resultado["faixa"]
    esperado = faixa["mediana_anual_usd"] * resultado["cotacao_usd_brl"] / 12
    assert faixa["mediana_mensal_brl"] == pytest.approx(esperado, abs=1)


def test_internacional_cargo_irreconhecivel_cai_no_recorte_conservador():
    resultado = consultar_faixa_salarial_internacional("Domador de Leões", Senioridade.JUNIOR)
    assert resultado["faixa"]["cargo"] == "Analista de Dados"
    assert resultado["match_exato"] is False
    assert resultado["aviso"] is not None


@pytest.mark.parametrize("senioridade", list(Senioridade))
@pytest.mark.parametrize(
    "cargo", ["Analista de Dados", "Cientista de Dados", "Engenheiro de Dados"]
)
def test_internacional_cobre_todos_os_recortes(cargo, senioridade):
    resultado = consultar_faixa_salarial_internacional(cargo, senioridade)
    assert resultado["faixa"]["senioridade"] == senioridade.value
