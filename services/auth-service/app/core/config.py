from functools import lru_cache
from typing import List

from pydantic import Field, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file='.env', env_file_encoding='utf-8', case_sensitive=False)

    app_name: str = Field(default='TDMU Auth Service', alias='APP_NAME')
    app_env: str = Field(default='development', alias='APP_ENV')
    debug: bool = Field(default=True, alias='DEBUG')
    host: str = Field(default='0.0.0.0', alias='HOST')
    port: int = Field(default=8005, alias='PORT')
    api_prefix: str = Field(default='/api/v1', alias='API_PREFIX')

    database_url: str = Field(default='postgresql+asyncpg://postgres:postgres@localhost:5432/postgres', alias='DATABASE_URL')

    secret_key: str = Field(default='change-this-secret-key-with-at-least-32-characters', alias='SECRET_KEY')
    jwt_algorithm: str = Field(default='HS256', alias='JWT_ALGORITHM')
    access_token_expire_minutes: int = Field(default=120, alias='ACCESS_TOKEN_EXPIRE_MINUTES')
    refresh_token_expire_days: int = Field(default=30, alias='REFRESH_TOKEN_EXPIRE_DAYS')
    email_verification_expire_hours: int = Field(default=24, alias='EMAIL_VERIFICATION_EXPIRE_HOURS')
    password_reset_expire_minutes: int = Field(default=30, alias='PASSWORD_RESET_EXPIRE_MINUTES')
    require_email_verification: bool = Field(default=False, alias='REQUIRE_EMAIL_VERIFICATION')
    allow_login_when_unverified: bool = Field(default=True, alias='ALLOW_LOGIN_WHEN_UNVERIFIED')

    rate_limit_per_minute: int = Field(default=60, alias='RATE_LIMIT_PER_MINUTE')
    rate_limit_window_seconds: int = Field(default=60, alias='RATE_LIMIT_WINDOW_SECONDS')
    max_failed_login_attempts: int = Field(default=5, alias='MAX_FAILED_LOGIN_ATTEMPTS')
    failed_login_lock_minutes: int = Field(default=15, alias='FAILED_LOGIN_LOCK_MINUTES')

    redis_url: str = Field(default='redis://localhost:6379/0', alias='REDIS_URL')
    enable_redis_cache: bool = Field(default=False, alias='ENABLE_REDIS_CACHE')

    user_mood_service_base_url: str = Field(default='http://localhost:8004', alias='USER_MOOD_SERVICE_BASE_URL')
    enable_user_mood_bootstrap: bool = Field(default=False, alias='ENABLE_USER_MOOD_BOOTSTRAP')
    create_profile_via_db_fallback: bool = Field(default=True, alias='CREATE_PROFILE_VIA_DB_FALLBACK')

    gateway_base_url: str = Field(default='http://localhost:8000', alias='GATEWAY_BASE_URL')
    frontend_verify_url: str = Field(default='http://localhost:5173/verify-email', alias='FRONTEND_VERIFY_URL')
    frontend_reset_password_url: str = Field(default='http://localhost:5173/reset-password', alias='FRONTEND_RESET_PASSWORD_URL')

    mail_enabled: bool = Field(default=False, alias='MAIL_ENABLED')
    mail_from: str = Field(default='noreply@tdmu.local', alias='MAIL_FROM')
    smtp_host: str = Field(default='localhost', alias='SMTP_HOST')
    smtp_port: int = Field(default=1025, alias='SMTP_PORT')
    smtp_username: str | None = Field(default=None, alias='SMTP_USERNAME')
    smtp_password: str | None = Field(default=None, alias='SMTP_PASSWORD')
    smtp_use_tls: bool = Field(default=False, alias='SMTP_USE_TLS')

    admin_emails: List[str] | str = Field(default=['admin@tdmu.local'], alias='ADMIN_EMAILS')

    @field_validator('admin_emails', mode='before')
    @classmethod
    def parse_admin_emails(cls, value: List[str] | str) -> List[str]:
        if isinstance(value, str):
            return [item.strip().lower() for item in value.split(',') if item.strip()]
        return [item.lower() for item in value]


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    return Settings()
