#!/usr/bin/env python3
"""
Скрипт для запуска системы уведомлений
"""

import uvicorn
from app.main import app
from app.utils.logger import get_logger

logger = get_logger(__name__)

if __name__ == "__main__":
    logger.info("🚀 Starting Notification Service...")
    logger.info("📖 API Documentation: http://localhost:8000/docs")
    logger.info("🔍 Health Check: http://localhost:8000/health")
    
    uvicorn.run(
        app,
        host="0.0.0.0",
        port=8000,
        reload=True,
        log_level="info"
    ) 