"""Testes dos contratos de dados."""

import pytest
from pydantic import ValidationError

from core.schema import (
    PROXIMO_NIVEL,
    AnaliseCompleta,
    Confianca,
    FaixaInternacional,
    FaixaSalarial,
    Senioridade,
)


def faixa(senioridade: Senioridade = Senioridade.PLENO) -> FaixaSalarial:
    return FaixaSalarial(
        cargo="Engenheiro de Dados",
        senioridade=senioridade,
        p25=6797,
        mediana=8790,
        p75=11181,
        n_respondentes=224,
        fonte="State of Data Brazil 2025-2026",
        confianca=Confianca.ALTA,
    )


def faixa_internacional() -> FaixaInternacional:
    return FaixaInternacional(
        cargo="Engenheiro de Dados",
        senioridade=Senioridade.PLENO,
        regiao="vagas globais em USD",
        p25_anual_usd=87400,
        mediana_anual_usd=120000,
        p75_anual_usd=155125,
        mediana_mensal_brl=51700,
        n_respondentes=2253,
        fonte="aijobs.net Global AI/ML Salary Index 2025",
        confianca=Confianca.ALTA,
    )


def analise_valida(**sobrescritas) -> AnaliseCompleta:
    campos = dict(
        faixa_salarial=faixa(),
        recorte_utilizado="Engenheiro de Dados / Pleno",
        match_exato=True,
        senioridade_estimada=Senioridade.PLENO,
        justificativa_senioridade="3 anos com Airflow e Spark em produção.",
        faixa_proximo_nivel=faixa(Senioridade.SENIOR),
        delta_mensal=6495.0,
        gap_para_proximo_nivel=["Arquitetura de dados", "Liderança técnica"],
        roadmap_90_dias=["Desenhar um data lake de ponta a ponta"],
        faixa_internacional=faixa_internacional(),
        resumo_melhorado="Engenheiro de dados com 3 anos de experiência...",
    )
    campos.update(sobrescritas)
    return AnaliseCompleta(**campos)


def test_analise_completa_valida():
    analise = analise_valida()
    assert analise.faixa_salarial.mediana == 8790


def test_gap_limitado_a_tres_itens():
    with pytest.raises(ValidationError):
        analise_valida(gap_para_proximo_nivel=["a", "b", "c", "d"])


def test_perfil_staff_sem_proximo_nivel():
    analise = analise_valida(
        senioridade_estimada=Senioridade.STAFF,
        faixa_proximo_nivel=None,
        delta_mensal=None,
    )
    assert analise.delta_mensal is None


def test_faixa_internacional_pode_ser_none():
    analise = analise_valida(faixa_internacional=None)
    assert analise.faixa_internacional is None


def test_progressao_de_senioridade():
    assert PROXIMO_NIVEL[Senioridade.JUNIOR] is Senioridade.PLENO
    assert PROXIMO_NIVEL[Senioridade.STAFF] is None
