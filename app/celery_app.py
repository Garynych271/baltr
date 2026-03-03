import os
from celery import Celery

celery_app = Celery(
    "coach_bot",
    broker=os.getenv("CELERY_BROKER_URL", "redis://redis:6379/0"),
    include=["app.tasks"]
)

celery_app.conf.update(
    task_acks_late=True,
    worker_prefetch_multiplier=1,
    task_ignore_result=True
)