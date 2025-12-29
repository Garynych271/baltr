from sqlalchemy.orm import Session
from app.models.OutboxMessage import OutboxMessage

def has_inflight(db: Session, user_id: int) -> bool:
    user = db.query(OutboxMessage).filter(OutboxMessage.user_id == user_id, OutboxMessage.status.in_(["pending", "processing", "failed"])).first()
    return user is not None
    
def create_outbox(db: Session, user_id: int, text: str) -> OutboxMessage:
    outbox = OutboxMessage(
        user_id=user_id,
        text=text,
        status="pending",
        attempts = 0,
    )
    db.add(outbox)
    db.commit()
    db.refresh(outbox)
    return outbox

def claim_pending(db: Session) -> list[OutboxMessage]:
    MAX_ATTEMPTS = 5
    items  = db.query(OutboxMessage).filter(
        OutboxMessage.status.in_(["pending", "git"]),
        OutboxMessage.attempts < MAX_ATTEMPTS
        ).order_by(OutboxMessage.created_at.asc()).limit(10).all()
    for i in items:
        if i.attempts < MAX_ATTEMPTS:
            i.status = "processing"
        else:
            i.status = "dead"
    db.commit()
    return items 

    




