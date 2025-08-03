from sqlalchemy import Column, Integer, String, Boolean, DateTime, JSON
from sqlalchemy.sql import func
from app.database import Base


class Channel(Base):
    __tablename__ = "channels"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True, index=True, nullable=False) 
    display_name = Column(String, nullable=False)
    
    # Channel configuration
    is_enabled = Column(Boolean, default=True)
    priority = Column(Integer, default=1)  
    max_retries = Column(Integer, default=3)
    retry_delay = Column(Integer, default=60) 
    
    # Provider settings
    provider = Column(String, nullable=False) 
    config = Column(JSON, default={}) 
    
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now()) 