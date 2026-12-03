
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import User, Task
from app.schemas import TaskResponse
from app.dependencies import get_current_admin

router = APIRouter(prefix="/admin", tags=["Admin"])


@router.get("/tasks", response_model=list[TaskResponse])
def get_all_tasks(
    db: Session = Depends(get_db),
    admin: User = Depends(get_current_admin)
):
    return db.query(Task).all()


@router.get("/users")
def get_all_users(
    db: Session = Depends(get_db),
    admin: User = Depends(get_current_admin)
):
    return db.query(User).all()



@router.get("/tasks/{task_id}", response_model=TaskResponse)
def get_any_task(
    task_id: int,
    db: Session = Depends(get_db),
    admin: User = Depends(get_current_admin)
):
    task = db.query(Task).filter(Task.id == task_id).first()

    if task is None:
        raise HTTPException(
            status_code=404,
            detail="Task not found"
        )

    return task
