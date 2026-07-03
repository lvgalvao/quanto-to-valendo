"""Erros de domínio — adapters os traduzem em mensagens amigáveis."""


class ErroDeDominio(Exception):
    """Base dos erros de domínio do Quanto Tô Valendo."""


class PDFSemTextoError(ErroDeDominio):
    """O PDF não contém texto extraível (provavelmente escaneado/imagem)."""


class PerfilSemMatchError(ErroDeDominio):
    """Nenhum recorte do dataset é utilizável para o perfil."""
