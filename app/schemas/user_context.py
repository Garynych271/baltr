from pydantic import BaseModel

class UserContextBase(BaseModel):
    preferred_message_time: str = "evening"
    persona: str = "mentor"
    data: dict = {}

class UserContextCreate(UserContextBase):
    pass

class UserContextRead(UserContextBase):
    id: int
    user_id: int

    class Config:
        from_attributes = True

class UserContextUpdate(UserContextBase):
    preferred_message_time: str | None = None
    persona: str | None = None


