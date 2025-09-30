#!/usr/bin/env python3
"""
Run script for the ToDo API.
This script starts the FastAPI application with proper configuration.
"""

import uvicorn
from app.config import settings

if __name__ == "__main__":
    uvicorn.run(
        "app.main:app",
        host=settings.host,
        port=settings.port,
        reload=settings.debug,
        log_level="info"
    )
