"""
Central configuration module using Pydantic Settings.
All configuration values are loaded from environment variables.
"""
from pydantic_settings import BaseSettings
from typing import List
import os


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""
    
    # Application Settings
    APP_NAME: str = "Enterprise Knowledge Assistant"
    APP_ENV: str = "development"
    APP_HOST: str = "0.0.0.0"
    APP_PORT: int = 8000
    
    # Logging
    LOG_LEVEL: str = "INFO"
    
    # LLM Configuration
    OPENAI_API_KEY: str
    OPENAI_MODEL: str = "gpt-4o-mini"
    EMBEDDING_MODEL: str = "text-embedding-3-small"
    OPENAI_BASE_URL: str = "https://api.openai.com/v1"
    
    # RAG Configuration
    VECTOR_DB_PATH: str = "./storage/vectorstore"
    DATA_DIR: str = "./data/docs"
    CHUNK_SIZE: int = 1000
    CHUNK_OVERLAP: int = 200
    TOP_K_RESULTS: int = 3
    
    # Tool Configuration
    ENABLE_TOOL_CALCULATOR: bool = True
    ENABLE_TOOL_SYSTEM_STATUS: bool = True
    
    # API Configuration
    CORS_ORIGINS: str = "*"
    REQUEST_TIMEOUT: int = 120
    
    # LLM Parameters
    LLM_TEMPERATURE: float = 0.7
    LLM_MAX_TOKENS: int = 1000
    
    class Config:
        env_file = ".env"
        case_sensitive = True
    
    def get_cors_origins(self) -> List[str]:
        """Parse CORS origins from comma-separated string."""
        if self.CORS_ORIGINS == "*":
            return ["*"]
        return [origin.strip() for origin in self.CORS_ORIGINS.split(",")]


# Global settings instance
settings = Settings()


def validate_settings():
    """Validate that required settings are present."""
    if not settings.OPENAI_API_KEY:
        raise ValueError("OPENAI_API_KEY environment variable is required")
    
    # Create necessary directories
    os.makedirs(settings.VECTOR_DB_PATH, exist_ok=True)
    os.makedirs(settings.DATA_DIR, exist_ok=True)
    
    return True
