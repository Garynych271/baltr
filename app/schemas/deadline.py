from pydantic import BaseModel
from datetime import datetime

class DeadlineBase(BaseModel):
    title: str
    due_date: datetime
    status: str = "active"

class DeadlineCreate(DeadlineBase):
    user_id: int

class DeadlineUpdate(BaseModel):
    title: str | None = None
    due_date: datetime | None = None
    status: str | None = None

class DeadlineRead(DeadlineBase):
    id: int
    user_id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


