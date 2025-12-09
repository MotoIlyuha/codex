# 🚀 Инструкция по деплою на Vercel

## ✅ Что было сделано

1. Создан файл `vercel.json` - конфигурация для Vercel
2. Создан файл `api/index.py` - entrypoint для Vercel
3. Исправлены пути к шаблонам в `backend/app.py` для работы на Vercel

## 📋 Структура файлов

```
codex/
├── api/
│   ├── __init__.py
│   └── index.py          # ← Entrypoint для Vercel
├── backend/
│   ├── app.py            # ← Flask приложение
│   └── telegram_bot.py
├── frontend/
│   ├── templates/
│   └── static/
├── vercel.json           # ← Конфигурация Vercel
└── requirements.txt
```

## 🔧 Настройка переменных окружения на Vercel

Перед деплоем нужно добавить переменные окружения в Vercel:

1. **Откройте проект в Vercel Dashboard**
2. Перейдите в **Settings** → **Environment Variables**
3. Добавьте следующие переменные:

   ```
   TELEGRAM_BOT_TOKEN=ваш_токен_бота
   TELEGRAM_CHAT_ID=ваш_chat_id
   ```

4. Выберите окружения: **Production**, **Preview**, **Development**
5. Нажмите **Save**

## 🚀 Деплой

### Через GitHub (автоматический)

1. Убедитесь, что код закоммичен и запушен в GitHub
2. Vercel автоматически задеплоит при следующем push

### Через Vercel CLI

```bash
# Установите Vercel CLI (если еще не установлен)
npm i -g vercel

# Войдите в аккаунт
vercel login

# Задеплойте
vercel

# Для продакшена
vercel --prod
```

## ✅ Проверка деплоя

После успешного деплоя:

1. Откройте URL вашего проекта (например: `https://your-project.vercel.app`)
2. Проверьте главную страницу: должна открыться форма
3. Проверьте API endpoint: `https://your-project.vercel.app/health`
   - Должен вернуть: `{"status":"ok"}`

## 🐛 Решение проблем

### Ошибка: "No flask entrypoint found"

**Решение:** Убедитесь, что файл `api/index.py` существует и правильно импортирует `app`:

```python
from app import app
```

### Ошибка: "Module not found"

**Решение:** Убедитесь, что все зависимости указаны в `requirements.txt`:

```
Flask==3.0.0
flask-cors==4.0.0
python-dotenv==1.0.0
requests==2.31.0
```

### Ошибка: "Template not found"

**Решение:** Пути к шаблонам должны быть исправлены в `backend/app.py`. Убедитесь, что используется:

```python
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
TEMPLATE_DIR = os.path.join(BASE_DIR, '..', 'frontend', 'templates')
```

### Переменные окружения не работают

**Решение:** 
1. Убедитесь, что переменные добавлены в Vercel Dashboard
2. Перезапустите деплой после добавления переменных
3. Проверьте, что имена переменных совпадают с теми, что используются в коде

## 📝 Важные замечания

1. **Файл `.env` не нужен на Vercel** - используйте Environment Variables в Dashboard
2. **Статические файлы** должны быть в папке `frontend/static/`
3. **Шаблоны** должны быть в папке `frontend/templates/`
4. **Все пути относительные** - они автоматически разрешаются на Vercel

## 🔗 Полезные ссылки

- [Vercel Flask Documentation](https://vercel.com/docs/frameworks/backend/flask)
- [Vercel Environment Variables](https://vercel.com/docs/concepts/projects/environment-variables)

---

**Готово!** Теперь ваш проект должен успешно деплоиться на Vercel! 🎉

