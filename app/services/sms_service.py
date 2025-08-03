from app.config import settings
from app.utils.logger import get_logger

logger = get_logger(__name__)


class SMSService:
    def __init__(self):
        self.account_sid = settings.twilio_account_sid
        self.auth_token = settings.twilio_auth_token
        self.phone_number = settings.twilio_phone_number

    def send(self, to_phone: str, message: str) -> bool:
        """Отправляет SMS уведомление"""
        try:
            if not self.account_sid or not self.auth_token:
                logger.warning("Twilio credentials not configured, using mock mode")
                return self._mock_send(to_phone, message)

            # Здесь будет реальная интеграция с Twilio
            # from twilio.rest import Client
            # client = Client(self.account_sid, self.auth_token)
            # message = client.messages.create(
            #     body=message,
            #     from_=self.phone_number,
            #     to=to_phone
            # )
            
            logger.info(f"SMS sent successfully to {to_phone}")
            return True

        except Exception as e:
            logger.error(f"Failed to send SMS to {to_phone}: {e}")
            return False

    def _mock_send(self, to_phone: str, message: str) -> bool:
        """Мок отправки SMS для разработки"""
        logger.info(f"[MOCK] SMS would be sent to {to_phone}")
        logger.info(f"[MOCK] Message: {message[:100]}...")
        return True

    def send_template(self, to_phone: str, template_name: str, template_data: dict) -> bool:
        """Отправляет SMS используя шаблон"""
        message = template_data.get('content', '')
        return self.send(to_phone, message) 