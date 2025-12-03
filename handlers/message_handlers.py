# импорты
from pyrogram import Client, filters
from pyrogram.types import Message
from config.settings import DISCUSSION_GROUP_ID
from utils import extract_post_metadata, extract_comment_metadata, format_post_notification, format_comment_notification
from services import NotificationService
# основная часть
notificationService = None

async def handle_edit_post(client: Client, message: Message):
    """Функция обработки измененных постов"""
    
    title, data = extract_post_metadata(message)
    
    text_notification = format_post_notification(title, data)
    
    await notificationService.send_with_retry(text_notification)    
    
async def handle_new_comment(client: Client, message: Message, is_edit: bool = False):
    """Фунцкция обработки комментариев"""
    
    post_id = message.reply_to_message_id

    try:
        post = await client.get_messages(chat_id=DISCUSSION_GROUP_ID, message_ids=post_id)
        post_title, post_data = extract_post_metadata(post)
        
        username, date = extract_comment_metadata(message)
        
        text_notification = format_comment_notification(post_title, post_data, username, date, is_edit)
    
        await notificationService.send_with_retry(text_notification)
    except Exception as e:
        print(f"Ошибка: {e}")

async def handle_new_message(client: Client, message: Message):
    """Обработчик новых сообщений в канале"""
    
    if message.reply_to_message_id is None:
        return
    else:
        await handle_new_comment(client, message)

async def handle_edit_message(client: Client, message: Message):
    """Обработчик измененных сообщений"""
    
    if message.reply_to_message_id is None:
        await handle_edit_post(client, message)
    else:
        await handle_new_comment(client, message, is_edit=True)
        

def register_message_handlers(app: Client):
    """"Инициализация всех обработчиков событий"""
    global notificationService
    notificationService = NotificationService(app)
    app.on_message(filters.chat(DISCUSSION_GROUP_ID))(handle_new_message)
    app.on_edited_message(filters.chat(DISCUSSION_GROUP_ID))(handle_edit_message)
    
    print(f"Обработчики событий для постов были инициализированы")