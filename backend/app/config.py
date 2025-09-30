"""
Configuration settings for the ToDo application.
"""
from pydantic_settings import BaseSettings
from typing import Optional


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

    model_config = {
        "env_file": ".env",
        "case_sensitive": False
    }


# Create a global settings instance
settings = Settings()
