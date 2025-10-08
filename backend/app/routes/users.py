"""
User API routes with CRUD operations.
"""
from fastapi import APIRouter, HTTPException, status
from typing import List
from bson import ObjectId

from app.models import User, UserResponse

router = APIRouter(
    prefix="/users",
    tags=["users"]
)


@router.post("/", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
async def create_user(user: User):
    """
    Create a new user.

    - **email**: User's email address (must be unique)
    - **name**: User's full name
    - **password_hash**: Hashed password (should be hashed before sending)
    """
    # Check if email already exists
    existing_user = await User.find_one(User.email == user.email)
    if existing_user:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered"
        )

    await user.insert()
    return UserResponse(
        _id=str(user.id),
        email=user.email,
        name=user.name,
        created_at=user.created_at,
        updated_at=user.updated_at
    )


@router.get("/{user_id}", response_model=UserResponse)
async def get_user(user_id: str):
    """
    Get a specific user by ID.
    """
    if not ObjectId.is_valid(user_id):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid user ID format"
        )

    user = await User.get(user_id)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )

    return UserResponse(
        _id=str(user.id),
        email=user.email,
        name=user.name,
        created_at=user.created_at,
        updated_at=user.updated_at
    )


@router.get("/", response_model=List[UserResponse])
async def list_users(skip: int = 0, limit: int = 100):
    """
    List all users with pagination.

    - **skip**: Number of records to skip (default: 0)
    - **limit**: Maximum number of records to return (default: 100)
    """
    users = await User.find_all().skip(skip).limit(limit).to_list()
    return [
        UserResponse(
            _id=str(user.id),
            email=user.email,
            name=user.name,
            created_at=user.created_at,
            updated_at=user.updated_at
        )
        for user in users
    ]


@router.put("/{user_id}", response_model=UserResponse)
async def update_user(user_id: str, name: str = None, email: str = None):
    """
    Update a user's information.

    - **name**: New name (optional)
    - **email**: New email (optional, must be unique)
    """
    if not ObjectId.is_valid(user_id):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid user ID format"
        )

    user = await User.get(user_id)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )

    # Check if new email already exists
    if email and email != user.email:
        existing_user = await User.find_one(User.email == email)
        if existing_user:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Email already registered"
            )

    # Update fields
    update_data = {}
    if name:
        update_data["name"] = name
    if email:
        update_data["email"] = email

    if update_data:
        user.update_fields(**update_data)
        await user.save()

    return UserResponse(
        _id=str(user.id),
        email=user.email,
        name=user.name,
        created_at=user.created_at,
        updated_at=user.updated_at
    )


@router.delete("/{user_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_user(user_id: str):
    """
    Delete a user.

    Note: This will not delete associated tasks and labels.
    Consider implementing cascade deletion or soft delete in production.
    """
    if not ObjectId.is_valid(user_id):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid user ID format"
        )

    user = await User.get(user_id)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )

    await user.delete()
    return None


@router.get("/email/{email}", response_model=UserResponse)
async def get_user_by_email(email: str):
    """
    Get a user by email address.
    """
    user = await User.find_one(User.email == email)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )

    return UserResponse(
        _id=str(user.id),
        email=user.email,
        name=user.name,
        created_at=user.created_at,
        updated_at=user.updated_at
    )

