from functools import lru_cache

from pydantic import field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "chat-service"
    app_env: str = "development"
    app_host: str = "0.0.0.0"
    app_port: int = 8000
    app_debug: bool = True
    database_url: str = "postgresql+psycopg2://postgres:hiu123@localhost:5432/postgres"
    cors_origins: list[str] = ["*"]
    llm_provider: str = "mock"
    llm_model: str = "tdmu-chat-v1"
    knowledge_service_url: str = "http://localhost:8001"
    risk_service_url: str = "http://localhost:8002"
    user_mood_service_url: str = "http://localhost:8003"
    request_timeout_seconds: int = 10
    max_context_messages: int = 12
    session_idle_minutes: int = 60
    default_consent_version: str = "2025.12"
    default_channel: str = "web"
    default_locale: str = "vi-VN"

    model_config = SettingsConfigDict(env_file=".env", case_sensitive=False, extra="ignore")

    @field_validator("cors_origins", mode="before")
    @classmethod
    def parse_cors_origins(cls, value):
        if isinstance(value, str):
            return [item.strip() for item in value.split(",") if item.strip()]
        return value


@lru_cache
def get_settings() -> Settings:
    return Settings()
