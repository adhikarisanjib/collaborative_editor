import os

from celery import Celery
from celery.schedules import crontab, timedelta
from django.conf import settings

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "project.settings")
app = Celery("project")
app.conf.update(timezone="Asia/Kathmandu")
app.config_from_object("django.conf:settings", namespace="CELERY")
app.autodiscover_tasks(lambda: settings.INSTALLED_APPS)

app.conf.beat_schedule = {
    "sync_redis_to_db": {
        "task": "editor.tasks.sync_redis_to_db",
        "schedule": timedelta(seconds=10),
        "args": ("Hello from Celery",),
    },
}
