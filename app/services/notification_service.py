from typing import List, Optional
from sqlalchemy.orm import Session
from app.models import User, Notification, NotificationAttempt
from app.models.notification import NotificationStatus, ChannelType, AttemptStatus
from app.services.email_service import EmailService
from app.services.sms_service import SMSService
from app.services.telegram_service import TelegramService
from app.utils.logger import get_logger
from datetime import datetime

logger = get_logger(__name__)


class NotificationService:
    def __init__(self):
        self.email_service = EmailService()
        self.sms_service = SMSService()
        self.telegram_service = TelegramService()

    def create_notification(self, db: Session, user_id: int, content: str, 
                          subject: Optional[str] = None, template_id: Optional[int] = None,
                          data: dict = None, priority: int = 2) -> Notification:
        """Создает новое уведомление"""
        notification = Notification(
            user_id=user_id,
            subject=subject,
            content=content,
            template_id=template_id,
            data=data or {},
            priority=priority
        )
        db.add(notification)
        db.commit()
        db.refresh(notification)
        
        logger.info(f"Created notification {notification.id} for user {user_id}")
        return notification

    def send_notification(self, db: Session, notification_id: int) -> bool:
        """Отправляет уведомление через доступные каналы"""
        notification = db.query(Notification).filter(Notification.id == notification_id).first()
        if not notification:
            logger.error(f"Notification {notification_id} not found")
            return False

        user = db.query(User).filter(User.id == notification.user_id).first()
        if not user:
            logger.error(f"User {notification.user_id} not found")
            return False

        #приоритет каналов для пользователя
        channels = self._get_available_channels(user)
        if not channels:
            logger.error(f"No available channels for user {user.id}")
            self._mark_notification_failed(db, notification)
            return False

        success = False
        for channel in channels:
            if self._try_send_via_channel(db, notification, user, channel):
                success = True
                break

        if success:
            self._mark_notification_sent(db, notification)
        else:
            self._mark_notification_failed(db, notification)

        return success

    def _get_available_channels(self, user: User) -> List[str]:
        """Получает список доступных каналов для пользователя в порядке приоритета"""
        available_channels = []
        
        for channel in user.channel_priority:
            if channel == "telegram" and user.telegram_enabled and user.telegram_id:
                available_channels.append("telegram")
            elif channel == "email" and user.email_enabled and user.email:
                available_channels.append("email")
            elif channel == "sms" and user.sms_enabled and user.phone:
                available_channels.append("sms")

        return available_channels

    def _try_send_via_channel(self, db: Session, notification: Notification, 
                             user: User, channel: str) -> bool:
        """Пытается отправить уведомление через указанный канал"""
        max_retries = 3
        
        for attempt in range(1, max_retries + 1):
            try:
                # Создаем запись о попытке
                attempt_record = NotificationAttempt(
                    notification_id=notification.id,
                    channel=ChannelType(channel),
                    attempt_number=attempt
                )
                db.add(attempt_record)
                db.commit()

                # Пытаемся отправить
                success = self._send_via_channel(notification, user, channel)
                
                if success:
                    attempt_record.status = AttemptStatus.SUCCESS
                    attempt_record.sent_at = datetime.utcnow()
                    db.commit()
                    logger.info(f"Successfully sent notification {notification.id} via {channel}")
                    return True
                else:
                    attempt_record.status = AttemptStatus.FAILED
                    attempt_record.error_message = f"Failed to send via {channel}"
                    db.commit()
                    
            except Exception as e:
                attempt_record.status = AttemptStatus.FAILED
                attempt_record.error_message = str(e)
                db.commit()
                logger.error(f"Error sending notification {notification.id} via {channel}: {e}")

        return False

    def _send_via_channel(self, notification: Notification, user: User, channel: str) -> bool:
        """Отправляет уведомление через конкретный канал"""
        try:
            if channel == "email":
                return self.email_service.send(
                    to_email=user.email,
                    subject=notification.subject or "Уведомление",
                    content=notification.content
                )
            elif channel == "sms":
                return self.sms_service.send(
                    to_phone=user.phone,
                    message=notification.content
                )
            elif channel == "telegram":
                return self.telegram_service.send(
                    chat_id=user.telegram_id,
                    message=notification.content
                )
        except Exception as e:
            logger.error(f"Error in {channel} service: {e}")
            return False

    def _mark_notification_sent(self, db: Session, notification: Notification):
        """Отмечает уведомление как отправленное"""
        notification.status = NotificationStatus.SENT
        notification.sent_at = datetime.utcnow()
        db.commit()

    def _mark_notification_failed(self, db: Session, notification: Notification):
        """Отмечает уведомление как неудачное"""
        notification.status = NotificationStatus.FAILED
        db.commit()

    def get_notification_status(self, db: Session, notification_id: int) -> Optional[Notification]:
        """Получает статус уведомления"""
        return db.query(Notification).filter(Notification.id == notification_id).first()

    def get_user_notifications(self, db: Session, user_id: int, limit: int = 50) -> List[Notification]:
        """Получает историю уведомлений пользователя"""
        return db.query(Notification).filter(
            Notification.user_id == user_id
        ).order_by(Notification.created_at.desc()).limit(limit).all() 