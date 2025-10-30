from celery import shared_task
from django.utils import timezone
from datetime import timedelta
from .models import Notification, RealTimeEvent
from .services import NotificationService
import structlog

logger = structlog.get_logger()

@shared_task
def send_delayed_notification(user_id: str, title: str, message: str, priority: str = 'medium'):
    """Send notification after delay (useful for reminders)"""
    NotificationService.send_notification(
        user_id=user_id,
        title=title,
        message=message,
        priority=priority
    )

@shared_task
def cleanup_old_notifications():
    """Clean up read notifications older than 30 days"""
    cutoff_date = timezone.now() - timedelta(days=30)
    deleted_count = Notification.objects.filter(
        is_read=True,
        read_at__lt=cutoff_date
    ).delete()[0]
    
    logger.info("old_notifications_cleaned", count=deleted_count)

@shared_task
def send_engagement_notifications():
    """Send engagement-based notifications"""
    from apps.analytics.models import UserAnalytics
    
    # Find users with low engagement
    low_engagement_users = UserAnalytics.objects.filter(
        engagement_score__lt=2.0,
        last_activity__gte=timezone.now() - timedelta(days=7)
    )
    
    for analytics in low_engagement_users:
        NotificationService.send_notification(
            user_id=str(analytics.user.id),
            title="We miss you!",
            message="Check out what's new since your last visit.",
            priority="low",
            data={"type": "engagement", "score": analytics.engagement_score}
        )