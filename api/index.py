"""
Vercel entrypoint для Flask приложения
"""
import sys
import os

# Добавляем путь к backend в sys.path
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'backend'))

# Импортируем Flask приложение
from app import app

# Экспортируем app для Vercel
# Vercel автоматически найдет переменную 'app'
__all__ = ['app']

