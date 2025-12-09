// Автоматическое определение информации о браузере
document.addEventListener('DOMContentLoaded', function() {
    const browserInfoInput = document.getElementById('browser_info');
    if (browserInfoInput) {
        const browserInfo = `${navigator.userAgent.split(' ').slice(-2).join(' ')}`;
        browserInfoInput.value = browserInfo || navigator.userAgent.substring(0, 50);
    }
    
    // Обработка формы
    const form = document.getElementById('errorForm');
    const submitBtn = document.getElementById('submitBtn');
    const messageDiv = document.getElementById('message');
    
    form.addEventListener('submit', async function(e) {
        e.preventDefault();
        
        // Скрываем предыдущие сообщения
        messageDiv.style.display = 'none';
        messageDiv.className = 'message';
        
        // Отключаем кнопку и показываем загрузку
        submitBtn.disabled = true;
        const btnText = submitBtn.querySelector('.btn-text');
        const btnLoader = submitBtn.querySelector('.btn-loader');
        btnText.style.display = 'none';
        btnLoader.style.display = 'inline-block';
        
        // Собираем данные формы
        const formData = {
            name: document.getElementById('name').value.trim(),
            email: document.getElementById('email').value.trim(),
            error_description: document.getElementById('error_description').value.trim(),
            page_url: document.getElementById('page_url').value.trim(),
            browser_info: document.getElementById('browser_info').value.trim(),
            priority: document.getElementById('priority').value
        };
        
        try {
            const response = await fetch('/api/submit-error', {
                method: 'POST',
                headers: {
                    'Content-Type': 'application/json'
                },
                body: JSON.stringify(formData)
            });
            
            const data = await response.json();
            
            if (data.success) {
                // Показываем сообщение об успехе
                messageDiv.textContent = data.message;
                messageDiv.className = 'message success';
                messageDiv.style.display = 'block';
                
                // Очищаем форму
                form.reset();
                
                // Автоматически скрываем сообщение через 5 секунд
                setTimeout(() => {
                    messageDiv.style.display = 'none';
                }, 5000);
            } else {
                // Показываем сообщение об ошибке
                messageDiv.textContent = data.message || 'Произошла ошибка при отправке';
                messageDiv.className = 'message error';
                messageDiv.style.display = 'block';
            }
        } catch (error) {
            console.error('Ошибка:', error);
            messageDiv.textContent = 'Ошибка соединения с сервером. Попробуйте позже.';
            messageDiv.className = 'message error';
            messageDiv.style.display = 'block';
        } finally {
            // Включаем кнопку обратно
            submitBtn.disabled = false;
            btnText.style.display = 'inline';
            btnLoader.style.display = 'none';
        }
    });
});

