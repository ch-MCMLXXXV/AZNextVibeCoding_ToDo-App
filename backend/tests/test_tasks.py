"""
Tests for Task API routes.
"""
import pytest
from httpx import AsyncClient
from datetime import date, timedelta


class TestTaskCRUD:
    """Test suite for task CRUD operations."""

    @pytest.mark.asyncio
    async def test_create_task(self, client: AsyncClient, test_user, test_label):
        """Test creating a new task."""
        task_data = {
            "user_id": str(test_user.id),
            "title": "New Task",
            "description": "Task description",
            "priority": "High",
            "deadline": str(date.today() + timedelta(days=7)),
            "status": "incomplete",
            "label_ids": [str(test_label.id)]
        }

        response = await client.post("/tasks/", json=task_data)

        assert response.status_code == 201
        data = response.json()
        assert data["title"] == task_data["title"]
        assert data["description"] == task_data["description"]
        assert "_id" in data

    @pytest.mark.asyncio
    async def test_update_task(self, client: AsyncClient, test_task):
        """Test updating a task."""
        new_title = "Updated Title"
        response = await client.put(
            f"/tasks/{test_task.id}",
            params={"title": new_title}
        )

        assert response.status_code == 200
        data = response.json()
        assert data["title"] == new_title

    @pytest.mark.asyncio
    async def test_delete_task(self, client: AsyncClient, test_task):
        """Test deleting a task."""
        task_id = str(test_task.id)
        response = await client.delete(f"/tasks/{task_id}")

        assert response.status_code == 204

        # Verify task no longer exists
        verify_response = await client.get(f"/tasks/{task_id}")
        assert verify_response.status_code == 404
