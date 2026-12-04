"""
HSE Lightweight Configuration - Single EXE Bundle.
Uses SQLite embedded database (no PostgreSQL install needed).
"""

from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import Optional


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore"
    )

    # Application
    APP_NAME: str = "HSE Dashboard Lightweight"
    APP_VERSION: str = "2.0.0"
    DEBUG: bool = False
    SECRET_KEY: str = "hse-lightweight-secret-key-change-in-production"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60
    REFRESH_TOKEN_EXPIRE_DAYS: int = 7

    # Database - SQLite embedded (single file, no install needed)
    DATABASE_URL: str = "sqlite:///./hse_dashboard.db"
    DATABASE_ECHO: bool = False

    # CORS - allow local file and localhost
    CORS_ORIGINS: list[str] = [
        "http://localhost:8000",
        "http://127.0.0.1:8000",
        "null",
        "*",
    ]
    CORS_ALLOW_CREDENTIALS: bool = True

    # Dashboard
    DASHBOARD_REFRESH_INTERVAL_SECONDS: int = 60
    DEFAULT_SITE_ID: str = "SITE-A"

    # Logging
    LOG_LEVEL: str = "INFO"

    # Feature Flags
    ENABLE_PREDICTIVE_ANALYTICS: bool = False
    ENABLE_WEBSOCKET: bool = False
    ENABLE_CACHING: bool = False


settings = Settings()
