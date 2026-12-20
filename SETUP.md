# Локальный запуск

Нужны Python 3.11, работающий Redis и пустая база PostgreSQL для разработки. Команды выполняются из корня проекта в Linux или macOS.

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
cp -n env.example .env
```

В локальном файле `.env` укажите DATABASE_URL и REDIS_URL. Заполните поля используемых каналов. SMTP нужен для почты, Twilio для SMS, TELEGRAM_BOT_TOKEN для Telegram. Не добавляйте этот файл в Git.

## API и обработчик

В первом терминале запустите API. При импорте приложение создаёт отсутствующие таблицы, поэтому используйте отдельную тестовую базу.

```sh
python -m uvicorn app.main:app --host 127.0.0.1 --port 8000
```

Во втором терминале из того же каталога запустите обработчик очереди.

```sh
source .venv/bin/activate
python -m celery -A app.tasks.celery_app:celery_app worker --loglevel=INFO
```

## Проверка

Откройте [документацию API](http://127.0.0.1:8000/docs). Начните с GET /health. Ответ API сам по себе не подтверждает доставку сообщений. При проверке доставки используйте тестовые реквизиты и собственный адрес получателя. Сверьте статус уведомления с журналом Celery.
