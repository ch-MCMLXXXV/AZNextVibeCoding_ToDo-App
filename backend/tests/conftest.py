"""
Shared fixtures and configuration for pytest tests.
"""
import pytest
import asyncio
import os
from typing import AsyncGenerator
from httpx import AsyncClient
from motor.motor_asyncio import AsyncIOMotorClient
from beanie import init_beanie

# Set TESTING flag to skip .env file loading
os.environ["TESTING"] = "1"

# Set test environment variables before importing app
# This prevents the .env file from being loaded and allows us to control test configuration
# Use Atlas connection if available, otherwise fallback to localhost
os.environ["MONGODB_URL"] = os.environ.get("TEST_MONGODB_URL", "mongodb+srv://cjharris1985_db_user:H6mcwBfqQfluxiba@cluster0.tapltdd.mongodb.net/todo_app")
os.environ["DATABASE_NAME"] = "todo_test_db"
os.environ["APP_NAME"] = "ToDo API"
os.environ["APP_VERSION"] = "1.0.0"
os.environ["DEBUG"] = "True"
os.environ["HOST"] = "0.0.0.0"
os.environ["PORT"] = "8000"
# Don't set CORS list environment variables - let them use defaults from Settings class
# This avoids pydantic-settings parsing issues
os.environ["CORS_ALLOW_CREDENTIALS"] = "True"
os.environ["CORS_MAX_AGE"] = "600"

from app.main import app
from app.config import settings
from app.models import User, Task, Label
from app.database import db


# Configure test database
TEST_DATABASE_NAME = "todo_test_db"


@pytest.fixture(scope="session")
def event_loop():
    """Create an instance of the default event loop for the test session."""
    loop = asyncio.get_event_loop_policy().new_event_loop()
    yield loop
    loop.close()


@pytest.fixture(scope="function")
async def test_db():
    """
    Initialize test database connection.
    Creates a fresh database for each test function and cleans it up after.
    """
    # Create test database connection
    client = AsyncIOMotorClient(settings.mongodb_url)

    # Initialize Beanie with test database
    await init_beanie(
        database=client[TEST_DATABASE_NAME],
        document_models=[User, Task, Label]
    )

    # Set the test client in the global db instance
    db.client = client

    yield client

    # Clean up: drop test database after each test
    await client.drop_database(TEST_DATABASE_NAME)
    client.close()


@pytest.fixture(scope="function")
async def client(test_db) -> AsyncGenerator[AsyncClient, None]:
    """
    Create an async HTTP client for testing API endpoints.
    """
    async with AsyncClient(app=app, base_url="http://test") as ac:
        yield ac


@pytest.fixture(scope="function")
async def test_user(test_db) -> User:
    """
    Create a test user in the database.
    """
    user = User(
        email="test@example.com",
        name="Test User",
        password_hash="hashed_password_123"
    )
    await user.insert()
    return user


@pytest.fixture(scope="function")
async def test_user_2(test_db) -> User:
    """
    Create a second test user in the database.
    """
    user = User(
        email="test2@example.com",
        name="Test User 2",
        password_hash="hashed_password_456"
    )
    await user.insert()
    return user


@pytest.fixture(scope="function")
async def test_label(test_db, test_user) -> Label:
    """
    Create a test label in the database.
    """
    label = Label(
        user_id=test_user.id,
        name="Work",
        color="#FF5733"
    )
    await label.insert()
    return label


@pytest.fixture(scope="function")
async def test_task(test_db, test_user, test_label) -> Task:
    """
    Create a test task in the database.
    """
    from datetime import date, timedelta
    from app.models.enums import Priority, Status

    task = Task(
        user_id=test_user.id,
        title="Test Task",
        description="This is a test task",
        priority=Priority.HIGH,
        deadline=date.today() + timedelta(days=7),
        status=Status.INCOMPLETE,
        label_ids=[test_label.id]
    )
    await task.insert()
    return task


@pytest.fixture(scope="function")
async def multiple_tasks(test_db, test_user, test_label) -> list[Task]:
    """
    Create multiple test tasks with different properties.
    """
    from datetime import date, timedelta
    from app.models.enums import Priority, Status

    tasks = []

    # Task 1: High priority, incomplete, upcoming
    task1 = Task(
        user_id=test_user.id,
        title="Urgent Task",
        description="High priority task",
        priority=Priority.HIGH,
        deadline=date.today() + timedelta(days=3),
        status=Status.INCOMPLETE,
        label_ids=[test_label.id]
    )
    await task1.insert()
    tasks.append(task1)

    # Task 2: Medium priority, complete
    task2 = Task(
        user_id=test_user.id,
        title="Completed Task",
        description="Already done",
        priority=Priority.MEDIUM,
        deadline=date.today() + timedelta(days=5),
        status=Status.COMPLETE,
        label_ids=[]
    )
    await task2.insert()
    tasks.append(task2)

    # Task 3: Low priority, overdue
    task3 = Task(
        user_id=test_user.id,
        title="Overdue Task",
        description="Missed deadline",
        priority=Priority.LOW,
        deadline=date.today() - timedelta(days=2),
        status=Status.INCOMPLETE,
        label_ids=[test_label.id]
    )
    await task3.insert()
    tasks.append(task3)

    return tasks

