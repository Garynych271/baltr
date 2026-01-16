from sqlalchemy.orm import Session
from app.models.message import Message
from app.schemas.message import MessageCreate


def create_message(db: Session, data: MessageCreate, commit: bool = True):
    msg = Message(
        user_id=data.user_id,
        role=data.role,
        text=data.text
    )
    db.add(msg)
    if commit:
        db.commit()
        db.refresh(msg)
    return msg

def get_message(db: Session, message_id: int) -> Message | None:
    return db.query(Message).filter(Message.id == message_id).first()

def get_messages_by_user(db: Session, user_id: int):
    return db.query(Message).filter(Message.user_id == user_id).order_by(Message.id.desc).limit(10).all()

def get_last_message_by_user(db: Session, user_id: int):
    return db.query(Message).filter(Message.user_id == user_id, Message.role == "assistant").order_by(Message.created_at.desc()).first()

def delete_message(db: Session, message_id: int) -> bool:
    msg = db.query(Message).filter(Message.id == message_id).first()
    if not msg:
        return False
    db.delete(msg)
    db.commit()
    return True