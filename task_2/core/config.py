from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    db_url: str
    secret_key: str

    model_config = SettingsConfigDict(env_file=".env", env_prefix="TASK1_")


settings = Settings()

DB_URL = settings.db_url
