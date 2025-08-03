from pydantic import BaseModel
from typing import Optional, Dict, Any
from datetime import datetime


class TemplateBase(BaseModel):
    name: str
    description: Optional[str] = None
    email_subject: Optional[str] = None
    email_content: Optional[str] = None
    sms_content: Optional[str] = None
    telegram_content: Optional[str] = None
    variables: Optional[str] = None  # JSON string
    is_active: bool = True


class TemplateCreate(TemplateBase):
    pass


class TemplateUpdate(BaseModel):
    description: Optional[str] = None
    email_subject: Optional[str] = None
    email_content: Optional[str] = None
    sms_content: Optional[str] = None
    telegram_content: Optional[str] = None
    variables: Optional[str] = None
    is_active: Optional[bool] = None


class TemplateResponse(TemplateBase):
    id: int
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True 