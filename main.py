from pyrogram import Client
from config.settings import API_ID, API_HASH, BOT_TOKEN, DISCUSSION_GROUP_ID
from handlers import register_message_handlers
import asyncio
import signal

async def main():
    """Основная функция запуска приложения"""
    
    app = Client(
        "notification_bot",
        api_id=API_ID,
        api_hash=API_HASH,
        bot_token=BOT_TOKEN,
        workdir="sessions"
    )
    
    
    # инициализируем все обработчики
    register_message_handlers(app)
    
    stop_event = asyncio.Event()
    
    def signal_handler(sig, frame):
        print("\nПолучен сигнал завершения, бот останавливается...")
        stop_event.set()
    
    signal.signal(signal.SIGINT, signal_handler)
        
    async with app:
        try:
            chat = await app.get_chat(DISCUSSION_GROUP_ID)
            print(f"✅ Успешно подключен к чату: {chat.title}")
        except Exception as e:
            print(f"❌ Ошибка подключения к чату {DISCUSSION_GROUP_ID}: {e}")
            return
        
        print(f"Бот {app.name} запущен и слушает события...")
        print("Нажмите Ctrl+C для остановки...")
        await stop_event.wait()
        
if __name__ == "__main__":
    """Точка входа"""
    
    asyncio.run(main())