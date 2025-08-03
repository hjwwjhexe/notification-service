import httpx
from app.config import settings
from app.utils.logger import get_logger

logger = get_logger(__name__)


class TelegramService:
    def __init__(self):
        self.bot_token = settings.telegram_bot_token
        self.api_url = "https://api.telegram.org/bot{}/sendMessage"

    def send(self, chat_id: str, message: str) -> bool:
        """Отправляет Telegram уведомление"""
        try:
            if not self.bot_token:
                logger.warning("Telegram bot token not configured, using mock mode")
                return self._mock_send(chat_id, message)

            url = self.api_url.format(self.bot_token)
            data = {
                "chat_id": chat_id,
                "text": message,
                "parse_mode": "HTML"
            }

            with httpx.Client() as client:
                response = client.post(url, json=data)
                response.raise_for_status()

            logger.info(f"Telegram message sent successfully to {chat_id}")
            return True

        except Exception as e:
            logger.error(f"Failed to send Telegram message to {chat_id}: {e}")
            return False

    def _mock_send(self, chat_id: str, message: str) -> bool:
        """Мок отправки Telegram для разработки"""
        logger.info(f"[MOCK] Telegram message would be sent to {chat_id}")
        logger.info(f"[MOCK] Message: {message[:100]}...")
        return True

    def send_template(self, chat_id: str, template_name: str, template_data: dict) -> bool:
        """Отправляет Telegram используя шаблон"""
        message = template_data.get('content', '')
        return self.send(chat_id, message) 