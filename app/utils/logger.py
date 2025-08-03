import logging
import sys
from colorama import init, Fore, Style
from rich.logging import RichHandler
from rich.console import Console

# Инициализируем colorama для Windows
init()

console = Console()


def get_logger(name: str) -> logging.Logger:
    """Создает логгер с цветным выводом"""
    logger = logging.getLogger(name)
    
    if not logger.handlers:
        logger.setLevel(logging.INFO)
        
        # Создаем форматтер с цветами
        formatter = logging.Formatter(
            '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
        )
        
        # Хендлер для консоли с цветами
        console_handler = logging.StreamHandler(sys.stdout)
        console_handler.setFormatter(formatter)
        console_handler.setLevel(logging.INFO)
        
        # Добавляем Rich handler для красивого вывода
        rich_handler = RichHandler(
            console=console,
            show_time=True,
            show_path=False,
            markup=True
        )
        rich_handler.setLevel(logging.INFO)
        
        logger.addHandler(rich_handler)
        logger.addHandler(console_handler)
    
    return logger


def log_notification_sent(notification_id: int, channel: str, user_id: int):
    """Логирует успешную отправку уведомления"""
    logger = get_logger(__name__)
    logger.info(
        f"{Fore.GREEN}✓ Notification {notification_id} sent via {channel} to user {user_id}{Style.RESET_ALL}"
    )


def log_notification_failed(notification_id: int, channel: str, error: str):
    """Логирует неудачную отправку уведомления"""
    logger = get_logger(__name__)
    logger.error(
        f"{Fore.RED}✗ Notification {notification_id} failed via {channel}: {error}{Style.RESET_ALL}"
    )


def log_fallback_attempt(notification_id: int, from_channel: str, to_channel: str):
    """Логирует попытку fallback"""
    logger = get_logger(__name__)
    logger.warning(
        f"{Fore.YELLOW}⚠ Notification {notification_id} fallback from {from_channel} to {to_channel}{Style.RESET_ALL}"
    ) 