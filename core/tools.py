"""Tool de dados de mercado — única fonte permitida de números salariais."""

import json
import logging
import unicodedata
from functools import lru_cache
from pathlib import Path

from core.erros import PerfilSemMatchError
from core.schema import Confianca, FaixaInternacional, FaixaSalarial, Senioridade

logger = logging.getLogger(__name__)

CAMINHO_DADOS = Path(__file__).parent.parent / "dados" / "salarios.json"
CAMINHO_DADOS_INTERNACIONAL = Path(__file__).parent.parent / "dados" / "salarios_internacional.json"

CARGO_STAFF_GERAL = "Geral (todas as funções)"

# Sinônimos → cargo canônico do dataset (chaves já normalizadas)
SINONIMOS_CARGO = {
    "analista de bi": "Analista de Dados",
    "analista de business intelligence": "Analista de Dados",
    "analista de negocios": "Analista de Dados",
    "data analyst": "Analista de Dados",
    "data scientist": "Cientista de Dados",
    "cientista de dados": "Cientista de Dados",
    "data engineer": "Engenheiro de Dados",
    "engenheiro de ml": "Engenheiro de Dados",
    "engenheiro de machine learning": "Engenheiro de Dados",
    "ml engineer": "Engenheiro de Dados",
    "machine learning engineer": "Engenheiro de Dados",
    "analytics engineer": "Engenheiro de Dados",
}


def _normalizar(texto: str) -> str:
    sem_acentos = unicodedata.normalize("NFKD", texto).encode("ascii", "ignore").decode()
    return sem_acentos.lower().strip()


def _confianca_por_n(n_respondentes: int) -> Confianca:
    if n_respondentes >= 200:
        return Confianca.ALTA
    if n_respondentes >= 80:
        return Confianca.MEDIA
    return Confianca.BAIXA


@lru_cache
def _carregar_dataset(caminho: Path = CAMINHO_DADOS) -> list[dict]:
    with open(caminho, encoding="utf-8") as f:
        return json.load(f)


def _resolver_cargo(cargo: str, dataset: list[dict]) -> str | None:
    """Resolve o cargo pedido para um cargo canônico do dataset, se possível."""
    pedido = _normalizar(cargo)
    if pedido in SINONIMOS_CARGO:
        return SINONIMOS_CARGO[pedido]
    canonicos = {r["cargo"] for r in dataset}
    for canonico in canonicos:
        if _normalizar(canonico) == pedido:
            return canonico
    # Match por palavra-chave: "engenheiro de dados senior na empresa X" etc.
    for chave in ("engenheiro", "engineer", "cientista", "scientist", "analista", "analyst"):
        if chave in pedido:
            for canonico in canonicos:
                if chave in _normalizar(canonico):
                    return canonico
    return None


def _montar_faixa(registro: dict) -> FaixaSalarial:
    return FaixaSalarial(**registro, confianca=_confianca_por_n(registro["n_respondentes"]))


def consultar_faixa_salarial(cargo: str, senioridade: Senioridade) -> dict:
    """Consulta a faixa salarial (R$/mês) de um recorte cargo × senioridade.

    Retorna a faixa do dataset State of Data Brazil. Se não houver match
    exato, devolve o recorte mais próximo com match_exato=False.
    """
    dataset = _carregar_dataset()
    cargo_canonico = _resolver_cargo(cargo, dataset)

    def buscar(cargo_alvo: str, nivel: Senioridade) -> dict | None:
        for registro in dataset:
            if registro["cargo"] == cargo_alvo and registro["senioridade"] == nivel.value:
                return registro
        return None

    registro = None
    match_exato = False

    if cargo_canonico:
        registro = buscar(cargo_canonico, senioridade)
        # Sinônimo resolvido ainda é match exato de recorte; cargo não-canônico
        # (ex.: "Analista de BI") é aproximação declarada.
        match_exato = registro is not None and _normalizar(cargo) == _normalizar(cargo_canonico)

    if registro is None and senioridade == Senioridade.STAFF:
        # Staff só existe agregado por nível na pesquisa — proxy geral.
        registro = buscar(CARGO_STAFF_GERAL, Senioridade.STAFF)

    if registro is None and cargo_canonico is None:
        # Cargo irreconhecível → usa Analista de Dados (piso do mercado) como
        # recorte conservador mais próximo.
        registro = buscar("Analista de Dados", senioridade)

    if registro is None:
        raise PerfilSemMatchError(
            f"Nenhum recorte utilizável para cargo={cargo!r}, senioridade={senioridade.value!r}."
        )

    logger.info(
        "Consulta: %s/%s → %s/%s (match_exato=%s)",
        cargo,
        senioridade.value,
        registro["cargo"],
        registro["senioridade"],
        match_exato,
    )
    faixa = _montar_faixa(registro)
    return {
        "faixa": faixa.model_dump(),
        "match_exato": match_exato,
        "recorte_utilizado": f"{registro['cargo']} / {registro['senioridade'].capitalize()}",
        "aviso": None
        if match_exato
        else "Recorte aproximado — o dataset não tem esse cargo × senioridade exato.",
    }


@lru_cache
def _carregar_dataset_internacional(
    caminho: Path = CAMINHO_DADOS_INTERNACIONAL,
) -> dict:
    with open(caminho, encoding="utf-8") as f:
        return json.load(f)


def consultar_faixa_salarial_internacional(cargo: str, senioridade: Senioridade) -> dict:
    """Consulta a faixa salarial internacional (US$/ano) de um recorte cargo × senioridade.

    Retorna a faixa de vagas internacionais em dólar para o mesmo recorte,
    com a mediana já convertida para R$/mês pela cotação congelada no dataset.
    Sem match exato → recorte mais próximo com match_exato=False.
    """
    dados = _carregar_dataset_internacional()
    faixas: list[dict] = dados["faixas"]
    cotacao: float = dados["cotacao_usd_brl"]
    cargo_canonico = _resolver_cargo(cargo, faixas)

    def buscar(cargo_alvo: str, nivel: Senioridade) -> dict | None:
        for registro in faixas:
            if registro["cargo"] == cargo_alvo and registro["senioridade"] == nivel.value:
                return registro
        return None

    registro = None
    match_exato = False

    if cargo_canonico:
        registro = buscar(cargo_canonico, senioridade)
        match_exato = registro is not None and _normalizar(cargo) == _normalizar(cargo_canonico)

    if registro is None and cargo_canonico is None:
        # Mesmo recorte conservador do dataset nacional.
        registro = buscar("Analista de Dados", senioridade)

    if registro is None:
        raise PerfilSemMatchError(
            f"Nenhum recorte internacional para cargo={cargo!r}, senioridade={senioridade.value!r}."
        )

    faixa = FaixaInternacional(
        **registro,
        mediana_mensal_brl=round(registro["mediana_anual_usd"] * cotacao / 12),
        confianca=_confianca_por_n(registro["n_respondentes"]),
    )
    logger.info(
        "Consulta internacional: %s/%s → %s/%s (match_exato=%s)",
        cargo,
        senioridade.value,
        registro["cargo"],
        registro["senioridade"],
        match_exato,
    )
    return {
        "faixa": faixa.model_dump(),
        "match_exato": match_exato,
        "cotacao_usd_brl": cotacao,
        "data_cotacao": dados["data_cotacao"],
        "aviso": None
        if match_exato
        else "Recorte internacional aproximado — sem esse cargo × senioridade exato.",
    }
