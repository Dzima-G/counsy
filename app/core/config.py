from enum import StrEnum
from pathlib import Path

from pydantic import BaseModel, Field
from pydantic_settings import BaseSettings, SettingsConfigDict

DOTENV_PATH = Path(__file__).resolve().parent / ".env"

EMBEDDING_DIM: int = 1024
"""The number of numbers in a vector (depends on the embedding model used)"""

CHUNK_SIZE: int = 1000
"""Maximum chunk size"""

CHUNK_OVERLAP: int = 200
"""Character overlap between adjacent segments"""

SEARCH_TOP_K: int = 5
"""How many nearest chunks to retrieve for a query."""


class DBSettings(BaseModel):
    url: str = Field(
        default="postgresql+asyncpg://counsy:counsy@db:5432/con",
        description="DSN для соединения с PostgreSQL",
    )
    pool_size: int = Field(default=10, description="Connection pool size")
    max_overflow: int = Field(
        default=20,
        description="Maximum number of additional temporary database connections beyond the limit",
    )
    pool_timeout: int = Field(
        default=30,
        description="Connection timeout",
    )
    pool_recycle: int = Field(
        default=300,
        description="The time in seconds after which the database connection will be forcibly recreated",
    )
    pool_pre_ping: bool = Field(
        default=True,
        description="Check the connection before each use",
    )


class Environment(StrEnum):
    DEVELOP = "develop"
    PRODUCTION = "production"


class RedisSettings(BaseModel):
    url: str = Field(default="redis://redis:6379/0", description="Url for connecting to Redis")


class EmbeddingSettings(BaseModel):
    url: str = Field(default="http://embedder:80", description="Url for connecting container embedder")


class PromptLang(StrEnum):
    EN = "en"
    RU = "ru"


class LLMSettings(BaseModel):
    base_url: str = Field(default="http://host.docker.internal:11434", description="Base URL for LLM")
    model: str = Field(default="Qwen3-8B-Q4_K_M:latest", description="Model to use")
    prompt_lang: PromptLang = Field(default=PromptLang.RU, description="System prompt language")
    response_language: str = Field(default="Russian", description="Response language")


class Settings(BaseSettings):
    app_name: str = "Counsy"
    debug: bool = False
    environment: Environment = Environment.DEVELOP
    db: DBSettings = DBSettings()
    redis: RedisSettings = RedisSettings()
    embedder: EmbeddingSettings = EmbeddingSettings()
    llm: LLMSettings = LLMSettings()

    model_config = SettingsConfigDict(
        env_file=DOTENV_PATH,
        env_file_encoding="utf-8",
        extra="ignore",
        env_nested_delimiter="__",
    )


settings = Settings()
