"""
Configuration settings for the ToDo application.
"""
from pydantic_settings import BaseSettings
from typing import List, Optional


class Settings(BaseSettings):
    """Application settings loaded from environment variables."""

    # MongoDB Configuration
    mongodb_url: str = "mongodb://localhost:27017"
    database_name: str = "todo_app"
    collection_name: str = "todos"

    # Application Configuration
    app_name: str = "ToDo API"
    app_version: str = "1.0.0"
    debug: bool = True
    host: str = "0.0.0.0"
    port: int = 8000

    # CORS Configuration
    cors_origins: List[str] = ["http://localhost:3000", "http://localhost:3001"]
    cors_allow_credentials: bool = True
    cors_allow_methods: List[str] = ["GET", "POST", "PUT", "DELETE", "OPTIONS", "PATCH"]
    cors_allow_headers: List[str] = ["*"]
    cors_max_age: int = 600  # Cache preflight requests for 10 minutes

    model_config = {
        "env_file": ".env",
        "case_sensitive": False
    }


# Create a global settings instance
settings = Settings()
