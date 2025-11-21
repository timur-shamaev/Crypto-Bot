# 💱 Crypto-bot — Telegram бот-конвертер валют

Проект Telegram-бота, который конвертирует валюты в реальном времени.

## 📌 Возможности

- Конвертация валют EUR, USD, RUB
- Команды `/start`, `/help`, `/values`
- Обработка ошибок (APIException)
- Запросы к API exchangerate.host
- Настоящий токен хранится локально (config.py)

## 🚀 Запуск

```bash
python -m venv venv  
venv\Scripts\activate  
pip install -r requirements.txt  
python app.py
