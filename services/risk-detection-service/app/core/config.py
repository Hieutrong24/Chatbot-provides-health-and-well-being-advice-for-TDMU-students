from pydantic import field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "Risk Detection Service"
    app_env: str = "development"
    api_v1_prefix: str = "/api/v1"

    database_url: str = "postgresql+psycopg2://postgres:hiu123@localhost:5432/postgres"

    risk_high_threshold: float = 0.85
    risk_medium_threshold: float = 0.60

    allowed_origins: str = "http://localhost:3000,http://127.0.0.1:3000"
    escalation_allowed_channels: str = "hotline,email,counselor,admin"

    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore",
    )

    @field_validator("risk_high_threshold")
    @classmethod
    def validate_high_threshold(cls, value: float) -> float:
        if not 0 <= value <= 1:
            raise ValueError("risk_high_threshold must be between 0 and 1")
        return value

    @field_validator("risk_medium_threshold")
    @classmethod
    def validate_medium_threshold(cls, value: float) -> float:
        if not 0 <= value <= 1:
            raise ValueError("risk_medium_threshold must be between 0 and 1")
        return value

    @field_validator("allowed_origins", "escalation_allowed_channels")
    @classmethod
    def validate_csv_fields(cls, value: str) -> str:
        return value.strip()

    @property
    def cors_origins(self) -> list[str]:
        return [origin.strip() for origin in self.allowed_origins.split(",") if origin.strip()]

    @property
    def escalation_channels(self) -> set[str]:
        return {item.strip().lower() for item in self.escalation_allowed_channels.split(",") if item.strip()}


settings = Settings()
