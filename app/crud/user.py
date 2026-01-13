from sqlalchemy.orm import Session

from app.models.user import User
from app.schemas.user import UserCreate, UserUpdate
from app.core.security import hash_password


def create_user(db: Session, data: UserCreate) -> User:
    hashed = hash_password(data.password)

    user = User(
        username=data.username,
        email=data.email,
        password_hash=hashed,
    )

    db.add(user)
    db.commit()
    db.refresh(user)
    return user


def get_user(db: Session, user_id: int) -> User | None:
    return db.get(User, user_id)

def get_users(db: Session) -> list[User]:
    return db.query(User).filter(User.is_delivery_blocked == False).all()


def update_user(db: Session, user_id: int, data: UserUpdate) -> User | None:
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        return None

    if data.username is not None:
        user.username = data.username

    if data.email is not None:
        user.email = data.email

    db.commit()
    db.refresh(user)
    return user


def delete_user(db: Session, user_id: int) -> bool:
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        return False

    db.delete(user)
    db.commit()
    return True

def get_user_by_telegram_user_id(db: Session, tg_user_id: int) -> User | None:
    return db.query(User).filter(User.telegram_user_id == tg_user_id).first()

def create_user_from_telegram(db: Session, tg_user_id: int, tg_chat_id: int, tg_username: str | None) -> User:
    user = User(
        username=tg_username or f"tg_{tg_user_id}",  
        auth_provider="telegram",
        telegram_user_id=tg_user_id,
        telegram_chat_id=tg_chat_id,
        email=None,
        password_hash=None,
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    return user


def update_telegram_chat_id(db: Session, user: User, tg_chat_id: int) -> User:
    user.telegram_chat_id = tg_chat_id
    db.add(user)
    db.commit()
    db.refresh(user)
    return user
