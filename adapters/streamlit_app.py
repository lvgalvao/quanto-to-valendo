"""Interface web (Fase 1) — upload de CV ou texto, um botão, uma resposta.

Uso: uv run streamlit run adapters/streamlit_app.py
"""

import logging

import streamlit as st

from core.agente import analisar_curriculo
from core.erros import ErroDeDominio
from core.extracao import extrair_texto_de_pdf
from renderers import streamlit_renderer

logging.basicConfig(level=logging.INFO)

st.set_page_config(page_title="Quanto Tô Valendo", page_icon="💰", layout="centered")

st.title("💰 Quanto Tô Valendo")
st.markdown(
    "Envie seu currículo e descubra seu valor de mercado segundo a pesquisa "
    "**State of Data Brazil** — e quanto dinheiro o próximo nível paga."
)

aba_pdf, aba_texto = st.tabs(["📄 Enviar PDF", "✏️ Colar texto"])
with aba_pdf:
    arquivo = st.file_uploader("Currículo em PDF", type=["pdf"])
with aba_texto:
    texto_colado = st.text_area("Cole o texto do seu currículo", height=260)

if st.button("Quanto tô valendo?", type="primary", use_container_width=True):
    try:
        if arquivo is not None:
            texto = extrair_texto_de_pdf(arquivo.getvalue())
        elif texto_colado.strip():
            texto = texto_colado
        else:
            st.info("Envie um PDF ou cole o texto do currículo primeiro.")
            st.stop()

        with st.spinner("Analisando quanto você tá valendo..."):
            st.session_state["analise"] = analisar_curriculo(texto)
    except ErroDeDominio as erro:
        st.session_state.pop("analise", None)
        st.error(str(erro))
    except Exception:
        logging.getLogger(__name__).exception("Falha na análise")
        st.session_state.pop("analise", None)
        st.error("Algo deu errado na análise. Tente novamente em instantes.")

if "analise" in st.session_state:
    st.divider()
    streamlit_renderer.render(st.session_state["analise"])
