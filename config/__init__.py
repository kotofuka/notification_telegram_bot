"""
Конфигурационный пакет бота.
Экспортирует все константы и настройки приложения.
"""

from .settings import (
    API_ID,
    API_HASH,
    BOT_TOKEN,
    DISCUSSION_GROUP_ID,
    NOTIFICATION_GROUP_ID
)

__all__ = [
    'API_ID',
    'API_HASH',
    'BOT_TOKEN',
    'DISCUSSION_GROUP_ID',
    'NOTIFICATION_GROUP_ID'
]