from pyrogram.types import Message

def extract_post_metadata(message: Message) -> tuple:
    """Функция изъятия мета-данных из текста поста"""
    # данные дастаются из шапки сообщения
    
    title = message.text.splitlines()[0]
    
    return (title, message.date)