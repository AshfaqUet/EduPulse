import os
from celery import Celery

REDIS_BROKER = os.getenv("REDIS_BROKER_URL", "redis://localhost:6379/0")

celery_app = Celery("worker", broker=REDIS_BROKER, backend=REDIS_BROKER)


celery_app.conf.task_routes = {
    "app.tasks.notifications.*": {"queue": "notifications"},
}
