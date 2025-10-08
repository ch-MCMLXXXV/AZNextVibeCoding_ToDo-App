"""
Label models for the ToDo application.
"""
from beanie import Document
from pydantic import BaseModel, Field, ConfigDict
from typing import Optional
from datetime import datetime

from app.models.base import PyObjectId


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

