"""
Health check model for the ToDo application.
"""
from pydantic import BaseModel


class HealthCheck(BaseModel):
    """Health check response model."""
    status: str = "healthy"
    app_name: str
    version: str
    database: str = "connected"

