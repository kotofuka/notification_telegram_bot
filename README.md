# notification_telegram_bot
Проект для телеграмм-бота. Основной его функцией является уведомлять во вспомогательном чате пользователей о новом комментарии (или измененном) под постом (или об изменении в посте).

## Требования

- Docker Desktop: https://www.docker.com/products/docker-desktop/

Проверка: `docker --version` и `docker-compose --version`

## Быстрый старт

```bash
# 1. Скачай проект
git clone https://github.com/kotofuka/notification_telegram_bot.git

# 2. Создай конфиг
cp env_config/.env.example env_config/.env

# 3. Заполни env_config/.env своими данными
nano env_config/.env

# 4. Запусти
docker-compose up --build
```

## Получение данных для .env

**API_ID и API_HASH:**
1. Зайди https://my.telegram.org/apps
2. Логинись и создай приложение
3. Скопируй api_id и api_hash

**BOT_TOKEN:**
1. Напиши @BotFather в Telegram
2. Отправь `/newbot`
3. Следуй инструкциям и скопируй токен

**GROUP_ID:**
1. Создай две группы в Telegram
2. Добавь туда бота
3. ID будут выведены в логах при первом запуске

## Полезные команды

```bash
docker-compose logs -f bot          # Логи в реальном времени
docker-compose restart bot          # Перезагрузка
docker-compose down                 # Остановка
docker-compose ps                   # Статус контейнеров
```
