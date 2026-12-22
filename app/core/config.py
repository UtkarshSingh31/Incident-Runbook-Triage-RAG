"""Application settings loaded from environment variables and .env."""

from functools import lru_cache

from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    """Runtime configuration for the API and its integrations."""

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    google_api_key: SecretStr | None = None
    gemini_model_name: str = "gemini-3.5-flash-lite"
    qdrant_url: str = "http://localhost:6333"
    qdrant_path: str = "./local_qdrant"
    qdrant_collection: str = "incident_runbooks"


@lru_cache
def get_settings() -> Settings:
    """Return the shared application settings instance."""
    return Settings()
