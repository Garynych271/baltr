from sqlalchemy.orm import Session
from sqlalchemy import or_, and_
from app.models.OutboxMessage import OutboxMessage
from datetime import datetime, timedelta, timezone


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
    LEASE_TIMEOUT = timedelta(minutes=15)
    now = datetime.now(timezone.utc)
    lease_deadline = now - LEASE_TIMEOUT

    items = db.query(OutboxMessage).filter(
        OutboxMessage.attempts < MAX_ATTEMPTS,
        OutboxMessage.next_attempt_at < now,
        or_(
            OutboxMessage.status.in_(["pending", "failed"]),
            and_(
                OutboxMessage.status == "processing",
                OutboxMessage.created_at < lease_deadline)
        )
        ).order_by(OutboxMessage.created_at.asc()).limit(10).all()
    for i in items:
        i.status = "processing"            
    db.commit()
    return items 

    




