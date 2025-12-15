from pydantic_settings import BaseSettings
from functools import lru_cache

class Settings(BaseSettings):
    google_api_key: str  = ""
    tavily_api_key: str  = ""

    environment: str = "development"
    backend_port: int = 8000
    frontend_url: str = "http://localhost:3000"

    model_name: str = "gemini-1.5-pro"
    temperature: float = 0.1
    max_tokens: int = 2000

    class Config:
        env_file = ".env"
        case_sensitive = False

@lru_cache()
def get_settings() -> Settings:
    return Settings()
