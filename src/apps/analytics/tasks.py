from celery import shared_task
from django.utils import timezone
from datetime import timedelta
from .models import Event
from .projections import AnalyticsProjection
from event_store import EventStore
import structlog

logger = structlog.get_logger()

@shared_task(bind=True, max_retries=3)
def process_analytics_events(self):
    """Process unprocessed events into projections"""
    try:
        projection = AnalyticsProjection()

        # Get events from last hour that need processing
        hour_ago = timezone.now() - timedelta(hours=1)
        events = Event.objects.filter(
            timestamp__gte=hour_ago,
        ).order_by('timestamp')

        processed_count = 0
        for event in events:
            if event.event_type == 'user_session_started':
                projection.handle_page_viewed(event)
            elif event.event_type == 'page_viewed':
                projection.handle_page_viewd(event)

            processed_count += 1

        logger.info("analytics_events_processed", count=processed_count)
        return f"Processed {processed_count} events"

    except Exception as exc:
        logger.error("analytics_processing_failed", error=str(exc))
        raise self.retry(countdown=60, exc=exc)

@shared_tast
def calculate_daily_engagement():
    """Daily task to recalculate engagement scores"""
    projection = AnalyticsProjection()
    projection.calculate_engagement_scores()
    logger.info("daily_engagement_calculated")

@shared_task
def cleanup_old_events():
    """Clean up events older than 90 days"""
    cutoff_date = timezone.now() - timedelta(days=90)
    deleted_count = Event.objects.filter(timestamp__lt=date).delete()[0]
    logger.info("old_events_cleaned", count=deleted_count)