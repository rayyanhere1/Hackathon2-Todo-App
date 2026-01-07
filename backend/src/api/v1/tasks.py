from uuid import UUID
from datetime import datetime
from typing import List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session, select
from src.models import Task, TaskCreate, TaskUpdate
from src.api.dependencies import get_db, get_current_user_id

router = APIRouter(prefix="/tasks", tags=["tasks"])

@router.get("/", response_model=List[Task])
def get_tasks(
    session: Session = Depends(get_db),
    user_id: str = Depends(get_current_user_id)
):
    """Fetch user-specific list, ordered by created_at DESC."""
    statement = select(Task).where(Task.user_id == user_id).order_by(Task.created_at.desc())
    tasks = session.exec(statement).all()
    return tasks

@router.post("/", response_model=Task, status_code=status.HTTP_201_CREATED)
def create_task(
    task_in: TaskCreate,
    session: Session = Depends(get_db),
    user_id: str = Depends(get_current_user_id)
):
    """Create a new task for the authenticated user."""
    db_task = Task.model_validate(task_in, update={"user_id": user_id})
    session.add(db_task)
    session.commit()
    session.refresh(db_task)
    return db_task

@router.patch("/{id}", response_model=Task)
def update_task(
    id: UUID,
    task_in: TaskUpdate,
    session: Session = Depends(get_db),
    user_id: str = Depends(get_current_user_id)
):
    """Update task completion or title. Enforces user isolation."""
    db_task = session.get(Task, id)
    if not db_task:
        raise HTTPException(status_code=404, detail="Task not found")

    if db_task.user_id != user_id:
        raise HTTPException(status_code=403, detail="Not authorized to access this task")

    task_data = task_in.model_dump(exclude_unset=True)
    task_data["updated_at"] = datetime.utcnow()

    for key, value in task_data.items():
        setattr(db_task, key, value)

    session.add(db_task)
    session.commit()
    session.refresh(db_task)
    return db_task

@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_task(
    id: UUID,
    session: Session = Depends(get_db),
    user_id: str = Depends(get_current_user_id)
):
    """Remove task. Enforces user isolation."""
    db_task = session.get(Task, id)
    if not db_task:
        raise HTTPException(status_code=404, detail="Task not found")

    if db_task.user_id != user_id:
        raise HTTPException(status_code=403, detail="Not authorized to access this task")

    session.delete(db_task)
    session.commit()
    return None
