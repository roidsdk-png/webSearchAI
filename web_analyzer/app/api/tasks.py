from fastapi import APIRouter, HTTPException, Depends, BackgroundTasks
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from datetime import datetime
from typing import List

from core.database import get_db
from app.models import Task, TaskStatus
from pydantic import BaseModel

router = APIRouter()


# Pydantic schemas
class TaskCreate(BaseModel):
    website_url: str
    topic: str
    start_date: datetime
    end_date: datetime
    user_language: str = "en"


class TaskResponse(BaseModel):
    id: int
    website_url: str
    topic: str
    start_date: datetime
    end_date: datetime
    user_language: str
    status: TaskStatus
    created_at: datetime

    class Config:
        from_attributes = True


@router.post("/", response_model=TaskResponse)
async def create_task(
    task_data: TaskCreate,
    db: AsyncSession = Depends(get_db)
):
    """Create a new analysis task"""
    try:
        # Create new task
        new_task = Task(
            website_url=task_data.website_url,
            topic=task_data.topic,
            start_date=task_data.start_date,
            end_date=task_data.end_date,
            user_language=task_data.user_language,
            status=TaskStatus.PENDING
        )
        
        db.add(new_task)
        await db.flush()
        await db.refresh(new_task)
        
        # TODO: Queue the task for background processing (Phase 4)
        
        return new_task
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/{task_id}", response_model=TaskResponse)
async def get_task(task_id: int, db: AsyncSession = Depends(get_db)):
    """Get task by ID"""
    result = await db.execute(select(Task).where(Task.id == task_id))
    task = result.scalar_one_or_none()
    
    if not task:
        raise HTTPException(status_code=404, detail="Task not found")
    
    return task


@router.get("/", response_model=List[TaskResponse])
async def list_tasks(db: AsyncSession = Depends(get_db)):
    """List all tasks"""
    result = await db.execute(select(Task).order_by(Task.created_at.desc()))
    tasks = result.scalars().all()
    return tasks
