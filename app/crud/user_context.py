from sqlalchemy.orm import Session, SessionEvents, query
from app.models.user_context import UserContext
from app.schemas.user_context import UserContextCreate, UserContextUpdate

def create_context(db: Session, user_id: int) -> UserContext:
    context = UserContext(user_id=user_id)
    db.add(context)
    db.commit()
    db.refresh(context)
    return context

def get_context(db: Session,user_id: int) ->UserContext | None:
    return db.query(UserContext).filter(UserContext.user_id == user_id).first()

def update_context(db: Session, user_id: int, data: UserContextUpdate) -> UserContext:
    context = db.query(UserContext).filter(UserContext.user_id == user_id).first()
    if not context:
        return None

    if data.persona is not None:
        context.persona = data.persona
    if data.preferred_message_time is not None:
        context.preferred_message_time = data.preferred_message_time

    db.commit()
    db.refresh(context)

    return context

def delete_context(db: Session, user_id: int) -> bool:
    context = db.query(UserContext).filter(UserContext.user_id == user_id).first()
    if not context:
        return False

    db.delete(context)
    db.commit()
    return True
