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
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Configure this properly for production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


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
        # Test database connection
        from app.database import get_database
        db = get_database()
        await db.command("ping")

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
