"""
API routes package for the ToDo application.

This package exports all route routers for easy importing.
"""
from app.routes import users, tasks, labels

__all__ = ["users", "tasks", "labels"]

