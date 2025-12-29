from sqlalchemy.orm import Session
from app.models.habit import Habit
from app.schemas.habit import HabitCreate, HabitUpdate
from datetime import datetime


def create_habit(db: Session, data: HabitCreate) -> Habit:
    habit = Habit(
        user_id=data.user_id,
        name=data.name,
        frequency=data.frequency,
        streak=0,
        last_done_at=None,
    )
    db.add(habit)
    db.commit()
    db.refresh(habit)
    return habit


def get_habit(db: Session, habit_id: int) -> Habit | None:
    return db.query(Habit).filter(Habit.id == habit_id).first()


def get_habits_by_user(db: Session, user_id: int) -> list[Habit]:
    return db.query(Habit).filter(Habit.user_id == user_id).all()


def update_habit(db: Session, habit_id: int, data: HabitUpdate) -> Habit | None:
    habit = db.query(Habit).filter(Habit.id == habit_id).first()
    if not habit:
        return None

    if data.name is not None:
        habit.name = data.name
    if data.frequency is not None:
        habit.frequency = data.frequency
    if data.streak is not None:
        habit.streak = data.streak
    if data.last_done_at is not None:
        habit.last_done_at = data.last_done_at

    db.commit()
    db.refresh(habit)
    return habit


def delete_habit(db: Session, habit_id: int) -> bool:
    habit = db.query(Habit).filter(Habit.id == habit_id).first()
    if not habit:
        return False

    db.delete(habit)
    db.commit()
    return True


def mark_habit_done(db: Session, habit_id: int) -> Habit | None:
    habit = db.query(Habit).filter(Habit.id == habit_id).first()
    if not habit:
        return None

    # Basic behavior: increment streak and set last_done_at to now.
    habit.streak = (habit.streak or 0) + 1
    habit.last_done_at = datetime.utcnow()

    db.commit()
    db.refresh(habit)
    return habit
