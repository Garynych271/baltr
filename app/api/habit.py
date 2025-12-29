from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.schemas.habit import HabitCreate, HabitRead, HabitUpdate
from app.crud.habit import (
    get_habit,
    create_habit,
    get_habits_by_user,
    update_habit,
    delete_habit,
    mark_habit_done,
)

router = APIRouter(prefix="/habits", tags=["habits"])


@router.post("/", response_model=HabitRead)
def create_habit_route(data: HabitCreate, db: Session = Depends(get_db)):
    habit = create_habit(db, data)
    return habit


@router.get("/{habit_id}", response_model=HabitRead)
def get_habit_route(habit_id: int, db: Session = Depends(get_db)):
    habit = get_habit(db, habit_id)
    if not habit:
        raise HTTPException(status_code=404, detail="Habit not found")
    return habit


@router.get("/user/{user_id}", response_model=list[HabitRead])
def list_habits_route(user_id: int, db: Session = Depends(get_db)):
    return get_habits_by_user(db, user_id)


@router.put("/{habit_id}", response_model=HabitRead)
def update_habit_route(habit_id: int, data: HabitUpdate, db: Session = Depends(get_db)):
    habit = update_habit(db, habit_id, data)
    if not habit:
        raise HTTPException(status_code=404, detail="Habit not found")
    return habit


@router.post("/{habit_id}/done", response_model=HabitRead)
def mark_done_route(habit_id: int, db: Session = Depends(get_db)):
    habit = mark_habit_done(db, habit_id)
    if not habit:
        raise HTTPException(status_code=404, detail="Habit not found")
    return habit


@router.delete("/{habit_id}")
def delete_habit_route(habit_id: int, db: Session = Depends(get_db)):
    ok = delete_habit(db, habit_id)
    if not ok:
        raise HTTPException(status_code=404, detail="Habit not found")
    return {"status": "deleted"}
