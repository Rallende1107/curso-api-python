from pydantic_settings import BaseSettings  # Spanish comment: configuración centralizada

class Settings(BaseSettings):
    database_url: str
    app_name: str = "FastAPI_Production"
    app_version: str = "11.11.25"
    log_level: str = "INFO"

    class Config:
        env_file = ".env"

settings = Settings()
