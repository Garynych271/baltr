from sqlalchemy import Column, Integer, DateTime, String, ForeignKey, Text, func, JSON
from sqlalchemy.orm import relationship
from app.db.session import Base

class OutboxMessage(Base):
    __tablename__ = "outbox_messages"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False, index=True)
    text = Column(Text, nullable=True)
    status = Column(String(20), nullable=False, server_default="pending", index=True)  
    attempts = Column(Integer, nullable=False, server_default="0")
    last_error = Column(String(1000), nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now(), nullable=False)
    next_attempt_at = Column(DateTime, server_default=func.now(), nullable=False)
    payload = Column(JSON, nullable=True)
    user = relationship("User", back_populates="outbox_messages")    



