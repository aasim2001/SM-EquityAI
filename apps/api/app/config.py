"""Application configuration for the SM-EquityAI foundation API."""

from functools import lru_cache
from pathlib import Path

from pydantic import field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict

API_ROOT = Path(__file__).resolve().parent.parent


class Settings(BaseSettings):
    """Runtime settings loaded from environment variables."""

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore",
    )

    app_name: str = "sm-equityai-api"
    app_env: str = "local"
    execution_mode: str = "paper"
    database_url: str = (
        "postgresql+psycopg://sm_equity:sm_equity_local_dev@localhost:5432/sm_equity_dev"
    )
    alembic_ini_path: Path = API_ROOT / "alembic.ini"

    @field_validator("execution_mode")
    @classmethod
    def validate_paper_mode(cls, value: str) -> str:
        """Enforce paper-mode operation for the SEAI-001 foundation."""
        normalized = value.strip().lower()
        if normalized != "paper":
            raise ValueError("Only EXECUTION_MODE=paper is permitted in SEAI-001.")
        return normalized


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    """Return cached application settings."""
    return Settings()
