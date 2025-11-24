from pydantic import BaseModel
from datetime import datetime

class MessageBase(BaseModel):
    role: str
    text: str

class MessageCreate(MessageBase):
    user_id: int

class MessageRead(MessageBase):
    id: int
    user_id: int
    created_at: datetime

    class Config:
        from_attributes = True
