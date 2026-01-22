"""
Configuration settings for the Halal Investment Platform backend.
Loads environment variables and provides centralized configuration management.
"""

from pydantic_settings import BaseSettings
from typing import List
import os


class Settings(BaseSettings):
    """
    Application settings loaded from environment variables.
    Uses pydantic for validation and type safety.
    """
    
    # Application Metadata
    APP_NAME: str = "Halal Investment Platform"
    VERSION: str = "1.0.0"
    DEBUG: bool = False
    
    # Database Configuration
    DATABASE_URL: str
    
    # JWT Authentication Configuration
    JWT_SECRET_KEY: str
    JWT_ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    
    # CORS Configuration
    CORS_ORIGINS: List[str] = [
        "http://localhost:3000",
        "http://127.0.0.1:3000",
        "http://localhost",
        "http://127.0.0.1:8000",
    ]
    
    # Firebase Configuration
    FIREBASE_CREDENTIALS_PATH: str = "./firebase-credentials.json"
    
    # Platform Business Rules
    PLATFORM_FUNDING_PERCENTAGE: float = 20.0  # Platform contributes 20% of funding
    PLATFORM_PROFIT_PERCENTAGE: float = 20.0   # Platform earns 20% of profits
    
    class Config:
        """Pydantic configuration"""
        env_file = ".env"
        case_sensitive = True


# Global settings instance
settings = Settings()


def get_settings() -> Settings:
    """
    Dependency function to get settings instance.
    Can be used with FastAPI's dependency injection.
    
    Returns:
        Settings: Application settings instance
    """
    return settings
