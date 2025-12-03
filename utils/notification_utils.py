def format_post_notification(title: str, date: str) -> str:
    """Шаблон ответа для измененных постов"""
    
    return f"""
<b>⚠️ ИЗМЕНЕНИЕ В ПОСТЕ ⚠️</b>

<b>🔔</b> {title}
<b>🗓</b> {date}
"""

def format_comment_notification(post_title: str, post_date: str, username: str, comment_date: str, is_edit: bool = False) -> str:
    """Шаблоны отвата для комментариев"""
    
    header = "<b>✍️ ИЗМЕНЕНИЕ В КОММЕНТАРИИ ПОД ПОСТОМ ✍️</b>" if is_edit else "<b>💬 НОВЫЙ КОММЕНТАРИЙ 💬</b>"
    return f"""
{header}
От пользователя: '{username}'
Дата: {comment_date}

Под постом: {post_title}
Дата публикации поста: {post_date}
"""