from functools import lru_cache
from typing import List

from pydantic import Field, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", case_sensitive=False)

    app_name: str = Field(default="TDMU API Gateway", alias="APP_NAME")
    app_env: str = Field(default="development", alias="APP_ENV")
    debug: bool = Field(default=True, alias="DEBUG")
    host: str = Field(default="0.0.0.0", alias="HOST")
    port: int = Field(default=8000, alias="PORT")

    secret_key: str = Field(
        default="change-this-secret-key-with-at-least-32-characters",
        alias="SECRET_KEY",
    )
    jwt_algorithm: str = Field(default="HS256", alias="JWT_ALGORITHM")
    access_token_expire_minutes: int = Field(default=120, alias="ACCESS_TOKEN_EXPIRE_MINUTES")
    auth_service_base_url: str = Field(default="http://localhost:8005", alias="AUTH_SERVICE_BASE_URL")
    auth_service_timeout_seconds: float = Field(default=10.0, alias="AUTH_SERVICE_TIMEOUT_SECONDS")
    auth_jwt_issuer: str | None = Field(default=None, alias="AUTH_JWT_ISSUER")
    auth_jwt_audience: str | None = Field(default=None, alias="AUTH_JWT_AUDIENCE")

    rate_limit_per_minute: int = Field(default=120, alias="RATE_LIMIT_PER_MINUTE")
    rate_limit_window_seconds: int = Field(default=60, alias="RATE_LIMIT_WINDOW_SECONDS")
    redis_url: str = Field(default="redis://localhost:6379/0", alias="REDIS_URL")
    enable_redis_rate_limit: bool = Field(default=False, alias="ENABLE_REDIS_RATE_LIMIT")

    enable_mock_clients: bool = Field(default=False, alias="ENABLE_MOCK_CLIENTS")
    request_timeout_seconds: float = Field(default=10.0, alias="REQUEST_TIMEOUT_SECONDS")
    health_timeout_seconds: float = Field(default=3.0, alias="HEALTH_TIMEOUT_SECONDS")

    chat_service_base_url: str = Field(default="http://localhost:8001", alias="CHAT_SERVICE_BASE_URL")
    knowledge_service_base_url: str = Field(default="http://localhost:8002", alias="KNOWLEDGE_SERVICE_BASE_URL")
    user_mood_service_base_url: str = Field(default="http://localhost:8004", alias="USER_MOOD_SERVICE_BASE_URL")
    risk_detection_service_base_url: str = Field(default="http://localhost:8003", alias="RISK_DETECTION_SERVICE_BASE_URL")
    knowledge_collection_slug: str | None = Field(default=None, alias="KNOWLEDGE_COLLECTION_SLUG")
    consent_scope: str = Field(default="chat,mood,wellbeing", alias="CONSENT_SCOPE")

    file_storage_path: str = Field(default="./storage/files", alias="FILE_STORAGE_PATH")
    cors_origins: List[str] | str = Field(
        default=["http://localhost:3000", "http://localhost:8080", "http://localhost:5173"],
        alias="CORS_ORIGINS",
    )

    @field_validator("cors_origins", mode="before")
    @classmethod
    def parse_cors_origins(cls, value: List[str] | str) -> List[str]:
        if isinstance(value, str):
            return [item.strip() for item in value.split(",") if item.strip()]
        return value

    @field_validator("auth_jwt_issuer", "auth_jwt_audience", mode="before")
    @classmethod
    def empty_string_as_none(cls, value: str | None) -> str | None:
        if value is None:
            return None
        value = value.strip()
        return value or None


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    return Settings()
