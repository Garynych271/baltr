from urllib import response
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.schemas.user_context import UserContextRead, UserContextUpdate
from app.crud.user_context import get_context, update_context, delete_context

router = APIRouter()

@router.get("/{user_id}",  response_model = UserContextRead)
def read_context(user_id: int, db: Session = Depends(get_db)):
    ctx = get_context(db, user_id)
    return ctx

@router.put("/{user_id}", response_model=UserContextRead)
def update_context_route(user_id: int, data: UserContextUpdate, db: Session = Depends(get_db)):
    context = update_context(db, user_id, data)
    if not context:
        raise HTTPException(404, "Context not found")
    return context

@router.delete("/{user_id}")
def delete_context_route(user_id: int, db: Session = Depends(get_db)):
    ok = delete_context(db, user_id)
    if not ok:
        raise HTTPException(status_code=404, detail="Context not found")
    return {"status": "deleted"}