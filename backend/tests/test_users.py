"""
Tests for User API routes.
"""
import pytest
from httpx import AsyncClient


class TestUserCRUD:
    """Test suite for user CRUD operations."""

    @pytest.mark.asyncio
    async def test_create_user(self, client: AsyncClient, test_db):
        """Test creating a new user."""
        user_data = {
            "email": "newuser@example.com",
            "name": "New User",
            "password_hash": "hashed_password"
        }

        response = await client.post("/users/", json=user_data)

        assert response.status_code == 201
        data = response.json()
        assert data["email"] == user_data["email"]
        assert data["name"] == user_data["name"]
        assert "_id" in data

    @pytest.mark.asyncio
    async def test_update_user(self, client: AsyncClient, test_user):
        """Test updating a user."""
        new_name = "Updated Name"
        response = await client.put(
            f"/users/{test_user.id}",
            params={"name": new_name}
        )

        assert response.status_code == 200
        data = response.json()
        assert data["name"] == new_name

    @pytest.mark.asyncio
    async def test_delete_user(self, client: AsyncClient, test_user):
        """Test deleting a user."""
        user_id = str(test_user.id)
        response = await client.delete(f"/users/{user_id}")

        assert response.status_code == 204

        # Verify user no longer exists
        verify_response = await client.get(f"/users/{user_id}")
        assert verify_response.status_code == 404
