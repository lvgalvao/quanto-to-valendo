"""Testes da extração de texto de PDF."""

from io import BytesIO
from pathlib import Path

import pytest
from pypdf import PdfWriter

from core.erros import PDFSemTextoError
from core.extracao import extrair_texto_de_pdf


def pdf_em_branco() -> bytes:
    escritor = PdfWriter()
    escritor.add_blank_page(width=595, height=842)
    buffer = BytesIO()
    escritor.write(buffer)
    return buffer.getvalue()


def test_pdf_sem_texto_levanta_erro_de_dominio():
    with pytest.raises(PDFSemTextoError) as excecao:
        extrair_texto_de_pdf(pdf_em_branco())
    assert "cole o conteúdo" in str(excecao.value)


def test_pdf_de_exemplo_extrai_texto():
    texto = extrair_texto_de_pdf(Path("exemplos/profile_example.pdf"))
    assert len(texto) > 100
