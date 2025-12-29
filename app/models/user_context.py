from sqlalchemy import Column, Integer, DateTime, ForeignKey, String, JSON, func
from sqlalchemy.orm import relationship
from app.db.session import Base


class UserContext(Base):
    __tablename__ = "user_context"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False, unique=True)

    last_active_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    preferred_message_time = Column(String(20), default="evening", nullable=False)
    persona = Column(String(50), default="mentor", nullable=False)

    data  = Column(JSON, default=dict)

    user = relationship("User", back_populates="context")







