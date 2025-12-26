from pydantic_settings import BaseSettings
from typing import Optional


class Settings(BaseSettings):
    APP_NAME: str = "focus-tracker"
    APP_VERSION: str = "1.0.0"
    BUILD_TIME: str = "2025-12-26T00:00:00Z"

    DATABASE_URL: str
    REDIS_URL: str = "redis://redis:6379/0"

    JWT_SECRET: str
    JWT_ACCESS_EXPIRES_MIN: int = 30
    JWT_REFRESH_EXPIRES_DAYS: int = 14

    CORS_ORIGINS: str = "http://localhost:3000"
    RATE_LIMIT: str = "60/minute"

    # Google OAuth (optional)
    GOOGLE_CLIENT_ID: Optional[str] = None
    GOOGLE_CLIENT_SECRET: Optional[str] = None
    GOOGLE_REDIRECT_URI: Optional[str] = None

    # Firebase (optional)
    firebase_service_account_path: Optional[str] = None
    firebase_project_id: Optional[str] = None

    @property
    def database_url(self) -> str:
        return self.DATABASE_URL

    @property
    def redis_url(self) -> str:
        return self.REDIS_URL

    class Config:
        env_file = ".env"
        extra = "ignore"


settings = Settings()