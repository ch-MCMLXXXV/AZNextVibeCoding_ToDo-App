"""
Main FastAPI application for the ToDo API.
"""
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager
import logging

from app.config import settings
from app.database import connect_to_mongo, close_mongo_connection
from app.models import HealthCheck
from app.routes import users, tasks, labels

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Application lifespan manager for startup and shutdown events."""
    # Startup
    logger.info("Starting up the ToDo API...")
    await connect_to_mongo()
    yield
    # Shutdown
    logger.info("Shutting down the ToDo API...")
    await close_mongo_connection()


# Create FastAPI application
app = FastAPI(
    title=settings.app_name,
    version=settings.app_version,
    description="A simple ToDo API built with FastAPI and MongoDB",
    lifespan=lifespan
)

# Add CORS middleware
# Using FastAPI's built-in CORSMiddleware - the best choice for FastAPI applications
# Configured via environment variables for security and flexibility
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=settings.cors_allow_credentials,
    allow_methods=settings.cors_allow_methods,
    allow_headers=settings.cors_allow_headers,
    max_age=settings.cors_max_age,
)

# Include API routers
app.include_router(users.router)
app.include_router(tasks.router)
app.include_router(labels.router)


@app.get("/", response_model=HealthCheck)
async def root():
    """Root endpoint with basic health check."""
    return HealthCheck(
        app_name=settings.app_name,
        version=settings.app_version
    )


@app.get("/health", response_model=HealthCheck)
async def health_check():
    """Health check endpoint."""
    try:
        # Test database connection using Beanie
        from app.database import db
        await db.client.admin.command("ping")

        return HealthCheck(
            app_name=settings.app_name,
            version=settings.app_version,
            database="connected"
        )
    except Exception as e:
        logger.error(f"Health check failed: {e}")
        return HealthCheck(
            app_name=settings.app_name,
            version=settings.app_version,
            database="disconnected",
            status="unhealthy"
        )


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "app.main:app",
        host=settings.host,
        port=settings.port,
        reload=settings.debug
    )
