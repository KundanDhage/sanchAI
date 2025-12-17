"""
Configuration management for the application.
Centralizes all environment variables and settings.
"""

from pydantic_settings import BaseSettings
from functools import lru_cache


class Settings(BaseSettings):
    """Application settings with validation."""
    
    # API Configuration
    APP_NAME: str = "Weather Assistant API"
    APP_VERSION: str = "1.0.0"
    DEBUG: bool = True
    
    # LLM Configuration
    import os
    GROQ_API_KEY = os.getenv("GROQ_API_KEY")
    OPENROUTER_API_KEY: str = ""  # Optional: Can use OpenRouter instead
    LLM_MODEL: str = "llama-3.1-70b-versatile"
    LLM_TEMPERATURE: float = 0.7
    LLM_MAX_TOKENS: int = 1024
    
    # Weather API Configuration
    WEATHER_API_KEY: str = ""  # OpenWeatherMap API key if needed
    WEATHER_API_BASE_URL: str = "https://api.openweathermap.org/data/2.5"
    
    # CORS Settings
    ALLOWED_ORIGINS: list = ["http://localhost:3000", "http://localhost:5173"]
    
    # LangSmith Configuration (Optional)
    LANGCHAIN_TRACING_V2: bool = False
    LANGCHAIN_API_KEY: str = ""
    LANGCHAIN_PROJECT: str = "weather-assistant"
    
    class Config:
        env_file = ".env"
        case_sensitive = True


@lru_cache()
def get_settings() -> Settings:
    """
    Get cached settings instance.
    Using lru_cache ensures settings are loaded only once.
    """
    return Settings()