from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    database_url: str = "postgresql://notify_user:notify_pass@localhost:5432/notify"
    redis_url: str = "redis://localhost:6379"
    smtp_host: str = "smtp.gmail.com"
    smtp_port: int = 587
    smtp_user: Optional[str] = None
    smtp_password: Optional[str] = None
    smtp_use_tls: bool = True
    twilio_account_sid: Optional[str] = None
    twilio_auth_token: Optional[str] = None
    twilio_phone_number: Optional[str] = None
    telegram_bot_token: Optional[str] = None
    app_name: str = "Notification Service"
    debug: bool = False
    class Config:
        env_file = ".env"
        case_sensitive = False


settings = Settings() 