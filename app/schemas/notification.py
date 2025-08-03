from pydantic import BaseModel
from typing import Optional, Dict, Any, List
from datetime import datetime
from app.models.notification import NotificationStatus, ChannelType, AttemptStatus


class NotificationBase(BaseModel):
    user_id: int
    subject: Optional[str] = None
    content: str
    template_id: Optional[int] = None
    data: Dict[str, Any] = {}
    priority: int = 2


class NotificationCreate(NotificationBase):
    pass


class NotificationAttemptResponse(BaseModel):
    id: int
    channel: ChannelType
    status: AttemptStatus
    attempt_number: int
    error_message: Optional[str] = None
    sent_at: Optional[datetime] = None
    created_at: datetime

    class Config:
        from_attributes = True


class NotificationResponse(NotificationBase):
    id: int
    status: NotificationStatus
    created_at: datetime
    sent_at: Optional[datetime] = None
    attempts: List[NotificationAttemptResponse] = []

    class Config:
        from_attributes = True 