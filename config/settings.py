from pydantic_settings import BaseSettings, SettingsConfigDict
from functools import lru_cache


class Settings(BaseSettings):
    app_name: str = "Analise de Dados API"
    debug: bool = True
    database_url: str = "sqlite:///./data/analise.db"
    ollama_base_url: str = "http://localhost:11434"
    ollama_model: str = "llama3.2"
    max_upload_mb: int = 100
    api_key: str = ""
    cors_origins: str = "*"

    model_config = SettingsConfigDict(env_file=".env")


@lru_cache
def get_settings() -> Settings:
    return Settings()

