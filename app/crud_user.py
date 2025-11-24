from sqlalchemy.orm import Session
from werkzeug.security import generate_password_hash
from app.models.user import User
from app.schemas_user import UserCreate


def create_user(db: Session, data: UserCreate):
    hashed = generate_password_hash(data.password)
    user = User(
        username=data.username,
        email=data.email,
        password_hash=hashed
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    return user


def get_user(db: Session, user_id: int):
    return db.query(User).filter(User.id == user_id).first()
