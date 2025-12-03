from pyrogram import Client
from pyrogram.enums import ParseMode
import asyncio
from config.settings import NOTIFICATION_GROUP_ID

class NotificationService:
    """Класс для отправки уведомлений в телеграмм"""
    # соответствует концепции singleton, в классе должна содержаться бизнес-логика проекта,
    # завязанная на уведомлениях
    
    _instance = None
    
    _client: Client = None
    
    def __init__(self, client: Client):
        if self._instance:
            return
        self._client = client
        
    async def send_with_retry(
        self,
        text: str,
        max_retries: int = 5
    ) -> bool:
        
        for attempt in range(1, max_retries + 1):
            try:
                await self._client.send_message(
                    chat_id=NOTIFICATION_GROUP_ID, 
                    text=text, 
                    parse_mode=ParseMode.HTML
                )
                return True
            except ValueError as e:
                if "Peer id invalid" in str(e) and attempt < max_retries:
                    try:
                        # Восстанавливаем кэш
                        await self._client.get_chat(NOTIFICATION_GROUP_ID)
                        await asyncio.sleep(0.3)
                    except:
                        pass
                else:
                    print(f"Ошибка: {e}")
                    return False
                    
            except Exception as e:
                print(f"Ошибка отправки: {e}", exc_info=True)
                return False
        
        return False