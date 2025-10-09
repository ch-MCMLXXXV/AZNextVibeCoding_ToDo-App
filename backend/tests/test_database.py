"""
Tests for database connection.
"""
import pytest
from motor.motor_asyncio import AsyncIOMotorClient


class TestDatabaseConnection:
    """Test suite for database connection functionality."""

    @pytest.mark.asyncio
    async def test_mongodb_connection(self, test_db):
        """Test that MongoDB connection is established successfully."""
        # Test the connection with a ping command
        result = await test_db.admin.command("ping")
        assert result["ok"] == 1.0
