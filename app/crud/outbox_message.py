from sqlalchemy.orm import Session
from sqlalchemy import or_, and_
from app.models.OutboxMessage import OutboxMessage
from datetime import datetime, timedelta, timezone
import json

def get_outbox_item(db: Session, outbox_id: int) -> OutboxMessage | None:
    return db.query(OutboxMessage).filter(OutboxMessage.id == outbox_id).first()

def has_inflight(db: Session, user_id: int) -> bool:
    MAX_ATTEMPTS = 5
    user = db.query(OutboxMessage).filter(OutboxMessage.user_id == user_id, 
    or_(OutboxMessage.status.in_(["pending", "processing"]), 
         and_(OutboxMessage.status == "failed", OutboxMessage.attempts < MAX_ATTEMPTS) 
         )
         ).first()
    return user is not None

def create_outbox(db: Session, user_id: int, raw_text: str) -> OutboxMessage:
    user_message = raw_text
    instruction_data = None

    if "---DATA---" in raw_text:
        parts = raw_text.split("---DATA---")
        user_message = parts[0].strip()
        json_str = parts[1].strip()
        
        try:
            instruction_data = json.loads(json_str)
        except Exception as e:
            print(f"ошибка парсинга json от ии: {e}")
            user_message = raw_text 

    outbox = OutboxMessage(
        user_id=user_id,
        text=user_message,
        status="pending",
        attempts=0,
        payload=instruction_data  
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

    



