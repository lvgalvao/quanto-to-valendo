"""Renderer Streamlit: AnaliseCompleta → componentes st.*"""

import streamlit as st

from core.schema import AnaliseCompleta
from renderers.base import formatar_dolares, formatar_multiplo, formatar_reais

AVISO_ESTIMATIVA = (
    "Estimativa derivada de faixas autodeclaradas da pesquisa; "
    "há alta dispersão salarial em todos os níveis."
)

AVISO_INTERNACIONAL = (
    "Comparação ilustrativa: vagas internacionais em dólar (remoto ou mudança de país) "
    "envolvem custo de vida, impostos, câmbio e regime de contratação diferentes."
)


def render(analise: AnaliseCompleta) -> None:
    faixa = analise.faixa_salarial

    # Ato 1 — O Veredito
    st.header("💰 Quanto você tá valendo")
    st.metric("Valor típico", f"{formatar_reais(faixa.mediana)}/mês")
    st.markdown(
        f"A maioria dos profissionais como você (**{analise.recorte_utilizado}**) ganha "
        f"entre **{formatar_reais(faixa.p25)}** e **{formatar_reais(faixa.p75)}** por mês."
    )
    if not analise.match_exato:
        st.warning(
            "Não havia recorte exato para o seu perfil; usamos o mais próximo: "
            f"{analise.recorte_utilizado}."
        )
    st.markdown(
        f"**Senioridade estimada:** {analise.senioridade_estimada.value} — "
        f"{analise.justificativa_senioridade}"
    )
    st.caption(f"Fonte: {faixa.fonte} · confiança {faixa.confianca.value} · {AVISO_ESTIMATIVA}")

    st.divider()

    # Ato 2 — O Delta
    st.header("📈 O que está na mesa")
    if analise.faixa_proximo_nivel is not None and analise.delta_mensal is not None:
        proxima = analise.faixa_proximo_nivel
        st.metric(
            f"No próximo nível ({proxima.senioridade.value}), você valeria",
            f"{formatar_reais(proxima.mediana)}/mês",
            delta=f"{formatar_reais(analise.delta_mensal)} a mais por mês",
        )
    else:
        st.success(
            "**Você está no topo da tabela.** Perfil staff — a pesquisa não tem nível "
            "acima. O jogo agora é sustentar e expandir esse patamar."
        )

    st.divider()

    # Ato 3 — O Caminho
    st.header("🛣️ O caminho")
    st.subheader("O que fecha o gap")
    for i, item in enumerate(analise.gap_para_proximo_nivel, 1):
        st.markdown(f"**{i}.** {item}")
    st.subheader("Roadmap de 90 dias")
    for passo in analise.roadmap_90_dias:
        st.markdown(f"- {passo}")

    st.divider()

    # Bônus — E lá fora?
    st.header("🌍 E lá fora?")
    internacional = analise.faixa_internacional
    if internacional is not None:
        multiplo = formatar_multiplo(internacional.mediana_mensal_brl, faixa.mediana)
        st.metric(
            f"No mercado internacional ({internacional.regiao}), o valor típico é",
            f"{formatar_dolares(internacional.mediana_anual_usd)}/ano",
            delta=f"≈ {formatar_reais(internacional.mediana_mensal_brl)}/mês"
            + (f" — {multiplo} o valor típico local" if multiplo else ""),
        )
        st.markdown(
            "A maioria dos profissionais como você ganha entre "
            f"**{formatar_dolares(internacional.p25_anual_usd)}** e "
            f"**{formatar_dolares(internacional.p75_anual_usd)}** por ano."
        )
        st.caption(
            f"Fonte: {internacional.fonte} · confiança {internacional.confianca.value} · "
            f"{AVISO_INTERNACIONAL}"
        )
    else:
        st.info("Não foi possível consultar a faixa internacional nesta análise.")

    st.divider()

    # One more thing
    st.header("✨ One more thing")
    st.markdown("Seu resumo reescrito, pronto para colar no LinkedIn:")
    st.code(analise.resumo_melhorado, language=None, wrap_lines=True)
