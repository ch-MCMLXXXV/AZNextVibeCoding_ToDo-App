"""
Task models for the ToDo application.
"""
from beanie import Document
from pydantic import BaseModel, Field, ConfigDict
from typing import Optional, List
from datetime import datetime, date

from app.models.base import PyObjectId
from app.models.enums import Priority, Status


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

