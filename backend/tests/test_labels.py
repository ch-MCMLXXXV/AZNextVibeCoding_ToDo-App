"""
Tests for Label API routes.
"""
import pytest
from httpx import AsyncClient


class TestLabelCRUD:
    """Test suite for label CRUD operations."""

    @pytest.mark.asyncio
    async def test_create_label(self, client: AsyncClient, test_user):
        """Test creating a new label."""
        label_data = {
            "user_id": str(test_user.id),
            "name": "Personal",
            "color": "#FF5733"
        }

        response = await client.post("/labels/", json=label_data)

        assert response.status_code == 201
        data = response.json()
        assert data["name"] == label_data["name"]
        assert data["color"] == label_data["color"]
        assert "_id" in data

    @pytest.mark.asyncio
    async def test_update_label(self, client: AsyncClient, test_label):
        """Test updating a label."""
        new_name = "UpdatedLabel"
        response = await client.put(
            f"/labels/{test_label.id}",
            params={"name": new_name}
        )

        assert response.status_code == 200
        data = response.json()
        assert data["name"] == new_name

    @pytest.mark.asyncio
    async def test_delete_label(self, client: AsyncClient, test_label):
        """Test deleting a label."""
        label_id = str(test_label.id)
        response = await client.delete(f"/labels/{label_id}")

        assert response.status_code == 204

        # Verify label no longer exists
        verify_response = await client.get(f"/labels/{label_id}")
        assert verify_response.status_code == 404
