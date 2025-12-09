@echo off
chcp 65001 >nul
title Telegram Bot Backend

echo ========================================
echo   Запуск Telegram Bot Backend
echo ========================================
echo.

REM Проверка наличия Python
python --version >nul 2>&1
if errorlevel 1 (
    echo [ОШИБКА] Python не найден!
    echo.
    echo Убедитесь, что Python установлен и добавлен в PATH.
    echo Попробуйте: python3 --version или py --version
    echo.
    pause
    exit /b 1
)

echo [OK] Python найден
python --version

REM Переход в папку backend
cd /d "%~dp0backend"
if errorlevel 1 (
    echo [ОШИБКА] Не удалось перейти в папку backend!
    echo Убедитесь, что файл находится в корне проекта.
    echo.
    pause
    exit /b 1
)

echo [OK] Переход в папку backend выполнен
echo.

REM Проверка наличия app.py
if not exist "app.py" (
    echo [ОШИБКА] Файл app.py не найден!
    echo Убедитесь, что вы находитесь в правильной папке.
    echo.
    pause
    exit /b 1
)

REM Проверка наличия .env файла (в корне проекта)
cd /d "%~dp0"
if exist ".env" (
    echo [OK] Файл .env найден
) else (
    echo [ПРЕДУПРЕЖДЕНИЕ] Файл .env не найден!
    echo Приложение может не работать без настроек Telegram.
    echo.
)
cd backend

echo.
echo ========================================
echo   Запуск Flask приложения...
echo ========================================
echo.
echo Приложение будет доступно по адресу:
echo   http://localhost:5000
echo.
echo Для остановки нажмите Ctrl+C
echo ========================================
echo.

REM Запуск приложения
python app.py

REM Если приложение завершилось с ошибкой
if errorlevel 1 (
    echo.
    echo ========================================
    echo [ОШИБКА] Приложение завершилось с ошибкой!
    echo ========================================
    echo.
    echo Возможные причины:
    echo - Не установлены зависимости (pip install -r requirements.txt)
    echo - Неправильно настроен файл .env
    echo - Порт 5000 уже занят
    echo.
    pause
    exit /b 1
)

pause

