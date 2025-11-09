from pydantic_settings import BaseSettings
from typing import Optional

class Settings(BaseSettings):
    # App Configuration
    app_name: str = "SwasthaAI"
    app_version: str = "1.0.0"
    debug: bool = False

    # Database Configuration
    database_url: str = os.getenv(
        "POSTGRES_URL",
        "postgresql://swasthaai:secure_password@localhost:5432/swasthaai_db"
    )
    
    # Redis Configuration
    redis_url: str = os.getenv("REDIS_URL", "redis://localhost:6379/0")
    
    # JWT Configuration
    secret_key: str = os.getenv("JWT_SECRET", "")  # removed hardcoded secret
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 30
    
    # Twilio Configuration (for SMS OTP)
    twilio_account_sid: Optional[str] = os.getenv("TWILIO_ACCOUNT_SID")  # removed default
    twilio_auth_token: Optional[str] = os.getenv("TWILIO_AUTH_TOKEN")  # removed default
    twilio_phone_number: Optional[str] = os.getenv("TWILIO_FROM")  # removed default
    
    # Email Configuration
    smtp_server: str = "smtp.gmail.com"
    smtp_port: int = 587
    smtp_user: Optional[str] = os.getenv("SMTP_USER")  # use env var
    smtp_password: Optional[str] = os.getenv("SMTP_PASSWORD")  # use env var
    
    # CORS Configuration
    cors_origins: list = ["http://localhost:3000", "http://localhost:3001"]
    
    # AI Model Configuration
    model_name: str = "biobert-base"
    model_confidence_threshold: float = 0.7
    
    class Config:
        env_file = ".env"
        case_sensitive = False

settings = Settings()
