from functools import lru_cache
from typing import List

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file='.env', env_file_encoding='utf-8', extra='ignore')

    app_name: str = Field(default='knowledge-rag-service', alias='APP_NAME')
    app_env: str = Field(default='development', alias='APP_ENV')
    app_debug: bool = Field(default=True, alias='APP_DEBUG')
    api_v1_prefix: str = Field(default='/api/v1', alias='API_V1_PREFIX')
    database_url: str = Field(default='postgresql+psycopg2://postgres:hiu123@localhost:5432/postgres', alias='DATABASE_URL')
    db_echo: bool = Field(default=False, alias='DB_ECHO')
    qdrant_url: str = Field(default='http://localhost:6333', alias='QDRANT_URL')
    qdrant_api_key: str | None = Field(default=None, alias='QDRANT_API_KEY')
    qdrant_collection_prefix: str = Field(default='rag_', alias='QDRANT_COLLECTION_PREFIX')
    vector_size: int = Field(default=16, alias='VECTOR_SIZE')
    default_top_k: int = Field(default=5, alias='DEFAULT_TOP_K')
    default_chunk_size: int = Field(default=500, alias='DEFAULT_CHUNK_SIZE')
    default_chunk_overlap: int = Field(default=50, alias='DEFAULT_CHUNK_OVERLAP')
    cors_origins: List[str] = Field(default_factory=lambda: ['*'], alias='CORS_ORIGINS')


@lru_cache
def get_settings() -> Settings:
    return Settings()
