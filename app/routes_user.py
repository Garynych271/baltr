from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db.session import get_db
from app.schemas_user import UserCreate, UserRead
from app.crud_user import create_user, get_user

router = APIRouter()

@router.post("/", response_model=UserRead)
def create_user_route(data: UserCreate, db: Session = Depends(get_db)):
    user = create_user(db, data)
    return user


@router.get("/{user_id}", response_model=UserRead)
def get_user_route(user_id: int, db: Session = Depends(get_db)):
    user = get_user(db, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user
