from sqlalchemy.orm import Session
from app.models.deadline import Deadline
from app.schemas.deadline import DeadlineCreate, DeadlineUpdate

def create_deadline(db: Session, data: DeadlineCreate) -> Deadline:
    deadline = Deadline(
        user_id=data.user_id,
        title=data.title,
        due_date=data.due_date,
        status=data.status,
    )
    db.add(deadline)
    db.commit()
    db.refresh(deadline)
    return deadline

def get_deadline(db: Session, deadline_id: int) -> Deadline | None:
    return db.query(Deadline).filter(Deadline.id == deadline_id).first()

def get_deadlines_by_user(db: Session, user_id: int) -> list[Deadline]:
    return db.query(Deadline).filter(Deadline.user_id == user_id).all()

def update_deadline(db: Session, deadline_id: int, data: DeadlineUpdate) -> Deadline | None:
    deadline = get_deadline(db, deadline_id)
    if not deadline:
        return None

    if data.title is not None:
        deadline.title = data.title
    if data.due_date is not None:
        deadline.due_date = data.due_date
    if data.status is not None:
        deadline.status = data.status

    db.commit()
    db.refresh(deadline)
    return deadline

def delete_deadline(db: Session, deadline_id: int) -> bool:
    deadline = get_deadline(db, deadline_id)
    if not deadline:
        return False
    db.delete(deadline)
    db.commit()
    return True
