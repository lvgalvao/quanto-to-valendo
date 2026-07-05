"""Bot do Telegram (Fase 2) — recebe currículo em PDF ou texto e responde a análise.

Uso: uv run telegram-bot

Requer TELEGRAM_BOT_TOKEN no .env (criado com o @BotFather).
Stateless: cada mensagem é uma análise independente; nada é compartilhado
entre conversas.
"""

import asyncio
import logging
import re
from html import escape

from pydantic import Field, ValidationError
from pydantic_settings import BaseSettings, SettingsConfigDict
from telegram import Update
from telegram.constants import ChatAction, ParseMode
from telegram.ext import (
    Application,
    CommandHandler,
    ContextTypes,
    MessageHandler,
    filters,
)

from core.agente import analisar_curriculo
from core.erros import ErroDeDominio
from core.extracao import extrair_texto_de_pdf
from core.schema import AnaliseCompleta
from renderers import texto_renderer

logger = logging.getLogger(__name__)

LIMITE_MENSAGEM_TELEGRAM = 4096
TAMANHO_MINIMO_CURRICULO = 200

MENSAGEM_BOAS_VINDAS = (
    "💰 <b>Quanto Tô Valendo</b>\n\n"
    "Me envie seu currículo e eu te digo quanto você está valendo no mercado "
    "de dados, segundo a pesquisa <b>State of Data Brazil</b> — e quanto "
    "dinheiro o próximo nível paga.\n\n"
    "Você pode:\n"
    '📄 Enviar o PDF do seu perfil do LinkedIn ("Salvar como PDF")\n'
    "✏️ Colar o texto do currículo direto aqui na conversa"
)
MENSAGEM_TEXTO_CURTO = (
    "Isso parece curto demais para um currículo. 🤔\n\n"
    "Cole o texto completo do seu currículo ou envie o PDF "
    '(o "Salvar como PDF" do LinkedIn funciona ótimo).'
)
MENSAGEM_DOCUMENTO_INVALIDO = (
    "Só consigo ler currículos em PDF por enquanto. "
    "Envie um .pdf ou cole o texto direto na conversa."
)
MENSAGEM_ANALISANDO = "🔍 Analisando quanto você tá valendo... isso leva alguns segundos."
MENSAGEM_ERRO_GENERICO = "Algo deu errado na análise. Tente novamente em instantes."


class ConfiguracaoTelegram(BaseSettings):
    """Configuração específica deste canal — o core não conhece o Telegram."""

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    telegram_bot_token: str = Field(alias="TELEGRAM_BOT_TOKEN")


def markdown_para_html_telegram(markdown: str) -> str:
    """Converte o markdown do texto_renderer para o HTML aceito pelo Telegram.

    O Telegram não entende títulos (#) nem **negrito** de markdown; títulos e
    negritos viram <b>, itálicos viram <i> e citações viram <blockquote>.
    """
    blocos_html = []
    for bloco in markdown.split("\n\n"):
        linhas = []
        for linha in bloco.splitlines():
            linha = escape(linha, quote=False)
            if linha.startswith("## "):
                linha = f"<b>{linha[3:]}</b>"
            elif linha.startswith("# "):
                linha = f"<b>{linha[2:]}</b>"
            elif linha.startswith("&gt; "):
                linha = f"<blockquote>{linha[5:]}</blockquote>"
            linhas.append(linha)
        bloco_html = "\n".join(linhas)
        bloco_html = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", bloco_html)
        bloco_html = re.sub(r"_(.+?)_", r"<i>\1</i>", bloco_html)
        blocos_html.append(bloco_html)
    return "\n\n".join(blocos_html)


