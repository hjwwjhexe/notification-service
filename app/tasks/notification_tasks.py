from app.tasks.celery_app import celery_app
from app.services.notification_service import NotificationService
from app.database import SessionLocal
from app.utils.logger import get_logger

logger = get_logger(__name__)


@celery_app.task(bind=True, max_retries=3)
def send_notification_task(self, notification_id: int):
    """Задача для отправки уведомления"""
    try:
        db = SessionLocal()
        notification_service = NotificationService()
        
        success = notification_service.send_notification(db, notification_id)
        
        if not success:
            # Если не удалось отправить, пробуем еще раз
            raise self.retry(countdown=60 * (2 ** self.request.retries))
        
        logger.info(f"Notification {notification_id} processed successfully")
        return {"status": "success", "notification_id": notification_id}
        
    except Exception as e:
        logger.error(f"Error processing notification {notification_id}: {e}")
        raise self.retry(countdown=60 * (2 ** self.request.retries))
    
    finally:
        db.close()


@celery_app.task
def send_bulk_notifications_task(notification_ids: list):
    """Задача для массовой отправки уведомлений"""
    results = []
    
    for notification_id in notification_ids:
        try:
            result = send_notification_task.delay(notification_id)
            results.append({"notification_id": notification_id, "task_id": result.id})
        except Exception as e:
            logger.error(f"Failed to queue notification {notification_id}: {e}")
            results.append({"notification_id": notification_id, "error": str(e)})
    
    return results


@celery_app.task
def retry_failed_notifications_task():
    """Задача для повторной отправки неудачных уведомлений"""
    try:
        db = SessionLocal()
        notification_service = NotificationService()
        
        # Здесь можно добавить логику для поиска неудачных уведомлений
        # и их повторной отправки
        
        logger.info("Retry failed notifications task completed")
        return {"status": "success"}
        
    except Exception as e:
        logger.error(f"Error in retry failed notifications task: {e}")
        return {"status": "error", "error": str(e)}
    
    finally:
        db.close() 