from sqlalchemy import Column, Integer, String, Text, DateTime, JSON, ForeignKey, Enum
from sqlalchemy.sql import func
from sqlalchemy.orm import relationship
import enum
from app.database import Base


class NotificationStatus(enum.Enum):
    PENDING = "pending"
    SENT = "sent"
    FAILED = "failed"
    PARTIALLY_SENT = "partially_sent"


class ChannelType(enum.Enum):
    EMAIL = "email"
    SMS = "sms"
    TELEGRAM = "telegram"


class AttemptStatus(enum.Enum):
    PENDING = "pending"
    SUCCESS = "success"
    FAILED = "failed"


class Notification(Base):
    __tablename__ = "notifications"

    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    template_id = Column(Integer, ForeignKey("templates.id"), nullable=True)
    
    subject = Column(String, nullable=True)
    content = Column(Text, nullable=False)
    data = Column(JSON, default={})  
    
    status = Column(Enum(NotificationStatus), default=NotificationStatus.PENDING)
    priority = Column(Integer, default=1)  # 1 - высокий, 2 - средний, 3 - низ
    
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    sent_at = Column(DateTime(timezone=True), nullable=True)
    
    # Relationships
    user = relationship("User", backref="notifications")
    template = relationship("Template", backref="notifications")
    attempts = relationship("NotificationAttempt", back_populates="notification")


class NotificationAttempt(Base):
    __tablename__ = "notification_attempts"

    id = Column(Integer, primary_key=True, index=True)
    notification_id = Column(Integer, ForeignKey("notifications.id"), nullable=False)
    
    channel = Column(Enum(ChannelType), nullable=False)
    status = Column(Enum(AttemptStatus), default=AttemptStatus.PENDING)
    
    attempt_number = Column(Integer, default=1)
    error_message = Column(Text, nullable=True)
    
    sent_at = Column(DateTime(timezone=True), nullable=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    # Relationships
    notification = relationship("Notification", back_populates="attempts") 