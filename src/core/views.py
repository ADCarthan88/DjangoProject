from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import AllowAny
from django.db import connection
from django.core.cache import cache
import redis
class HealthCheckView(APIView):
    permission_classes = [AllowAny]

    def get(self, request):
        checks = {
            'database': self_check_database(),
            'cache': self._check_cache(),
            'redis': self._check_redis(),
        }

        status = 'healthy' if all(checks.values()) else 'unhealthy'

        return Response({
            'status': status,
            'checks': checks,
            'version': '1.0.0'
        })
    
    def _check_database(self):
        try:
            with connection.cursor() as cursor:
                cursor.execute("SELECT 1")
                return True
        except:
            return False
        
    def _check_cache(self):
        try:
            cache.set('health_check', 'ok', 30)
            return cache.get('health_check') == 'ok'
        except:
            return False
        
    def _check_redis(self):
            try:
                r = redis.Redis.from_url('redis://localhost:6379/0')
                r.ping()
                return True
            except:
                return False