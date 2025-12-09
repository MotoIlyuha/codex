"""
Модуль для отправки сообщений в Telegram бота
"""
import requests
import html


def send_error_to_telegram(bot_token: str, chat_id: str, message: str) -> bool:
    """
    Отправляет сообщение в Telegram бота
    
    Args:
        bot_token: Токен Telegram бота
        chat_id: ID чата для отправки сообщений (может быть строкой или числом)
        message: Текст сообщения (поддерживает HTML)
    
    Returns:
        True если сообщение отправлено успешно, False в противном случае
    """
    if not bot_token or not chat_id:
        print("Ошибка: bot_token и chat_id обязательны")
        return False
    
    url = f"https://api.telegram.org/bot{bot_token}/sendMessage"
    
    # Убеждаемся, что chat_id - строка
    chat_id_str = str(chat_id)
    
    # Очищаем сообщение от лишних пробелов в начале
    message = message.strip()
    
    payload = {
        'chat_id': chat_id_str,
        'text': message,
        'parse_mode': 'HTML'  # Поддержка HTML форматирования
    }
    
    try:
        # Telegram API лучше работает с data= параметром
        response = requests.post(url, data=payload, timeout=10)
        
        # Проверяем ответ
        if response.status_code != 200:
            error_data = response.json() if response.text else {}
            print(f"Ошибка Telegram API (код {response.status_code}): {error_data}")
            print(f"Ответ сервера: {response.text}")
            return False
        
        result = response.json()
        if not result.get('ok', False):
            print(f"Telegram API вернул ошибку: {result.get('description', 'Неизвестная ошибка')}")
            return False
        
        return True
        
    except requests.exceptions.RequestException as e:
        print(f"Ошибка при отправке сообщения в Telegram: {e}")
        if hasattr(e, 'response') and e.response is not None:
            try:
                error_data = e.response.json()
                print(f"Детали ошибки: {error_data}")
            except:
                print(f"Текст ответа: {e.response.text}")
        return False
    except Exception as e:
        print(f"Неожиданная ошибка: {e}")
        return False

