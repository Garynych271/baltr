from pydantic import BaseModel, Field, ConfigDict
from datetime import datetime, date
from typing import List, Optional


class CoachTask(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    title: str
    description: Optional[str] = None
    due_date: Optional[datetime] = None
    status: str


class CoachDeadline(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    title: str
    due_date: datetime
    status: str


class CoachHabit(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    name: str
    frequency: str
    streak: int
    last_done_at: Optional[datetime] = None

class CoachMessage(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    user_id: int
    role: str
    text: str

class CoachInput(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    user_id: int
    username: str
    persona: str
    preferred_message_time: str
    today: date

    tasks: List[CoachTask] = Field(default_factory=list)
    deadlines: List[CoachDeadline] = Field(default_factory=list)
    habits: List[CoachHabit] = Field(default_factory=list)
    messages: List[CoachMessage] = Field(default_factory=list)

