from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.schemas.deadline import DeadlineRead, DeadlineUpdate, DeadlineCreate
from app.crud.deadline import (
    get_deadline, create_deadline, get_deadlines_by_user,
    update_deadline, delete_deadline
)

router = APIRouter(prefix="/deadlines", tags=["deadlines"])

@router.post("/", response_model=DeadlineRead)
def create_deadline_route(data: DeadlineCreate, db: Session = Depends(get_db)):
    return create_deadline(db, data)

@router.get("/{deadline_id}", response_model=DeadlineRead)
def get_deadline_route(deadline_id: int, db: Session = Depends(get_db)):
    deadline = get_deadline(db, deadline_id)
    if not deadline:
        raise HTTPException(404, "deadline not found")
    return deadline

@router.get("/user/{user_id}", response_model=list[DeadlineRead])
def list_deadlines_route(user_id: int, db: Session = Depends(get_db)):
    return get_deadlines_by_user(db, user_id)

@router.put("/{deadline_id}", response_model=DeadlineRead)
def update_deadline_route(deadline_id: int, data: DeadlineUpdate, db: Session = Depends(get_db)):
    deadline = update_deadline(db, deadline_id, data)
    if not deadline:
        raise HTTPException(404, "deadline not found")
    return deadline

@router.delete("/{deadline_id}")
def delete_deadline_route(deadline_id: int, db: Session = Depends(get_db)):
    ok = delete_deadline(db, deadline_id)
    if not ok:
        raise HTTPException(404, "deadline not found")
    return {"status": "deleted"}

