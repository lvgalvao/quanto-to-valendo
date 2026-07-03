"""Renderer de texto: AnaliseCompleta → markdown puro.

Usado pela CLI hoje; o Telegram reaproveita na Fase 2.
"""

from core.schema import AnaliseCompleta
from renderers.base import formatar_reais

AVISO_ESTIMATIVA = (
    "_Estimativa derivada de faixas autodeclaradas da pesquisa; "
    "há alta dispersão salarial em todos os níveis._"
)


def render(analise: AnaliseCompleta) -> str:
    faixa = analise.faixa_salarial
    partes = [
        "# 💰 Quanto você tá valendo",
        f"## Valor típico: {formatar_reais(faixa.mediana)}/mês",
        f"A maioria dos profissionais como você ({analise.recorte_utilizado}) ganha "
        f"entre {formatar_reais(faixa.p25)} e {formatar_reais(faixa.p75)} por mês.",
        f"**Senioridade estimada:** {analise.senioridade_estimada.value} — "
        f"{analise.justificativa_senioridade}",
        f"Fonte: {faixa.fonte} · confiança {faixa.confianca.value}",
        AVISO_ESTIMATIVA,
    ]
    if not analise.match_exato:
        partes.append(
            "⚠️ _Não havia recorte exato para o seu perfil; usamos o mais próximo: "
            f"{analise.recorte_utilizado}._"
        )

    partes.append("\n# 📈 O que está na mesa")
    if analise.faixa_proximo_nivel is not None and analise.delta_mensal is not None:
        proxima = analise.faixa_proximo_nivel
        partes.append(f"## {formatar_reais(analise.delta_mensal)} a mais por mês")
        partes.append(
            f"No próximo nível ({proxima.senioridade.value}), o valor típico é "
            f"{formatar_reais(proxima.mediana)}/mês. Essa é a distância entre você e ele."
        )
    else:
        partes.append(
            "## Você está no topo da tabela\n"
            "Perfil staff — a pesquisa não tem nível acima. O jogo agora é "
            "sustentar e expandir esse patamar."
        )

    partes.append("\n# 🛣️ O caminho")
    partes.append("**O que fecha o gap:**")
    partes.extend(f"{i}. {item}" for i, item in enumerate(analise.gap_para_proximo_nivel, 1))
    partes.append("\n**Roadmap de 90 dias:**")
    partes.extend(f"- {passo}" for passo in analise.roadmap_90_dias)

    partes.append("\n# ✨ One more thing")
    partes.append("Seu resumo reescrito, pronto para colar no LinkedIn:")
    partes.append(f"\n> {analise.resumo_melhorado}")

    return "\n\n".join(partes)
