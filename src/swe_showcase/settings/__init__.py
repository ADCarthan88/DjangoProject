from decouple import config
from .base import *

env = config('DJANGO_ENV', default='development')

if env == 'production':
    from .production import *
elif env == 'staging':
    from .staging import *
else:
    from .development import *
