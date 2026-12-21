from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")
    app_name: str = "Mercado Libre México ERP"
    app_env: str = "development"
    database_url: str = "postgresql+psycopg://erp:erp_dev_only@db:5432/erp"
    jwt_secret: str = "development-only-change-before-deployment"
    jwt_algorithm: str = "HS256"
    access_token_minutes: int = 30
    default_currency: str = "MXN"


settings = Settings()
