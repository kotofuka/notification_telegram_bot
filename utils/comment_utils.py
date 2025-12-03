from pyrogram.types import Message

def extract_comment_metadata(message: Message) -> tuple:
    """Функция изъятия данных из текста комментария"""
    
    username = None
        
    if message.from_user:
        username = message.from_user.username
    elif message.sender_chat:
        username = message.sender_chat.username or message.sender_chat.title
        
    return (username, message.date)