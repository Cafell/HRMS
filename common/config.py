from pydantic import BaseSettings

class Settings(BaseSettings):
    database_url: str
    app_host: str = "0.0.0.0"
    app_port: int = 8000
    log_level: str = "INFO"
    secret_key: str = "change_this"
    smtp_host: str = None
    smtp_port: int = None
    smtp_user: str = None
    smtp_pass: str = None
    class Config:
        env_file = ".env"

settings = Settings()
