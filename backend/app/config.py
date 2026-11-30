from pydantic_settings import BaseSettings
from typing import List
import os

class Settings(BaseSettings):
    ENVIRONMENT: str = "development"
    PORT: int = 8000
    HOST: str = "0.0.0.0"
    CORS_ORIGINS: List[str] = ["http://localhost:3000", "http://127.0.0.1:3000"]
    
    # DB & Redis
    DATABASE_URL: str = "postgresql+asyncpg://postgres:postgres@localhost:5432/repomind"
    REDIS_URL: str = "redis://localhost:6379/0"
    
    # Integrations & API Keys
    GITHUB_TOKEN: str = ""
    GEMINI_API_KEY: str = ""
    OPENAI_API_KEY: str = ""
    
    # Model preferences
    FAST_MODEL: str = "gemini-1.5-flash"
    REASONING_MODEL: str = "gemini-1.5-pro"
    
    # Pipeline constraints
    MAX_REPO_SIZE_MB: int = 150
    MAX_FILE_COUNT: int = 3000
    TEMP_CLONE_DIR: str = os.path.join(os.path.dirname(__file__), "..", "..", "temp_repos")

    class Config:
        env_file = ".env"
        extra = "ignore"

settings = Settings()
