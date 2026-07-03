"""Configuração via .env + pydantic-settings."""

from functools import lru_cache

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Configuracao(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

    anthropic_api_key: str = Field(alias="ANTHROPIC_API_KEY")
    modelo_agente: str = Field(default="claude-haiku-4-5", alias="MODELO_AGENTE")


@lru_cache
def obter_configuracao() -> Configuracao:
    return Configuracao()
