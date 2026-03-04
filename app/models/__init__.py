"""SQLAlchemy models package.

Importing this module loads all model classes so that SQLAlchemy metadata is
populated (e.g., for Alembic autogenerate and app startup)."""

from app.db.session import Base
from app.models.user import User
from app.models.user_context import UserContext
from app.models.task import Task
from app.models.message import Message
from app.models.deadline import Deadline
from app.models.habit import Habit
from app.models.OutboxMessage import OutboxMessage

__all__ = [
    "Base",
    "User",
    "UserContext",
    "Task",
    "Message",
    "Deadline",
    "Habit",
    "OutboxMessage",
]
