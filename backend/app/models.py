"""
Pydantic models for the ToDo application.
"""
from pydantic import BaseModel, Field, ConfigDict
from typing import Optional, List
from datetime import datetime
from bson import ObjectId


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


class HealthCheck(BaseModel):
    """Health check response model."""
    status: str = "healthy"
    app_name: str
    version: str
    database: str = "connected"
