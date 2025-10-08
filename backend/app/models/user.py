"""
User models for the ToDo application.
"""
from beanie import Document
from pydantic import BaseModel, Field, ConfigDict, EmailStr
from datetime import datetime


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

