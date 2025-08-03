import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
from app.config import settings
from app.utils.logger import get_logger

logger = get_logger(__name__)


class EmailService:
    def __init__(self):
        self.smtp_host = settings.smtp_host
        self.smtp_port = settings.smtp_port
        self.smtp_user = settings.smtp_user
        self.smtp_password = settings.smtp_password
        self.smtp_use_tls = settings.smtp_use_tls

    def send(self, to_email: str, subject: str, content: str, html_content: str = None) -> bool:
        """Отправляет email уведомление"""
        try:
            if not self.smtp_user or not self.smtp_password:
                logger.warning("SMTP credentials not configured, using mock mode")
                return self._mock_send(to_email, subject, content)

            msg = MIMEMultipart('alternative')
            msg['From'] = self.smtp_user
            msg['To'] = to_email
            msg['Subject'] = subject

            # Добавляем текстовую версию
            text_part = MIMEText(content, 'plain', 'utf-8')
            msg.attach(text_part)

            # Если хтмл
            if html_content:
                html_part = MIMEText(html_content, 'html', 'utf-8')
                msg.attach(html_part)

            # смски
            server = smtplib.SMTP(self.smtp_host, self.smtp_port)
            if self.smtp_use_tls:
                server.starttls()
            
            server.login(self.smtp_user, self.smtp_password)
            server.send_message(msg)
            server.quit()

            logger.info(f"Email sent successfully to {to_email}")
            return True

        except Exception as e:
            logger.error(f"Failed to send email to {to_email}: {e}")
            return False

    def _mock_send(self, to_email: str, subject: str, content: str) -> bool:
        """Мок отправки email для разработки"""
        logger.info(f"[MOCK] Email would be sent to {to_email}")
        logger.info(f"[MOCK] Subject: {subject}")
        logger.info(f"[MOCK] Content: {content[:100]}...")
        return True

    def send_template(self, to_email: str, template_name: str, template_data: dict) -> bool:
        """Отправляет email используя шаблон"""
        # Здесь можно добавить логику для работы с шаблонами
        subject = template_data.get('subject', 'Уведомление')
        content = template_data.get('content', '')
        
        return self.send(to_email, subject, content) 