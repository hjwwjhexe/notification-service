from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from app.database import get_db
from app.services.notification_service import NotificationService
from app.schemas.notification import NotificationCreate, NotificationResponse
from app.tasks.notification_tasks import send_notification_task
from app.utils.logger import get_logger

logger = get_logger(__name__)

router = APIRouter()


@router.post("/", response_model=NotificationResponse, status_code=status.HTTP_201_CREATED)
def create_notification(
    notification: NotificationCreate,
    db: Session = Depends(get_db)
):
    """Создает новое уведомление и ставит его в очередь на отправку"""
    try:
        notification_service = NotificationService()
        
        # Создаем уведомление
        db_notification = notification_service.create_notification(
            db=db,
            user_id=notification.user_id,
            content=notification.content,
            subject=notification.subject,
            template_id=notification.template_id,
            data=notification.data,
            priority=notification.priority
        )

        send_notification_task.delay(db_notification.id)
        
        logger.info(f"Notification {db_notification.id} queued for sending")
        
        return db_notification
        
    except Exception as e:
        logger.error(f"Error creating notification: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to create notification"
        )


@router.get("/{notification_id}", response_model=NotificationResponse)
def get_notification(notification_id: int, db: Session = Depends(get_db)):
    """Получает статус уведомления"""
    notification_service = NotificationService()
    notification = notification_service.get_notification_status(db, notification_id)
    
    if not notification:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Notification not found"
        )
    
    return notification


@router.get("/user/{user_id}", response_model=List[NotificationResponse])
def get_user_notifications(
    user_id: int,
    limit: int = 50,
    db: Session = Depends(get_db)
):
    """Получает историю уведомлений пользователя"""
    notification_service = NotificationService()
    notifications = notification_service.get_user_notifications(db, user_id, limit)
    
    return notifications


@router.post("/{notification_id}/retry", response_model=dict)
def retry_notification(notification_id: int, db: Session = Depends(get_db)):
    """Повторно отправляет уведомление"""
    try:
        # Ставим задачу на повторную отправку
        send_notification_task.delay(notification_id)
        
        logger.info(f"Notification {notification_id} queued for retry")
        
        return {"message": "Notification queued for retry", "notification_id": notification_id}
        
    except Exception as e:
        logger.error(f"Error retrying notification {notification_id}: {e}")
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="Failed to retry notification"
        ) 