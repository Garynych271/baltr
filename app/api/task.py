from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.schemas.task import TaskCreate, TaskRead, TaskUpdate
from app.crud.task import get_task, create_task, get_tasks_by_user, update_task, delete_task

router = APIRouter(prefix="/tasks", tags=["tasks"])

@router.post("/", response_model=TaskRead)
def create_task_route(data: TaskCreate, db: Session = Depends(get_db)):
    task = create_task(db, data)
    return task

@router.get("/{task_id}",  response_model = TaskRead)
def get_task_route(task_id: int, db: Session = Depends(get_db)):
    task = get_task(db, task_id)
    return task

@router.get("/user/{user_id}", response_model=list[TaskRead])
def list_tasks_route(user_id: int, db: Session = Depends(get_db)):
    return get_tasks_by_user(db, user_id)

@router.put("/{task}", response_model = TaskRead)
def update_task_route(task_id: int, data: TaskUpdate, db: Session = Depends(get_db)):
    task = update_task(db, task_id, data)
    if not task:
        raise HTTPException(404, "Task not found")
    return task

@router.delete("/{task_id}")
def delete_task_route(task_id: int, db: Session = Depends(get_db)):
    ok = delete_task(db, task_id)
    if not ok:
        raise HTTPException(404, "Task not found")
    return {"status": "deleted"}



