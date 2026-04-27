import os
from celery import Celery

# Set the default Django settings module for the 'celery' program.
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')

app = Celery('config', broker='redis://13.48.71.127:6379/16')
app.config_from_object('django.conf:settings', namespace='CELERY')

app.autodiscover_tasks()