"""
Enums for the ToDo application.
"""
from enum import Enum


class Priority(str, Enum):
    """Task priority levels."""
    HIGH = "High"
    MEDIUM = "Medium"
    LOW = "Low"


class Status(str, Enum):
    """Task status levels."""
    INCOMPLETE = "incomplete"
    COMPLETE = "complete"

