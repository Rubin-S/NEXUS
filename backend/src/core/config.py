"""
Core configuration module using Pydantic BaseSettings.
All environment variables are validated on startup.
"""

from functools import lru_cache
from typing import Optional
from pydantic import Field, field_validator
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """Application settings with validation."""
    
    # API Configuration
    API_VERSION: str = "v1"
    API_PREFIX: str = f"/api/{API_VERSION}"
    PROJECT_NAME: str = "NEXUS Email OS"
    DEBUG: bool = Field(default=False, env="DEBUG")
    
    # Server Configuration
    HOST: str = Field(default="localhost", env="HOST")
    PORT: int = Field(default=8000, env="PORT")
    BACKEND_CORS_ORIGINS: list[str] = Field(
        default=["http://localhost:3000"],
        env="BACKEND_CORS_ORIGINS"
    )
    
    # Gmail API Configuration
    GMAIL_CREDENTIALS_FILE: str = Field(
        default="credentials.json",
        env="GMAIL_CREDENTIALS_FILE"
    )
    GMAIL_TOKEN_FILE: str = Field(
        default="token.json",
        env="GMAIL_TOKEN_FILE"
    )
    GMAIL_SCOPES: list[str] = Field(
        default=["https://www.googleapis.com/auth/gmail.modify"],
        env="GMAIL_SCOPES"
    )
    
    # Ollama AI Configuration
    OLLAMA_BASE_URL: str = Field(
        default="http://localhost:11434",
        env="OLLAMA_BASE_URL"
    )
    OLLAMA_MODEL: str = Field(
        default="llama3.1:8b",
        env="OLLAMA_MODEL"
    )
    OLLAMA_TIMEOUT: int = Field(default=30, env="OLLAMA_TIMEOUT")
    
    # Logging Configuration
    LOG_LEVEL: str = Field(default="INFO", env="LOG_LEVEL")
    LOG_FORMAT: str = "json"  # json or text
    
    # Security
    SECRET_KEY: Optional[str] = Field(default=None, env="SECRET_KEY")
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24 * 7  # 7 days
    
    # Rate Limiting
    RATE_LIMIT_PER_MINUTE: int = Field(default=60, env="RATE_LIMIT_PER_MINUTE")
    
    # Database (Future)
    DATABASE_URL: Optional[str] = Field(default=None, env="DATABASE_URL")
    
    @field_validator("BACKEND_CORS_ORIGINS", mode="before")
    @classmethod
    def parse_cors_origins(cls, v):
        """Parse CORS origins from comma-separated string or list."""
        if isinstance(v, str):
            return [origin.strip() for origin in v.split(",")]
        return v
    
    @field_validator("LOG_LEVEL")
    @classmethod
    def validate_log_level(cls, v):
        """Validate log level."""
        valid_levels = ["DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"]
        if v.upper() not in valid_levels:
            raise ValueError(f"LOG_LEVEL must be one of {valid_levels}")
        return v.upper()
    
    model_config = {
        "env_file": ".env",
        "case_sensitive": True,
        "extra": "ignore"
    }


@lru_cache()
def get_settings() -> Settings:
    """
    Get cached settings instance.
    Uses lru_cache to avoid reading .env file multiple times.
    """
    return Settings()


# Global settings instance
settings = get_settings()
