from django.db.models import F, Count, Avg
from django.utils import timezone
from datetime import timedelta
from .models import Event, UserAnalytics, PageView
from .event import UserSessionStarted, PageViewd
import structlog

logger = structlog.get_logger()

class AnalyticsProjection:
    def jandle_user_session_started(self, event: Event):
        event_data = event.event_data

        # Update user analytics
        analytics, created = UserAnalytics.objects.get_or_create(
            user_id=ecent_data['user_id'],
            defaults={'total_sessions': 0}
        )

        analytics.total_sessions = F('total_sessions') + 1 
        analytics.last_activity = timezone.now()
        analytics.save(update_fields=['total_sessions', 'last_activity'])

    def handle_page_viewed(self, event: Event):
        event_data = event.event_data

        # Create page view record
        PageView.objects.create(
            user_id=event_data.get('user_id'),
            session_id=event_data['session_id'],
            page_url=event_data['page_url'],
            referrer=event_data.get('referrer', ''),
            timestamp=event.timestamp
        )

        # Update user analytics
        if event_data.get('user_id'):
            UserAnalytics.objects.filter(
                user_id=event_data['user_id']
            ).update(
                total_page_views=F('total_page_views') + 1,
                last_activity=timezone.now()
            )

            logger.info("pageview_projection_updated"
                        user_id=event_data.get('user_id'),
                        page_url=event_data['page_url'])
            
    def calculate_engagement_scores(self):
        """Background task to calculate engagement scores"""
        week_ago = timezone.now() - timedelta(days=7)

        # Calculate engagement based on rencent activity
        for analytics in UserAnalytics.objects.filter(last_activity__gte=week_ago):
            recent_view = PageView.objectss.filter(
                user=analytics.user,
                timestamp__gteweek_ago
            ).count()

            # Simple engagement formula
            engagement_score = min(recent_views * 0.1, 10.0)

            analytics.engagement_score = engagement_score
            analytics.save(update_fields=['engagement_score'])