def dividir_em_mensagens(texto: str, limite: int = LIMITE_MENSAGEM_TELEGRAM) -> list[str]:
    """Divide o texto em mensagens de até `limite` caracteres.

    Quebra em fronteiras de parágrafo para não partir tags HTML ao meio.
    """
    mensagens: list[str] = []
    atual = ""
    for bloco in texto.split("\n\n"):
        candidato = f"{atual}\n\n{bloco}" if atual else bloco
        if len(candidato) <= limite:
            atual = candidato
            continue
        if atual:
            mensagens.append(atual)
        while len(bloco) > limite:
            mensagens.append(bloco[:limite])
            bloco = bloco[limite:]
        atual = bloco
    if atual:
        mensagens.append(atual)
    return mensagens


def _extrair_e_analisar(origem: bytes | str) -> AnaliseCompleta:
    """Pipeline síncrono completo — roda em thread para não travar o event loop."""
    texto = extrair_texto_de_pdf(origem) if isinstance(origem, bytes) else origem
    return analisar_curriculo(texto)


async def _analisar_e_responder(update: Update, origem: bytes | str) -> None:
    mensagem = update.effective_message
    await mensagem.chat.send_action(ChatAction.TYPING)
    aviso = await mensagem.reply_text(MENSAGEM_ANALISANDO)
    try:
        analise = await asyncio.to_thread(_extrair_e_analisar, origem)
    except ErroDeDominio as erro:
        await aviso.edit_text(str(erro))
        return
    except Exception:
        logger.exception("Falha na análise")
        await aviso.edit_text(MENSAGEM_ERRO_GENERICO)
        return

    await aviso.delete()
    html = markdown_para_html_telegram(texto_renderer.render(analise))
    for parte in dividir_em_mensagens(html):
        await mensagem.reply_text(parte, parse_mode=ParseMode.HTML)


async def comando_start(update: Update, _: ContextTypes.DEFAULT_TYPE) -> None:
    await update.effective_message.reply_text(MENSAGEM_BOAS_VINDAS, parse_mode=ParseMode.HTML)


async def receber_pdf(update: Update, _: ContextTypes.DEFAULT_TYPE) -> None:
    arquivo = await update.effective_message.document.get_file()
    conteudo = bytes(await arquivo.download_as_bytearray())
    await _analisar_e_responder(update, conteudo)


async def receber_documento_invalido(update: Update, _: ContextTypes.DEFAULT_TYPE) -> None:
    await update.effective_message.reply_text(MENSAGEM_DOCUMENTO_INVALIDO)


async def receber_texto(update: Update, _: ContextTypes.DEFAULT_TYPE) -> None:
    texto = update.effective_message.text.strip()
    if len(texto) < TAMANHO_MINIMO_CURRICULO:
        await update.effective_message.reply_text(MENSAGEM_TEXTO_CURTO)
        return
    await _analisar_e_responder(update, texto)


async def registrar_erro(update: object, contexto: ContextTypes.DEFAULT_TYPE) -> None:
    logger.error("Erro no processamento de update do Telegram", exc_info=contexto.error)


def main() -> None:
    logging.basicConfig(level=logging.INFO)
    try:
        configuracao = ConfiguracaoTelegram()
    except ValidationError as erro:
        raise SystemExit(
            "TELEGRAM_BOT_TOKEN não configurado. Crie um bot com o @BotFather "
            "e adicione o token ao .env (ver .env.example)."
        ) from erro

    aplicacao = Application.builder().token(configuracao.telegram_bot_token).build()
    aplicacao.add_handler(CommandHandler(["start", "ajuda", "help"], comando_start))
    aplicacao.add_handler(MessageHandler(filters.Document.PDF, receber_pdf))
    aplicacao.add_handler(MessageHandler(filters.Document.ALL, receber_documento_invalido))
    aplicacao.add_handler(MessageHandler(filters.TEXT & ~filters.COMMAND, receber_texto))
    aplicacao.add_error_handler(registrar_erro)

    logger.info("Bot do Telegram no ar (polling). Ctrl+C para encerrar.")
    aplicacao.run_polling(allowed_updates=Update.ALL_TYPES)


# Sem bloco __main__ de propósito: executar `python adapters/telegram.py` faria
# este módulo sombrear o pacote `telegram` da biblioteca. Use `uv run telegram-bot`.
