"""
Configuration settings for IELTS Master LangChain
"""
from pydantic_settings import BaseSettings
from typing import List


class Settings(BaseSettings):
    """Application settings"""

    # Application
    APP_NAME: str = "IELTS Master LangChain"
    APP_VERSION: str = "1.0.0"
    DEBUG: bool = True
    HOST: str = "0.0.0.0"
    PORT: int = 8000

    # CORS
    CORS_ORIGINS: List[str] = [
        "http://localhost:3000",
        "http://localhost:5173",
        "http://127.0.0.1:3000",
        "http://127.0.0.1:5173"
    ]

    # DeepSeek API
    DEEPSEEK_API_KEY: str = ""
    DEEPSEEK_API_BASE: str = "https://api.deepseek.com/v1"

    # Backup Models (Optional)
    OPENAI_API_KEY: str = ""
    ANTHROPIC_API_KEY: str = ""

    # Vector Database
    CHROMA_PERSIST_DIR: str = "./data/chroma_db"
    EMBEDDING_MODEL: str = "sentence-transformers/all-MiniLM-L6-v2"

    # RAG Configuration
    CHUNK_SIZE: int = 1000
    CHUNK_OVERLAP: int = 200
    TOP_K_RESULTS: int = 5

    # Directories
    DOCUMENTS_DIR: str = "../data/documents"
    UPLOAD_DIR: str = "./uploads"

    # Model Selection
    DEFAULT_MODEL: str = "deepseek-chat"
    TRANSLATION_MODEL: str = "deepseek-chat"
    QA_MODEL: str = "deepseek-chat"

    # Temperature Settings
    DEFAULT_TEMPERATURE: float = 0.7
    TRANSLATION_TEMPERATURE: float = 0.3
    CREATIVE_TEMPERATURE: float = 0.9

    # Logging
    LOG_LEVEL: str = "INFO"
    LOG_FILE: str = "./logs/app.log"

    # Security
    SECRET_KEY: str = "change-this-secret-key-in-production"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60

    # Web Scraping
    USER_AGENT: str = "Mozilla/5.0 (compatible; IELTSMasterBot/1.0)"
    REQUEST_TIMEOUT: int = 30
    MAX_RETRIES: int = 3

    # Daily Recommendation
    DAILY_RECOMMENDATION_TIME: str = "09:00"
    RECOMMENDATION_CACHE_HOURS: int = 24

    class Config:
        env_file = ".env"
        case_sensitive = True


settings = Settings()
