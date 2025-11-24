from pydantic import BaseModel
from datetime import datetime


class TaskBase(BaseModel):
    title: str
    description: str | None = None
    status: str

class TaskCreate(BaseModel):
    user_id: int
    title: str
    description: str | None = None
    due_date: datetime | None = None
    status: str = "pending"

class TaskRead(TaskBase):
    id: int
    user_id: int

    class Config:
        from_attributes = True

class TaskUpdate(BaseModel):
    title: str | None = None
    description: str | None = None
    due_date: datetime | None = None
    status: str | None = None
