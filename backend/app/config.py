"""
Configuration settings for the ToDo application.
"""
from pydantic_settings import BaseSettings, SettingsConfigDict
from pydantic import BeforeValidator
from typing import List, Optional, Union, Annotated
import json
import os


def parse_cors_list(v: Union[str, List[str]]) -> List[str]:
    """Parse comma-separated strings or JSON arrays into lists."""
    if isinstance(v, str):
        # Try to parse as JSON first
        try:
            parsed = json.loads(v)
            if isinstance(parsed, list):
                return parsed
        except (json.JSONDecodeError, ValueError):
            pass
        # Fall back to comma-separated parsing
        return [item.strip() for item in v.split(",") if item.strip()]
    return v


# Type alias for CORS list fields
CORSList = Annotated[List[str], BeforeValidator(parse_cors_list)]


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
    cors_origins: CORSList = ["http://localhost:3000", "http://localhost:3001"]
    cors_allow_credentials: bool = True
    cors_allow_methods: CORSList = ["GET", "POST", "PUT", "DELETE", "OPTIONS", "PATCH"]
    cors_allow_headers: CORSList = ["*"]
    cors_max_age: int = 600  # Cache preflight requests for 10 minutes

    model_config = SettingsConfigDict(
        env_file=".env" if not os.environ.get("TESTING") else None,
        case_sensitive=False
    )


# Create a global settings instance
settings = Settings()
