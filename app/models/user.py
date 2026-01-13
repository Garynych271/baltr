import calendar  
from sqlalchemy import Column, DateTime, Integer, String, func, BigInteger, Boolean
from app.db.session import Base
from sqlalchemy.orm import relationship



class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(255), unique=True, index=True, nullable=False)
    email = Column(String(255), unique=True, index=True, nullable=True)
    password_hash = Column(String(255), nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now(), nullable=False)
    updated_at = Column(DateTime(timezone=True), server_default=func.now(), onupdate=func.now(), nullable=False)
    context = relationship("UserContext", back_populates="user", uselist=False)
    tasks= relationship("Task", back_populates="user")
    messages = relationship("Message", back_populates="user")
    deadlines = relationship("Deadline", back_populates="user")
    habits = relationship("Habit", back_populates="user")
    outbox_messages = relationship("OutboxMessage", back_populates="user")
    telegram_user_id = Column(BigInteger, unique=True, nullable=True)
    telegram_chat_id = Column(BigInteger, index=True, nullable=True)
    auth_provider = Column(String(20), nullable=False, server_default="local") 
    is_delivery_blocked = Column(Boolean, nullable=False, server_default="false", default=False)







