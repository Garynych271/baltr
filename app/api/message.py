from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.schemas.message import MessageCreate, MessageRead
from app.crud.message import create_message, get_messages_by_user, get_message, delete_message


router = APIRouter(prefix="/messages", tags=["messages"])

@router.post("/", response_model=MessageRead)
def create_message_roыute(data: MessageCreate, db: Session = Depends(get_db)):
    return create_message(db, data)

@router.get("/{message_id}", response_model=MessageRead)
def get_message_route(message_id: int, db: Session = Depends(get_db)):
    msg = get_message(db, message_id)
    if not msg:
        raise HTTPException(status_code=404, detail="Message not found")
    return msg

@router.get("/by_user/{user_id}", response_model=list[MessageRead])
def list_messages_route(user_id: int, db: Session = Depends(get_db)):
    return get_messages_by_user(db, user_id)

@router.delete("/{message_id}")
def delete_message_route(message_id: int, db: Session = Depends(get_db)):
    ok = delete_message(db, message_id)
    if not ok:
        raise HTTPException(status_code=404, detail="Message not found")
    return {"status": "deleted"}