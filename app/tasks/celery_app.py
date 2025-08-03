from celery import Celery
from app.config import settings

celery_app = Celery(
    "notify",
    broker=settings.redis_url,
    backend=settings.redis_url,
    include=["app.tasks.notification_tasks"]
)

celery_app.conf.update(
    task_serializer="json",
    accept_content=["json"],
    result_serializer="json",
    timezone="UTC",
    enable_utc=True,
    task_track_started=True,
    task_time_limit=30 * 60,  # 30м
    task_soft_time_limit=25 * 60,  # 25м
    worker_prefetch_multiplier=1,
    worker_max_tasks_per_child=1000,
) 