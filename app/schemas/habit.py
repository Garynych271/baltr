from pydantic import BaseModel
from datetime import datetime


class HabitBase(BaseModel):
    name: str
    frequency: str  


class HabitCreate(HabitBase):
    user_id: int
    frequency: str = "daily"


class HabitRead(HabitBase):
    id: int
    user_id: int
    streak: int
    last_done_at: datetime | None = None
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class HabitUpdate(BaseModel):
    name: str | None = None
    frequency: str | None = None
    streak: int | None = None
    last_done_at: datetime | None = None
