# core/celery.py
import os
from celery import Celery

# 1. Set the default Django settings module so Celery knows where to find our configs
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'core.settings')

# 2. Create the actual Celery application instance
app = Celery('core')

# 3. Tell Celery to read all configurations from Django's settings.py
# The namespace='CELERY' means all celery-related settings must start with CELERY_
app.config_from_object('django.conf:settings', namespace='CELERY')

# 4. Tell Celery to automatically look for a 'tasks.py' file in all our registered apps
app.autodiscover_tasks()