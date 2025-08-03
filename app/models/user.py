from sqlalchemy import Column, Integer, String, Boolean, DateTime, JSON
from sqlalchemy.sql import func
from app.database import Base


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True, index=True, nullable=False)
    phone = Column(String, nullable=True)
    telegram_id = Column(String, nullable=True)
    name = Column(String, nullable=True)

    email_enabled = Column(Boolean, default=True)
    sms_enabled = Column(Boolean, default=True)
    telegram_enabled = Column(Boolean, default=True)

    channel_priority = Column(JSON, default=["telegram", "email", "sms"])
    
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now()) 