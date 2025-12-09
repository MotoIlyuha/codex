# Система отправки технических ошибок в Telegram

Монорепо проект на Python для отправки сообщений о технических ошибках от пользователей в Telegram бота.

## Структура проекта

```
.
├── backend/              # Backend приложение (Flask)
│   ├── app.py           # Основное Flask приложение
│   ├── telegram_bot.py  # Модуль для работы с Telegram API
│   └── __init__.py
├── frontend/            # Frontend (HTML, CSS, JS)
│   ├── templates/       # HTML шаблоны
│   │   └── index.html
│   └── static/          # Статические файлы
│       ├── css/
│       │   └── style.css
│       └── js/
│           └── main.js
├── config/              # Конфигурационные файлы
│   └── .env.example     # Пример файла с переменными окружения
├── requirements.txt     # Зависимости Python
└── README.md           # Документация
```

## Установка и настройка

### 1. Установка зависимостей

```bash
pip install -r requirements.txt
```

### 2. Настройка Telegram бота

1. Создайте бота через [@BotFather](https://t.me/BotFather) в Telegram
2. Получите токен бота
3. Узнайте свой `chat_id` через [@userinfobot](https://t.me/userinfobot) в Telegram

### 3. Настройка переменных окружения

Создайте файл `.env` в корне проекта на основе `config/.env.example`:

```bash
cp config/.env.example .env
```

Заполните файл `.env`:

```
TELEGRAM_BOT_TOKEN=ваш_токен_бота
TELEGRAM_CHAT_ID=ваш_chat_id
```

## Запуск приложения

```bash
cd backend
python app.py
```

Приложение будет доступно по адресу: http://localhost:5000

## Использование

1. Откройте браузер и перейдите на http://localhost:5000
2. Заполните форму с информацией об ошибке:
   - Имя пользователя (обязательно)
   - Email (обязательно)
   - Описание ошибки (обязательно)
   - URL страницы (опционально)
   - Приоритет (низкий/средний/высокий)
3. Нажмите "Отправить"
4. Сообщение будет отправлено в указанный Telegram чат

## API Endpoints

### POST /api/submit-error

Отправка ошибки в Telegram.

**Тело запроса (JSON):**
```json
{
  "name": "Иван Иванов",
  "email": "ivan@example.com",
  "error_description": "Описание ошибки",
  "page_url": "https://example.com/page",
  "browser_info": "Chrome 120",
  "priority": "medium"
}
```

**Ответ:**
```json
{
  "success": true,
  "message": "Ошибка успешно отправлена!"
}
```

### GET /health

Проверка работоспособности сервера.

## Технологии

- **Backend**: Flask (Python)
- **Frontend**: HTML, CSS, JavaScript
- **Telegram API**: requests для отправки сообщений
- **Конфигурация**: python-dotenv

## Лицензия

MIT

