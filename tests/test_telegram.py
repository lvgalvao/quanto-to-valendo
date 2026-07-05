"""Testes do adapter do Telegram — só as funções puras, sem rede nem API."""

from adapters.telegram import (
    LIMITE_MENSAGEM_TELEGRAM,
    dividir_em_mensagens,
    markdown_para_html_telegram,
)
from core.schema import AnaliseCompleta, Confianca, FaixaSalarial, Senioridade
from renderers import texto_renderer


def analise_de_exemplo() -> AnaliseCompleta:
    def faixa(senioridade: Senioridade) -> FaixaSalarial:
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

    return AnaliseCompleta(
        faixa_salarial=faixa(Senioridade.PLENO),
        recorte_utilizado="Engenheiro de Dados / Pleno",
        match_exato=False,
        senioridade_estimada=Senioridade.PLENO,
        justificativa_senioridade="3 anos com Airflow & Spark em produção.",
        faixa_proximo_nivel=faixa(Senioridade.SENIOR),
        delta_mensal=6495.0,
        gap_para_proximo_nivel=["Arquitetura de dados", "Liderança técnica"],
        roadmap_90_dias=["Desenhar um data lake de ponta a ponta"],
        resumo_melhorado="Engenheiro de dados com 3 anos de experiência...",
    )


class TestMarkdownParaHtmlTelegram:
    def test_titulos_viram_negrito(self):
        assert markdown_para_html_telegram("# Título") == "<b>Título</b>"
        assert markdown_para_html_telegram("## Subtítulo") == "<b>Subtítulo</b>"

    def test_enfases_inline(self):
        assert markdown_para_html_telegram("**forte** e _sutil_") == "<b>forte</b> e <i>sutil</i>"

    def test_citacao_vira_blockquote(self):
        esperado = "<blockquote>resumo pronto</blockquote>"
        assert markdown_para_html_telegram("> resumo pronto") == esperado

    def test_escapa_html_do_conteudo(self):
        assert markdown_para_html_telegram("Airflow & Spark <3") == "Airflow &amp; Spark &lt;3"

    def test_render_completo_nao_vaza_markdown(self):
        html = markdown_para_html_telegram(texto_renderer.render(analise_de_exemplo()))
        assert "# " not in html
        assert "**" not in html
        assert "<b>" in html
        assert "<blockquote>" in html


class TestDividirEmMensagens:
    def test_texto_curto_vira_uma_mensagem(self):
        assert dividir_em_mensagens("oi\n\ntudo bem") == ["oi\n\ntudo bem"]

    def test_quebra_em_paragrafos_sem_estourar_o_limite(self):
        blocos = [f"bloco {i} " + "x" * 1500 for i in range(6)]
        partes = dividir_em_mensagens("\n\n".join(blocos))
        assert len(partes) > 1
        assert all(len(parte) <= LIMITE_MENSAGEM_TELEGRAM for parte in partes)
        assert "\n\n".join(partes) == "\n\n".join(blocos)

    def test_bloco_gigante_recebe_corte_duro(self):
        partes = dividir_em_mensagens("y" * (LIMITE_MENSAGEM_TELEGRAM + 100))
        assert len(partes) == 2
        assert all(len(parte) <= LIMITE_MENSAGEM_TELEGRAM for parte in partes)

    def test_analise_real_cabe_nas_mensagens(self):
        html = markdown_para_html_telegram(texto_renderer.render(analise_de_exemplo()))
        for parte in dividir_em_mensagens(html):
            assert len(parte) <= LIMITE_MENSAGEM_TELEGRAM
