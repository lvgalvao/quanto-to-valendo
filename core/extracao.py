"""Extração de texto de currículos — PDF ou texto puro → str."""

import logging
from io import BytesIO
from pathlib import Path

from pypdf import PdfReader

from core.erros import PDFSemTextoError

logger = logging.getLogger(__name__)

MENSAGEM_PDF_SEM_TEXTO = (
    "Não consegui extrair texto desse PDF — ele parece ser escaneado ou conter "
    "apenas imagens. Tente exportar o currículo como PDF de texto ou cole o "
    "conteúdo diretamente."
)


def extrair_texto_de_pdf(origem: bytes | Path) -> str:
    """Extrai o texto de um PDF (bytes ou caminho).

    Levanta PDFSemTextoError se o PDF não tiver texto extraível.
    """
    leitor = PdfReader(BytesIO(origem) if isinstance(origem, bytes) else str(origem))
    paginas = [pagina.extract_text() or "" for pagina in leitor.pages]
    texto = "\n".join(paginas).strip()
    if not texto:
        raise PDFSemTextoError(MENSAGEM_PDF_SEM_TEXTO)
    logger.info("PDF extraído: %d páginas, %d caracteres", len(leitor.pages), len(texto))
    return texto
