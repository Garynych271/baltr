from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.schemas.user import UserCreate, UserRead, UserUpdate
from app.crud.user import create_user, get_user, update_user, delete_user
from app.crud.user_context import create_context


router = APIRouter()


@router.post("/", response_model=UserRead)
def create_user_route(data: UserCreate, db: Session = Depends(get_db)):
    user = create_user(db, data)
    create_context(db, user.id)
    return user


@router.get("/{user_id}", response_model=UserRead)
def get_user_route(user_id: int, db: Session = Depends(get_db)):
    user = get_user(db, user_id)
    if not user:
        raise HTTPException(status_code=404, detail="user not nayiden")
    return user


@router.put("/{user_id}", response_model=UserRead)
def update_user_route(user_id: int, data: UserUpdate, db: Session = Depends(get_db)):
    user = update_user(db, user_id, data)
    if not user:
        raise HTTPException(status_code=404, detail="User not found")
    return user


@router.delete("/{user_id}")
def delete_user_route(user_id: int, db: Session = Depends(get_db)):
    ok = delete_user(db, user_id)
    if not ok:
        raise HTTPException(status_code=404, detail="User not found")
    return {"status": "deleted"}
