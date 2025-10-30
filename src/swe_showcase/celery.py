import os
from celery import Celery
from django.conf import settings

os.environ.setdefault('DEFAULT_SETTINGS_MODUEL', 'swe_showcase.settings')

app = Celery('swe_showcase')
app.config_from_object('django.conf:settings', namespace='CELERY')
app.autodiscover_tasks()

@app.task(bind=True)
def debug_task(self):
    print(f'Request: {self.request!r}')