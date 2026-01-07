"""
Application configuration settings
"""
from typing import List
from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    """
    Application settings
    """
    # Project Info
    PROJECT_NAME: str = "API Core"
    VERSION: str = "1.0.0"
    DESCRIPTION: str = "A well-structured Python API with FastAPI and Swagger"
    
    # API Configuration
    API_V1_PREFIX: str = "/api/v1"
    
    # CORS
    ALLOWED_ORIGINS: List[str] = [
        "http://localhost:3000",
        "http://localhost:8000",
        "http://localhost:8080"
    ]
    
    # Database Configuration (MySQL)
    DATABASE_URL: str = "mysql+pymysql://root:password@localhost:3306/api_core_db"
    DEBUG: bool = False
    
    # Security
    SECRET_KEY: str = "your-secret-key-here-change-in-production"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30
    
    class Config:
        env_file = ".env"
        case_sensitive = True


settings = Settings()
