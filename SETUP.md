# 🚀 Настройка и запуск Notification Service

## ✅ Что уже настроено

- ✅ **PostgreSQL** - база данных запущена и настроена
- ✅ **Redis** - кэш и очереди запущены
- ✅ **Виртуальное окружение** - все зависимости установлены
- ✅ **База данных** - таблицы созданы и настроены
- ✅ **Приложение** - API работает на http://localhost:8000

## 🎯 Текущий статус

**Приложение полностью работает!**

- 🌐 **API**: http://localhost:8000
- 📚 **Документация**: http://localhost:8000/docs
- ❤️ **Health Check**: http://localhost:8000/health

## 🔧 Настройка переменных окружения

Файл `.env` уже создан с базовыми настройками. Для полной функциональности настройте:

### Email (SMTP)
```env
SMTP_HOST=smtp.gmail.com
SMTP_PORT=587
SMTP_USER=your-email@gmail.com
SMTP_PASSWORD=your-app-password
```

### SMS (Twilio)
```env
TWILIO_ACCOUNT_SID=your-account-sid
TWILIO_AUTH_TOKEN=your-auth-token
TWILIO_PHONE_NUMBER=+1234567890
```

### Telegram
```env
TELEGRAM_BOT_TOKEN=your-bot-token
```

## 🚀 Запуск приложения

### 1. Активировать виртуальное окружение
```bash
source venv/bin/activate
```

### 2. Запустить API сервер
```bash
uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```

### 3. Запустить Celery worker (в отдельном терминале)
```bash
source venv/bin/activate && celery -A app.tasks.celery_app worker --loglevel=info
```

## 🧪 Тестирование API

### Создание пользователя
```bash
curl -X POST "http://localhost:8000/api/users/" \
  -H "Content-Type: application/json" \
  -d '{
    "email": "Vovango2610@gmail.com",
    "name": "pudge",
    "phone": "+79001234567",
    "telegram_id": "1055097250"
  }'
```

### Отправка уведомления
```bash
curl -X POST "http://localhost:8000/api/notifications/" \
  -H "Content-Type: application/json" \
  -d '{
    "user_id": 1,
    "subject": "Тестовое уведомление",
    "content": "Привет! Это тестовое уведомление.",
    "priority": 1
  }'
```

### Проверка статуса
```bash
curl http://localhost:8000/api/notifications/1
```

## 📊 Мониторинг

- 🟢 **Зеленый** - успешная отправка
- 🔴 **Красный** - ошибки
- 🟡 **Желтый** - предупреждения и fallback

## 🔗 Полезные ссылки

- **API Documentation**: http://localhost:8000/docs
- **Health Check**: http://localhost:8000/health
- **OpenAPI Schema**: http://localhost:8000/openapi.json

## 🛠️ Устранение неполадок

### Если PostgreSQL не запускается
```bash
sudo systemctl start postgresql
sudo systemctl enable postgresql
```

### Если Redis не запускается
```bash
sudo systemctl start valkey
sudo systemctl enable valkey
```

### Если приложение не запускается
```bash
# Проверить логи
tail -f /var/log/postgresql/postgresql-*.log

# Перезапустить сервисы
sudo systemctl restart postgresql
sudo systemctl restart valkey
```

## 🎉 Готово!

Ваше приложение полностью настроено и готово к использованию! 