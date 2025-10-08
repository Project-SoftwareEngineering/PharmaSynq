from celery import Celery
from celery.schedules import crontab
import os
from dotenv import load_dotenv

load_dotenv()

# Create Celery instance
celery_app = Celery(
    "pharmacy_system",
    broker=os.getenv("REDIS_URL", "redis://localhost:6379"),
    backend=os.getenv("REDIS_URL", "redis://localhost:6379"),
    include=['app.tasks']
)

# Configure Celery
celery_app.conf.update(
    task_serializer='json',
    accept_content=['json'],
    result_serializer='json',
    timezone='UTC',
    enable_utc=True,
    task_track_started=True,
    task_acks_late=True,
    worker_prefetch_multiplier=1,
    result_expires=3600,
)

# Schedule periodic tasks
celery_app.conf.beat_schedule = {
    'check-expiry-notifications': {
        'task': 'app.tasks.check_expiry_notifications',
        'schedule': crontab(hour=9, minute=0, day_of_week=0),  # Every Sunday at 9 AM
    },
    'check-low-stock-notifications': {
        'task': 'app.tasks.check_low_stock_notifications',
        'schedule': crontab(hour=8, minute=0),  # Every day at 8 AM
    },
    'update-expiry-status': {
        'task': 'app.tasks.update_expiry_status',
        'schedule': crontab(hour=0, minute=0),  # Every day at midnight
    },
}