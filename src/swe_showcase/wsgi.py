import os
from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODUEL', 'swe_showcase.settings')

application = get_wsgi_application()