from pydantic import BaseModel
from datetime import datetime
from typing import Optional

class OutboxMessageCreate(BaseModel):
    user_id: int
    text: str

class OutboxMessageRead(BaseModel):
    id: int
    user_id: int
    text: str
    status: str
    attempts: int
    last_error: Optional[str] = None
    created_at: datetime

class OutboxMessageUpdate(BaseModel):
    status: Optional[str] = None
    attempts: Optional[int] = None
    last_error: Optional[str] = None
