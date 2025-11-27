"""
Configuration settings for IELTS Master LangChain
"""
from pydantic_settings import BaseSettings
from pydantic import model_validator
from typing import List, Any, Union


class Settings(BaseSettings):
    """Application settings"""

    # Application
    APP_NAME: str = "IELTS Master LangChain"
    APP_VERSION: str = "1.0.0"
    DEBUG: bool = True
    HOST: str = "0.0.0.0"
    PORT: int = 8000

    # CORS - 先定义为字符串，在 model_validator 中转换
    CORS_ORIGINS: Union[str, List[str]] = "http://localhost:3000,http://localhost:5173,http://127.0.0.1:3000,http://127.0.0.1:5173"

    @model_validator(mode='before')
    @classmethod
    def parse_cors_origins(cls, data: Any) -> Any:
        """解析CORS_ORIGINS，支持列表或逗号分隔的字符串"""
        if isinstance(data, dict) and 'CORS_ORIGINS' in data:
            cors_value = data['CORS_ORIGINS']
            if isinstance(cors_value, str):
                # 如果是字符串，按逗号分割并去除空格
                data['CORS_ORIGINS'] = [origin.strip() for origin in cors_value.split(',') if origin.strip()]
        return data

    @model_validator(mode='after')
    def ensure_cors_list(self) -> 'Settings':
        """确保 CORS_ORIGINS 是列表类型"""
        if isinstance(self.CORS_ORIGINS, str):
            self.CORS_ORIGINS = [origin.strip() for origin in self.CORS_ORIGINS.split(',') if origin.strip()]
        return self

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
