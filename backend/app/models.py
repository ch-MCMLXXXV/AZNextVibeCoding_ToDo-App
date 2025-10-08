"""
Pydantic models for the ToDo application using Beanie ODM.
"""
from beanie import Document
from pydantic import BaseModel, Field, ConfigDict, EmailStr
from typing import Optional, List
from datetime import datetime, date
from bson import ObjectId
from enum import Enum


class PyObjectId(ObjectId):
    """Custom ObjectId type for Pydantic."""

    @classmethod
    def __get_pydantic_core_schema__(cls, _source_type, _handler):
        from pydantic_core import core_schema
        return core_schema.no_info_plain_validator_function(cls.validate)

    @classmethod
    def validate(cls, v):
        if not ObjectId.is_valid(v):
            raise ValueError("Invalid ObjectId")
        return ObjectId(v)

    @classmethod
    def __get_pydantic_json_schema__(cls, _field_schema):
        return {"type": "string"}


class Priority(str, Enum):
    """Task priority levels."""
    HIGH = "High"
    MEDIUM = "Medium"
    LOW = "Low"


class Status(str, Enum):
    """Task status levels."""
    INCOMPLETE = "incomplete"
    COMPLETE = "complete"


class User(Document):
    """Complete User model with all fields.

    Beanie automatically manages the _id field and indexes.
    """
    email: EmailStr = Field(..., description="User's email address")
    name: str = Field(..., min_length=1, max_length=100, description="User's full name")
    password_hash: str = Field(..., description="Hashed password")
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

    def update_fields(self, **kwargs):
        """Update user fields and set updated_at timestamp."""
        for field, value in kwargs.items():
            if hasattr(self, field) and value is not None:
                setattr(self, field, value)
        self.updated_at = datetime.utcnow()
        return self

    class Settings:
        name = "users"
        indexes = [
            "email",  # Unique index on email
        ]

    class Config:
        json_schema_extra = {
            "example": {
                "email": "user@example.com",
                "name": "John Doe",
                "password_hash": "hashed_password_here"
            }
        }


class UserResponse(BaseModel):
    """User model for API responses (excludes password_hash)."""
    id: str = Field(alias="_id")
    email: EmailStr
    name: str
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(
        populate_by_name=True,
        json_schema_extra={
            "example": {
                "id": "507f1f77bcf86cd799439011",
                "email": "user@example.com",
                "name": "John Doe",
                "created_at": "2024-01-01T00:00:00",
                "updated_at": "2024-01-01T00:00:00"
            }
        }
    )


class Task(Document):
    """Task model with all fields.

    Beanie automatically manages indexes and the _id field.
    """
    user_id: PyObjectId = Field(..., description="ID of the user who owns this task")
    title: str = Field(..., min_length=1, max_length=200, description="Title of the task")
    description: Optional[str] = Field(None, max_length=1000, description="Description of the task")
    priority: Priority = Field(Priority.MEDIUM, description="Priority level of the task")
    deadline: date = Field(..., description="Deadline date for the task")
    status: Status = Field(Status.INCOMPLETE, description="Current status of the task")
    label_ids: List[PyObjectId] = Field(default_factory=list, description="Array of label IDs associated with the task")
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

    def update_fields(self, **kwargs):
        """Update task fields and set updated_at timestamp."""
        for field, value in kwargs.items():
            if hasattr(self, field) and value is not None:
                setattr(self, field, value)
        self.updated_at = datetime.utcnow()
        return self

    class Settings:
        name = "tasks"
        indexes = [
            [("user_id", 1), ("status", 1)],
            [("user_id", 1), ("deadline", 1)],
            [("user_id", 1), ("priority", 1)],
            [("user_id", 1), ("label_ids", 1)],
            [("user_id", 1), ("status", 1), ("deadline", 1)],
        ]

    class Config:
        json_schema_extra = {
            "example": {
                "user_id": "507f1f77bcf86cd799439011",
                "title": "Complete project documentation",
                "description": "Write comprehensive documentation for the API",
                "priority": "High",
                "deadline": "2024-01-15",
                "status": "incomplete",
                "label_ids": ["507f1f77bcf86cd799439012", "507f1f77bcf86cd799439013"]
            }
        }


class TaskResponse(BaseModel):
    """Task model for API responses."""
    id: str = Field(alias="_id")
    user_id: str
    title: str
    description: Optional[str]
    priority: Priority
    deadline: date
    status: Status
    label_ids: List[str]
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(
        populate_by_name=True,
        json_schema_extra={
            "example": {
                "id": "507f1f77bcf86cd799439011",
                "user_id": "507f1f77bcf86cd799439010",
                "title": "Complete project documentation",
                "description": "Write comprehensive documentation for the API",
                "priority": "High",
                "deadline": "2024-01-15",
                "status": "incomplete",
                "label_ids": ["507f1f77bcf86cd799439012"],
                "created_at": "2024-01-01T00:00:00",
                "updated_at": "2024-01-01T00:00:00"
            }
        }
    )


class Label(Document):
    """Label model with all fields.

    Beanie automatically manages indexes and the _id field.
    """
    user_id: PyObjectId = Field(..., description="ID of the user who owns this label")
    name: str = Field(..., min_length=1, max_length=50, description="Name of the label (unique per user, case-insensitive)")
    color: Optional[str] = Field(None, max_length=7, pattern="^#[0-9A-Fa-f]{6}$", description="Hex color code for the label (e.g., #FF5733)")
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

    def update_fields(self, **kwargs):
        """Update label fields and set updated_at timestamp."""
        for field, value in kwargs.items():
            if hasattr(self, field) and value is not None:
                setattr(self, field, value)
        self.updated_at = datetime.utcnow()
        return self

    @property
    def normalized_name(self) -> str:
        """Get normalized name for case-insensitive uniqueness."""
        return self.name.lower().strip()

    @classmethod
    async def validate_name_uniqueness(cls, name: str, user_id: PyObjectId, exclude_id: Optional[PyObjectId] = None) -> bool:
        """Validate that the label name is unique for the user (case-insensitive)."""
        normalized = name.lower().strip()
        query = {"user_id": user_id, "name": {"$regex": f"^{normalized}$", "$options": "i"}}
        if exclude_id:
            query["_id"] = {"$ne": exclude_id}
        existing = await cls.find_one(query)
        return existing is None

    class Settings:
        name = "labels"
        indexes = [
            [("user_id", 1), ("name", 1)],  # Compound index for uniqueness per user
        ]

    class Config:
        json_schema_extra = {
            "example": {
                "user_id": "507f1f77bcf86cd799439011",
                "name": "Work",
                "color": "#FF5733"
            }
        }


class LabelResponse(BaseModel):
    """Label model for API responses."""
    id: str = Field(alias="_id")
    user_id: str
    name: str
    color: Optional[str]
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(
        populate_by_name=True,
        json_schema_extra={
            "example": {
                "id": "507f1f77bcf86cd799439011",
                "user_id": "507f1f77bcf86cd799439010",
                "name": "Work",
                "color": "#FF5733",
                "created_at": "2024-01-01T00:00:00",
                "updated_at": "2024-01-01T00:00:00"
            }
        }
    )


class HealthCheck(BaseModel):
    """Health check response model."""
    status: str = "healthy"
    app_name: str
    version: str
    database: str = "connected"
