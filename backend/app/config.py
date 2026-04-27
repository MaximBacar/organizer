# app/config.py
from functools import lru_cache
from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import Field, computed_field


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )

    # --- app ---
    app_name: str = "Organizer"
    app_version: str = "0.1.0"
    debug: bool = False
    secret_key: str = Field(..., description="JWT signing")

    # --- database ---
    database_url: str = Field(
        default="sqlite+aiosqlite:///./dev.db",
        description="Database url",
    )

@lru_cache
def get_settings() -> Settings:
    return Settings()


settings = get_settings()