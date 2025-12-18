"""
Application configuration and settings
All credentials must be loaded from .env file
"""
from pydantic_settings import BaseSettings
from typing import Optional
from urllib.parse import quote_plus
import os


class Settings(BaseSettings):
    """Application settings loaded from environment variables"""
    
    # Application
    APP_NAME: str = "SpendWise API"
    APP_VERSION: str = "1.0.0"
    DEBUG: bool = False
    
    # Database Configuration
    # Option 1: Full DATABASE_URL (preferred - set this OR use individual credentials below)
    DATABASE_URL: Optional[str] = None
    
    # Option 2: Individual database credentials (alternative - used if DATABASE_URL not set)
    # These are required ONLY if DATABASE_URL is not provided
    DB_HOST: Optional[str] = None
    DB_PORT: int = 5432
    DB_USER: Optional[str] = None
    DB_PASSWORD: Optional[str] = None
    DB_NAME: Optional[str] = None
    DB_DRIVER: str = "postgresql"  # postgresql or postgresql+psycopg2
    
    @property
    def database_url(self) -> str:
        """
        Get database URL from environment.
        Uses DATABASE_URL if provided, otherwise constructs from individual credentials.
        """
        if self.DATABASE_URL:
            return self.DATABASE_URL
        
        # Validate that all individual credentials are provided
        if not all([self.DB_HOST, self.DB_USER, self.DB_PASSWORD, self.DB_NAME]):
            raise ValueError(
                "Database configuration incomplete. "
                "Either provide DATABASE_URL or all of: DB_HOST, DB_USER, DB_PASSWORD, DB_NAME"
            )
        
        # Construct DATABASE_URL from individual credentials
        password = quote_plus(self.DB_PASSWORD)
        return f"{self.DB_DRIVER}://{self.DB_USER}:{password}@{self.DB_HOST}:{self.DB_PORT}/{self.DB_NAME}"
    
    # Security - All credentials from .env
    SECRET_KEY: str  # Required - must be set in .env
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60
    
    # CORS
    CORS_ORIGINS: list[str] = ["*"]
    
    # AI Integration (for future use)
    AI_API_KEY: Optional[str] = None
    AI_MODEL: Optional[str] = None
    AI_ENABLED: bool = False
    
    class Config:
        env_file = ".env"
        case_sensitive = True


# Validate that required credentials are present
def validate_settings():
    """Validate that all required credentials are loaded from .env"""
    # Check if .env file exists
    if not os.path.exists(".env"):
        print("⚠️  Warning: .env file not found. Make sure to create it with required credentials.")
        print("   You can copy .env.example to .env and update the values.")
    
    try:
        settings = Settings()
        
        # Check SECRET_KEY
        if not settings.SECRET_KEY or settings.SECRET_KEY.strip() == "":
            raise ValueError("SECRET_KEY is required in .env file and cannot be empty")
        
        # Check database configuration
        if not settings.DATABASE_URL:
            missing = []
            if not settings.DB_HOST or settings.DB_HOST.strip() == "":
                missing.append("DB_HOST")
            if not settings.DB_USER or settings.DB_USER.strip() == "":
                missing.append("DB_USER")
            if not settings.DB_PASSWORD or settings.DB_PASSWORD.strip() == "":
                missing.append("DB_PASSWORD")
            if not settings.DB_NAME or settings.DB_NAME.strip() == "":
                missing.append("DB_NAME")
            
            if missing:
                raise ValueError(
                    f"Database credentials incomplete. Missing in .env: {', '.join(missing)}\n"
                    "Provide either DATABASE_URL or all of: DB_HOST, DB_USER, DB_PASSWORD, DB_NAME"
                )
        
        return settings
    except ValueError as e:
        raise ValueError(f"Configuration error: {str(e)}\nPlease check your .env file.")
    except Exception as e:
        raise ValueError(f"Failed to load configuration: {str(e)}\nPlease check your .env file.")


settings = validate_settings()

