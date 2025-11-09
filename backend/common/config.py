"""Common configuration across all services"""
import os
from typing import Optional

class Settings:
    """Application settings from environment variables"""
    
    # Database
    DATABASE_URL: str = os.getenv(
        "POSTGRES_URL",
        "postgresql://postgres:postgres@localhost:5432/swastha"
    )
    
    # Redis
    REDIS_URL: str = os.getenv("REDIS_URL", "redis://localhost:6379")
    
    # JWT
    JWT_SECRET: str = os.getenv("JWT_SECRET", "")  # removed default secret, must be set via env
    JWT_ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    REFRESH_TOKEN_EXPIRE_DAYS: int = 7
    
    # Google Generative AI
    GOOGLE_API_KEY: str = os.getenv("GOOGLE_API_KEY", "")  # removed default, must be set via env
    GEMINI_API_KEY: str = os.getenv("GEMINI_API_KEY", "")  # removed default, must be set via env
    
    # Services
    AUTH_SERVICE_URL: str = os.getenv("AUTH_SERVICE_URL", "http://localhost:8001")
    AI_SERVICE_URL: str = os.getenv("AI_SERVICE_URL", "http://localhost:8002")
    APPOINTMENT_SERVICE_URL: str = os.getenv("APPOINTMENT_SERVICE_URL", "http://localhost:8003")
    CONSULTATION_SERVICE_URL: str = os.getenv("CONSULTATION_SERVICE_URL", "http://localhost:3001")
    NOTIFICATION_SERVICE_URL: str = os.getenv("NOTIFICATION_SERVICE_URL", "http://localhost:3002")
    
    # External APIs
    TWILIO_ACCOUNT_SID: str = os.getenv("TWILIO_ACCOUNT_SID", "")  # removed default
    TWILIO_AUTH_TOKEN: str = os.getenv("TWILIO_AUTH_TOKEN", "")  # removed default
    TWILIO_FROM: str = os.getenv("TWILIO_FROM", "")  # removed default
    SENDGRID_API_KEY: str = os.getenv("SENDGRID_API_KEY", "")  # removed default
    
    # Environment
    ENV: str = os.getenv("NODE_ENV", "development")
    DEBUG: bool = ENV == "development"

settings = Settings()
