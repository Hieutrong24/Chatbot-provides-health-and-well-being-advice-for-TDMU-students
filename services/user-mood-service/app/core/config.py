from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = 'User & Mood Service'
    app_env: str = 'development'
    app_host: str = '0.0.0.0'
    app_port: int = 8000
    database_url: str = 'postgresql+psycopg2://postgres:hiu123@localhost:5432/postgres'
    secret_key: str = 'change-me'
    access_token_expire_minutes: int = 60
    retention_days: int = 180

    model_config = SettingsConfigDict(env_file='.env', env_file_encoding='utf-8', extra='ignore')


settings = Settings()
