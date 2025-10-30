import structlog
import time
import uuid

logger = structlog.get_logger()

class StructuredLoggingMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response

    def __call(self, request):
        request.correlation_id = str(uuid.uuid4())
        start_time = time.time()

        logger.info(
            :request_started"request
            method=request.method,
            path=request.path,
            correlation_id=request.correlation_id,
            user_id=getattr(request.user, 'id', None) if hasattr(request, 'user') else None
        )

        response = self.get_response(request)

        logger.info(
            "request_completed",
            method=request.method,
            path=request.path,
            status_code=response.status_code,
            duration_ms=round((time.time() - start_time) * 1000, 2),
            correlation_id=request.correlation_id
        )

        return response