"""
Celery конфигурация для фоновых задач
"""
from celery import Celery
import os

redis_url = os.getenv("REDIS_URL", "redis://localhost:6379/0")

# Создать Celery инстанс
celery_app = Celery(
    "objects_moscow_pro",
    broker=redis_url,
    backend=redis_url
)

# Конфигурация
celery_app.conf.update(
    task_serializer='json',
    accept_content=['json'],
    result_serializer='json',
    timezone='Europe/Moscow',
    enable_utc=True,
    task_track_started=True,
    task_time_limit=30 * 60,  # 30 минут
    beat_schedule={
        'update-data-daily': {
            'task': 'app.tasks.update_objects_data',
            'schedule': 60 * 60 * 24,  # Каждые 24 часа
        },
    }
)

# Авто-регистрация задач
celery_app.autodiscover_tasks(['app'])

@celery_app.task(bind=True)
def debug_task(self):
    """Тестовая задача"""
    print(f'Request: {self.request!r}')