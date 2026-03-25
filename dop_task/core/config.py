from pydantic import AliasChoices, Field
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    db_host: str
    db_port: str
    db_user: str
    db_pass: str
    db_name: str

    secret_key: str

    s3_bucket: str
    s3_url: str = Field(validation_alias=AliasChoices("S3_URL", "S3_ENDPOINT_URL"))
    s3_access_key: str
    s3_secret_key: str
    s3_region: str

    model_config = SettingsConfigDict(
        env_file=(".env.local", ".env", ".env.docker"),
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )

settings = Settings()

DB_URL = f"postgresql+asyncpg://{settings.db_user}:{settings.db_pass}@{settings.db_host}:{settings.db_port}/{settings.db_name}"
