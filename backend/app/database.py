"""
Database connection and configuration for MongoDB using Beanie ODM.
"""
from beanie import init_beanie
from motor.motor_asyncio import AsyncIOMotorClient
from app.config import settings
import logging

logger = logging.getLogger(__name__)

# Import all Document models for Beanie initialization
from app.models import User, Task, Label


class Database:
    """Database connection manager."""
    client: AsyncIOMotorClient = None


# Create a global database instance
db = Database()


async def connect_to_mongo():
    """Create database connection and initialize Beanie ODM."""
    try:
        # Create Motor client
        db.client = AsyncIOMotorClient(settings.mongodb_url)

        # Test the connection
        await db.client.admin.command('ping')
        logger.info(f"Successfully connected to MongoDB at {settings.mongodb_url}")
        logger.info(f"Using database: {settings.database_name}")

        # Initialize Beanie with the Document models
        await init_beanie(
            database=db.client[settings.database_name],
            document_models=[User, Task, Label]
        )
        logger.info("Beanie ODM initialized successfully")

    except Exception as e:
        logger.error(f"Failed to connect to MongoDB or initialize Beanie: {e}")
        raise


async def close_mongo_connection():
    """Close database connection."""
    if db.client:
        db.client.close()
        logger.info("Disconnected from MongoDB")
