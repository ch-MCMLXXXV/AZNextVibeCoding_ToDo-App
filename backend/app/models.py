"""
Pydantic models for the ToDo application.
"""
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


class ToDoBase(BaseModel):
    """Base ToDo model with common fields."""
    title: str = Field(..., min_length=1, max_length=200, description="Title of the todo item")
    description: Optional[str] = Field(None, max_length=1000, description="Description of the todo item")
    completed: bool = Field(False, description="Whether the todo item is completed")
    priority: str = Field("medium", pattern="^(low|medium|high)$", description="Priority level of the todo item")
    tags: List[str] = Field(default_factory=list, description="Tags associated with the todo item")


class ToDoCreate(ToDoBase):
    """Model for creating a new ToDo item."""
    pass


class ToDoUpdate(BaseModel):
    """Model for updating a ToDo item."""
    title: Optional[str] = Field(None, min_length=1, max_length=200)
    description: Optional[str] = Field(None, max_length=1000)
    completed: Optional[bool] = None
    priority: Optional[str] = Field(None, pattern="^(low|medium|high)$")
    tags: Optional[List[str]] = None


class ToDo(ToDoBase):
    """Complete ToDo model with all fields."""
    id: PyObjectId = Field(default_factory=PyObjectId, alias="_id")
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

    model_config = ConfigDict(
        populate_by_name=True,
        arbitrary_types_allowed=True,
        json_encoders={ObjectId: str},
        json_schema_extra={
            "example": {
                "title": "Complete project documentation",
                "description": "Write comprehensive documentation for the ToDo API",
                "completed": False,
                "priority": "high",
                "tags": ["documentation", "api", "project"]
            }
        }
    )


class ToDoResponse(ToDo):
    """ToDo model for API responses."""
    pass


class User(BaseModel):
    """Complete User model with all fields.

    Note: Email field should have a unique index in the database.
    Create index with: db.users.create_index("email", unique=True)
    """
    id: PyObjectId = Field(default_factory=PyObjectId, alias="_id")
    email: EmailStr = Field(..., description="User's email address")
    name: str = Field(..., min_length=1, max_length=100, description="User's full name")
    password_hash: str = Field(..., description="Hashed password")
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

    model_config = ConfigDict(
        populate_by_name=True,
        arbitrary_types_allowed=True,
        json_encoders={ObjectId: str},
        json_schema_extra={
            "example": {
                "email": "user@example.com",
                "name": "John Doe",
                "password_hash": "hashed_password_here"
            }
        }
    )

    def update_fields(self, **kwargs):
        """Update user fields and set updated_at timestamp."""
        for field, value in kwargs.items():
            if hasattr(self, field) and value is not None:
                setattr(self, field, value)
        self.updated_at = datetime.utcnow()
        return self


class UserResponse(User):
    """User model for API responses (excludes password_hash)."""
    password_hash: str = Field(exclude=True)


class Task(BaseModel):
    """Task model with all fields.

    Required database indexes:
    - db.tasks.create_index([("user_id", 1), ("status", 1)])
    - db.tasks.create_index([("user_id", 1), ("deadline", 1)])
    - db.tasks.create_index([("user_id", 1), ("priority", 1)])
    - db.tasks.create_index([("user_id", 1), ("label_ids", 1)])  # multikey
    - db.tasks.create_index([("user_id", 1), ("status", 1), ("deadline", 1)])  # compound for listing
    """
    id: PyObjectId = Field(default_factory=PyObjectId, alias="_id")
    user_id: PyObjectId = Field(..., description="ID of the user who owns this task")
    title: str = Field(..., min_length=1, max_length=200, description="Title of the task")
    description: Optional[str] = Field(None, max_length=1000, description="Description of the task")
    priority: Priority = Field(Priority.MEDIUM, description="Priority level of the task")
    deadline: date = Field(..., description="Deadline date for the task")
    status: Status = Field(Status.INCOMPLETE, description="Current status of the task")
    label_ids: List[PyObjectId] = Field(default_factory=list, description="Array of label IDs associated with the task")
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

    model_config = ConfigDict(
        populate_by_name=True,
        arbitrary_types_allowed=True,
        json_encoders={ObjectId: str},
        json_schema_extra={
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
    )

    def update_fields(self, **kwargs):
        """Update task fields and set updated_at timestamp."""
        for field, value in kwargs.items():
            if hasattr(self, field) and value is not None:
                setattr(self, field, value)
        self.updated_at = datetime.utcnow()
        return self


class TaskResponse(Task):
    """Task model for API responses."""
    pass


class Label(BaseModel):
    """Label model with all fields.

    Required database indexes:
    - db.labels.create_index([("user_id", 1), ("normalized_name", 1)], unique=True)
    """
    id: PyObjectId = Field(default_factory=PyObjectId, alias="_id")
    user_id: PyObjectId = Field(..., description="ID of the user who owns this label")
    name: str = Field(..., min_length=1, max_length=50, description="Name of the label (unique per user, case-insensitive)")
    color: Optional[str] = Field(None, max_length=7, pattern="^#[0-9A-Fa-f]{6}$", description="Hex color code for the label (e.g., #FF5733)")
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

    model_config = ConfigDict(
        populate_by_name=True,
        arbitrary_types_allowed=True,
        json_encoders={ObjectId: str},
        json_schema_extra={
            "example": {
                "user_id": "507f1f77bcf86cd799439011",
                "name": "Work",
                "color": "#FF5733"
            }
        }
    )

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
    def validate_name_uniqueness(cls, name: str, user_id: PyObjectId, exclude_id: Optional[PyObjectId] = None) -> bool:
        """Validate that the label name is unique for the user (case-insensitive)."""
        # This would typically be implemented in the database layer
        # For now, we'll just return True as a placeholder
        return True


class LabelResponse(Label):
    """Label model for API responses."""
    pass


class HealthCheck(BaseModel):
    """Health check response model."""
    status: str = "healthy"
    app_name: str
    version: str
    database: str = "connected"
