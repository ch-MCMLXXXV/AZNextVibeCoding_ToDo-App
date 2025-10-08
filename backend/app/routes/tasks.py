"""
Task API routes with CRUD operations.
"""
from fastapi import APIRouter, HTTPException, status, Query
from typing import List, Optional
from datetime import date
from bson import ObjectId

from app.models import Task, TaskResponse, Priority, Status
from app.models.base import PyObjectId

router = APIRouter(
    prefix="/tasks",
    tags=["tasks"]
)


@router.post("/", response_model=TaskResponse, status_code=status.HTTP_201_CREATED)
async def create_task(task: Task):
    """
    Create a new task.

    - **user_id**: ID of the user who owns the task
    - **title**: Task title (required)
    - **description**: Task description (optional)
    - **priority**: Priority level (High, Medium, Low)
    - **deadline**: Deadline date
    - **status**: Task status (incomplete, complete)
    - **label_ids**: List of label IDs associated with the task
    """
    await task.insert()
    return TaskResponse(
        _id=str(task.id),
        user_id=str(task.user_id),
        title=task.title,
        description=task.description,
        priority=task.priority,
        deadline=task.deadline,
        status=task.status,
        label_ids=[str(label_id) for label_id in task.label_ids],
        created_at=task.created_at,
        updated_at=task.updated_at
    )


@router.get("/{task_id}", response_model=TaskResponse)
async def get_task(task_id: str):
    """
    Get a specific task by ID.
    """
    if not ObjectId.is_valid(task_id):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid task ID format"
        )

    task = await Task.get(task_id)
    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )

    return TaskResponse(
        _id=str(task.id),
        user_id=str(task.user_id),
        title=task.title,
        description=task.description,
        priority=task.priority,
        deadline=task.deadline,
        status=task.status,
        label_ids=[str(label_id) for label_id in task.label_ids],
        created_at=task.created_at,
        updated_at=task.updated_at
    )


@router.get("/", response_model=List[TaskResponse])
async def list_tasks(
    user_id: Optional[str] = Query(None, description="Filter by user ID"),
    task_status: Optional[Status] = Query(None, description="Filter by status (incomplete/complete)"),
    priority: Optional[Priority] = Query(None, description="Filter by priority (High/Medium/Low)"),
    skip: int = Query(0, ge=0, description="Number of records to skip"),
    limit: int = Query(100, ge=1, le=1000, description="Maximum number of records to return")
):
    """
    List tasks with optional filters and pagination.

    - **user_id**: Filter by user ID (optional)
    - **task_status**: Filter by status (optional)
    - **priority**: Filter by priority (optional)
    - **skip**: Number of records to skip (default: 0)
    - **limit**: Maximum number of records to return (default: 100)
    """
    query = Task.find_all()

    # Apply filters
    if user_id:
        if not ObjectId.is_valid(user_id):
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Invalid user ID format"
            )
        query = query.find(Task.user_id == PyObjectId(user_id))

    if task_status:
        query = query.find(Task.status == task_status)

    if priority:
        query = query.find(Task.priority == priority)

    tasks = await query.skip(skip).limit(limit).to_list()

    return [
        TaskResponse(
            _id=str(task.id),
            user_id=str(task.user_id),
            title=task.title,
            description=task.description,
            priority=task.priority,
            deadline=task.deadline,
            status=task.status,
            label_ids=[str(label_id) for label_id in task.label_ids],
            created_at=task.created_at,
            updated_at=task.updated_at
        )
        for task in tasks
    ]


@router.put("/{task_id}", response_model=TaskResponse)
async def update_task(
    task_id: str,
    title: Optional[str] = None,
    description: Optional[str] = None,
    priority: Optional[Priority] = None,
    deadline: Optional[date] = None,
    task_status: Optional[Status] = None,
    label_ids: Optional[List[str]] = None
):
    """
    Update a task's information.

    All fields are optional. Only provided fields will be updated.
    """
    if not ObjectId.is_valid(task_id):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid task ID format"
        )

    task = await Task.get(task_id)
    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )

    # Build update data
    update_data = {}
    if title is not None:
        update_data["title"] = title
    if description is not None:
        update_data["description"] = description
    if priority is not None:
        update_data["priority"] = priority
    if deadline is not None:
        update_data["deadline"] = deadline
    if task_status is not None:
        update_data["status"] = task_status
    if label_ids is not None:
        # Validate all label IDs
        for label_id in label_ids:
            if not ObjectId.is_valid(label_id):
                raise HTTPException(
                    status_code=status.HTTP_400_BAD_REQUEST,
                    detail=f"Invalid label ID format: {label_id}"
                )
        update_data["label_ids"] = [PyObjectId(lid) for lid in label_ids]

    if update_data:
        task.update_fields(**update_data)
        await task.save()

    return TaskResponse(
        _id=str(task.id),
        user_id=str(task.user_id),
        title=task.title,
        description=task.description,
        priority=task.priority,
        deadline=task.deadline,
        status=task.status,
        label_ids=[str(label_id) for label_id in task.label_ids],
        created_at=task.created_at,
        updated_at=task.updated_at
    )


@router.delete("/{task_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_task(task_id: str):
    """
    Delete a task.
    """
    if not ObjectId.is_valid(task_id):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid task ID format"
        )

    task = await Task.get(task_id)
    if not task:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Task not found"
        )

    await task.delete()
    return None


@router.get("/user/{user_id}/upcoming", response_model=List[TaskResponse])
async def get_upcoming_tasks(
    user_id: str,
    days: int = Query(7, ge=1, le=365, description="Number of days ahead to check")
):
    """
    Get upcoming incomplete tasks for a user within the specified number of days.

    - **user_id**: User ID
    - **days**: Number of days to look ahead (default: 7)
    """
    if not ObjectId.is_valid(user_id):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid user ID format"
        )

    from datetime import datetime, timedelta
    today = date.today()
    future_date = today + timedelta(days=days)

    tasks = await Task.find(
        Task.user_id == PyObjectId(user_id),
        Task.status == Status.INCOMPLETE,
        Task.deadline <= future_date,
        Task.deadline >= today
    ).sort("+deadline").to_list()

    return [
        TaskResponse(
            _id=str(task.id),
            user_id=str(task.user_id),
            title=task.title,
            description=task.description,
            priority=task.priority,
            deadline=task.deadline,
            status=task.status,
            label_ids=[str(label_id) for label_id in task.label_ids],
            created_at=task.created_at,
            updated_at=task.updated_at
        )
        for task in tasks
    ]


@router.get("/user/{user_id}/overdue", response_model=List[TaskResponse])
async def get_overdue_tasks(user_id: str):
    """
    Get overdue incomplete tasks for a user.

    - **user_id**: User ID
    """
    if not ObjectId.is_valid(user_id):
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid user ID format"
        )

    today = date.today()

    tasks = await Task.find(
        Task.user_id == PyObjectId(user_id),
        Task.status == Status.INCOMPLETE,
        Task.deadline < today
    ).sort("+deadline").to_list()

    return [
        TaskResponse(
            _id=str(task.id),
            user_id=str(task.user_id),
            title=task.title,
            description=task.description,
            priority=task.priority,
            deadline=task.deadline,
            status=task.status,
            label_ids=[str(label_id) for label_id in task.label_ids],
            created_at=task.created_at,
            updated_at=task.updated_at
        )
        for task in tasks
    ]

