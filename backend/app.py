"""
Flask приложение для обработки формы отправки ошибок в Telegram бота
"""
import os
import html
from flask import Flask, render_template, request, jsonify
from flask_cors import CORS
from dotenv import load_dotenv
from telegram_bot import send_error_to_telegram

# Загружаем переменные окружения
load_dotenv()

# Определяем пути к шаблонам и статическим файлам
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
TEMPLATE_DIR = os.path.join(BASE_DIR, '..', 'frontend', 'templates')
STATIC_DIR = os.path.join(BASE_DIR, '..', 'frontend', 'static')

app = Flask(__name__, 
            template_folder=TEMPLATE_DIR,
            static_folder=STATIC_DIR)
CORS(app)

# Конфигурация
TELEGRAM_BOT_TOKEN = os.getenv('TELEGRAM_BOT_TOKEN')
TELEGRAM_CHAT_ID = os.getenv('TELEGRAM_CHAT_ID')


@app.route('/')
def index():
    """Главная страница с формой"""
    return render_template('index.html')


@app.route('/api/submit-error', methods=['POST'])
def submit_error():
    """API endpoint для отправки ошибки в Telegram"""
    try:
        data = request.get_json()
        
        # Валидация данных
        required_fields = ['name', 'email', 'error_description']
        for field in required_fields:
            if not data.get(field):
                return jsonify({
                    'success': False,
                    'message': f'Поле {field} обязательно для заполнения'
                }), 400
        
        # Экранируем пользовательские данные для безопасного HTML
        name = html.escape(str(data['name']))
        email = html.escape(str(data['email']))
        error_desc = html.escape(str(data['error_description']))
        
        # Формируем сообщение для Telegram
        message = f"""🚨 <b>Новая техническая ошибка</b>

👤 <b>Пользователь:</b> {name}
📧 <b>Email:</b> {email}
📝 <b>Описание ошибки:</b>
{error_desc}"""
        
        # Дополнительные поля (опционально)
        if data.get('page_url'):
            page_url = html.escape(str(data['page_url']))
            message += f"\n🔗 <b>Страница:</b> {page_url}"
        
        if data.get('browser_info'):
            browser_info = html.escape(str(data['browser_info']))
            message += f"\n🌐 <b>Браузер:</b> {browser_info}"
        
        if data.get('priority'):
            priority_emoji = {'low': '🟢', 'medium': '🟡', 'high': '🔴'}.get(data['priority'], '⚪')
            priority_text = html.escape(str(data['priority']))
            message += f"\n{priority_emoji} <b>Приоритет:</b> {priority_text}"
        
        # Отправляем в Telegram
        success = send_error_to_telegram(
            bot_token=TELEGRAM_BOT_TOKEN,
            chat_id=TELEGRAM_CHAT_ID,
            message=message
        )
        
        if success:
            return jsonify({
                'success': True,
                'message': 'Ошибка успешно отправлена!'
            }), 200
        else:
            return jsonify({
                'success': False,
                'message': 'Ошибка при отправке сообщения в Telegram'
            }), 500
            
    except Exception as e:
        return jsonify({
            'success': False,
            'message': f'Внутренняя ошибка сервера: {str(e)}'
        }), 500


@app.route('/health', methods=['GET'])
def health():
    """Health check endpoint"""
    return jsonify({'status': 'ok'}), 200


if __name__ == '__main__':
    # Проверяем наличие необходимых переменных окружения
    if not TELEGRAM_BOT_TOKEN or not TELEGRAM_CHAT_ID:
        print("⚠️  ВНИМАНИЕ: TELEGRAM_BOT_TOKEN и TELEGRAM_CHAT_ID должны быть установлены!")
        print("   Создайте файл .env на основе config/.env.example")
    
    app.run(debug=True, host='0.0.0.0', port=5000)

