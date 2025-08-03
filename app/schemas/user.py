from pydantic import BaseModel, EmailStr
from typing import Optional, List
from datetime import datetime


class UserBase(BaseModel):
    email: EmailStr
    name: Optional[str] = None
    phone: Optional[str] = None
    telegram_id: Optional[str] = None


class UserCreate(UserBase):
    email_enabled: bool = True
    sms_enabled: bool = True
    telegram_enabled: bool = True
    channel_priority: List[str] = ["telegram", "email", "sms"]


class UserUpdate(BaseModel):
    name: Optional[str] = None
    phone: Optional[str] = None
    telegram_id: Optional[str] = None
    email_enabled: Optional[bool] = None
    sms_enabled: Optional[bool] = None
    telegram_enabled: Optional[bool] = None
    channel_priority: Optional[List[str]] = None


class UserResponse(UserBase):
    id: int
    email_enabled: bool
    sms_enabled: bool
    telegram_enabled: bool
    channel_priority: List[str]
    created_at: datetime
    updated_at: Optional[datetime] = None

    class Config:
        from_attributes = True 