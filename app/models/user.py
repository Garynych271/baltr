import calendar  
from sqlalchemy import Column, DateTime, Integer, String, func
from app.db.session import Base
from sqlalchemy.orm import relationship



class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(255), unique=True, index=True, nullable=False)
    email = Column(String(255), unique=True, index=True, nullable=False)
    password_hash = Column(String(255), nullable=False)
    created_at = Column(DateTime, server_default=func.now(), nullable=False)
    updated_at = Column(DateTime, server_default=func.now(), onupdate=func.now(), nullable=False)
    context = relationship("UserContext", back_populates="user", uselist=False)
    tasks= relationship("Task", back_populates="user")
    messages = relationship("Message", back_populates="user")
    deadlines = relationship("Deadline", back_populates="user")





