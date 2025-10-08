"""
Label API routes with CRUD operations.
"""
from fastapi import APIRouter, HTTPException, status, Query
from typing import List, Optional
from bson import ObjectId

from app.models import Label, LabelResponse
from app.models.base import PyObjectId

router = APIRouter(
    prefix="/labels",
    tags=["labels"]
)


@router.post("/", response_model=LabelResponse, status_code=status.HTTP_201_CREATED)
async def create_label(label: Label):
    """
    Create a new label.

    - **user_id**: ID of the user who owns the label
    - **name**: Label name (must be unique per user, case-insensitive)
    - **color**: Hex color code (optional, e.g., #FF5733)
    """
    # Check if label name already exists for this user (case-insensitive)
    is_unique = await Label.validate_name_uniqueness(label.name, label.user_id)
    if not is_unique:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Label '{label.name}' already exists for this user"
        )

    await label.insert()
    return LabelResponse(
        _id=str(label.id),
        user_id=str(label.user_id),
        name=label.name,
        color=label.color,
        created_at=label.created_at,
        updated_at=label.updated_at
    )


@router.get("/{label_id}", response_model=LabelResponse)
async def get_label(label_id: str):
    """
    Get a specific label by ID.
    """
    if not ObjectId.is_valid(label_id):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid label ID format"
        )

    label = await Label.get(label_id)
    if not label:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Label not found"
        )

    return LabelResponse(
        _id=str(label.id),
        user_id=str(label.user_id),
        name=label.name,
        color=label.color,
        created_at=label.created_at,
        updated_at=label.updated_at
    )


@router.get("/", response_model=List[LabelResponse])
async def list_labels(
    user_id: Optional[str] = Query(None, description="Filter by user ID"),
    skip: int = Query(0, ge=0, description="Number of records to skip"),
    limit: int = Query(100, ge=1, le=1000, description="Maximum number of records to return")
):
    """
    List labels with optional filters and pagination.

    - **user_id**: Filter by user ID (optional)
    - **skip**: Number of records to skip (default: 0)
    - **limit**: Maximum number of records to return (default: 100)
    """
    query = Label.find_all()

    # Apply user filter
    if user_id:
        if not ObjectId.is_valid(user_id):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Invalid user ID format"
            )
        query = query.find(Label.user_id == PyObjectId(user_id))

    labels = await query.skip(skip).limit(limit).to_list()

    return [
        LabelResponse(
            _id=str(label.id),
            user_id=str(label.user_id),
            name=label.name,
            color=label.color,
            created_at=label.created_at,
            updated_at=label.updated_at
        )
        for label in labels
    ]


@router.put("/{label_id}", response_model=LabelResponse)
async def update_label(
    label_id: str,
    name: Optional[str] = None,
    color: Optional[str] = None
):
    """
    Update a label's information.

    - **name**: New label name (optional, must be unique per user)
    - **color**: New hex color code (optional)
    """
    if not ObjectId.is_valid(label_id):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid label ID format"
        )

    label = await Label.get(label_id)
    if not label:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Label not found"
        )

    # Check if new name already exists for this user (excluding current label)
    if name and name != label.name:
        is_unique = await Label.validate_name_uniqueness(
            name,
            label.user_id,
            exclude_id=PyObjectId(label_id)
        )
        if not is_unique:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Label '{name}' already exists for this user"
            )

    # Build update data
    update_data = {}
    if name is not None:
        update_data["name"] = name
    if color is not None:
        update_data["color"] = color

    if update_data:
        label.update_fields(**update_data)
        await label.save()

    return LabelResponse(
        _id=str(label.id),
        user_id=str(label.user_id),
        name=label.name,
        color=label.color,
        created_at=label.created_at,
        updated_at=label.updated_at
    )


@router.delete("/{label_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_label(label_id: str):
    """
    Delete a label.

    Note: This will not remove the label from tasks that reference it.
    Consider implementing cascade updates in production.
    """
    if not ObjectId.is_valid(label_id):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid label ID format"
        )

    label = await Label.get(label_id)
    if not label:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Label not found"
        )

    await label.delete()
    return None


@router.get("/user/{user_id}", response_model=List[LabelResponse])
async def get_user_labels(user_id: str):
    """
    Get all labels for a specific user.

    - **user_id**: User ID
    """
    if not ObjectId.is_valid(user_id):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid user ID format"
        )

    labels = await Label.find(
        Label.user_id == PyObjectId(user_id)
    ).sort("+name").to_list()

    return [
        LabelResponse(
            _id=str(label.id),
            user_id=str(label.user_id),
            name=label.name,
            color=label.color,
            created_at=label.created_at,
            updated_at=label.updated_at
        )
        for label in labels
    ]


@router.get("/user/{user_id}/search", response_model=List[LabelResponse])
async def search_labels(user_id: str, query: str = Query(..., min_length=1)):
    """
    Search labels by name for a specific user (case-insensitive partial match).

    - **user_id**: User ID
    - **query**: Search query string
    """
    if not ObjectId.is_valid(user_id):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid user ID format"
        )

    # Use regex for case-insensitive partial match
    from beanie.odm.operators.find.comparison import RegEx

    labels = await Label.find(
        Label.user_id == PyObjectId(user_id),
        RegEx(Label.name, query, options="i")
    ).sort("+name").to_list()

    return [
        LabelResponse(
            _id=str(label.id),
            user_id=str(label.user_id),
            name=label.name,
            color=label.color,
            created_at=label.created_at,
            updated_at=label.updated_at
        )
        for label in labels
    ]

