from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from django.db.models import Count, Avg
from django.utils import timezone
from datetime import timedelta, datetime
from .models import UserAnalytics, PageView, Event
from .events import UserSessionStarted, PageViewed
from .event_store import EventStore
import uuid
import structlog

logger = structlog.get_logger()
event_store = EventStore()

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def track_session_start(request):
    session_id = str(uuid.uuid4())
    
    event = UserSessionStarted(
        aggregate_id=str(request.user.id),
        user_id=str(request.user.id),
        session_id=session_id,
        ip_address=request.META.get('REMOTE_ADDR', ''),
        user_agent=request.META.get('HTTP_USER_AGENT', ''),
        timestamp=timezone.now(),
        correlation_id=getattr(request, 'correlation_id', None)
    )
    
    event_store.append_event(event, str(request.user.id))
    
    return Response({'session_id': session_id})

@api_view(['POST'])
def track_page_view(request):
    data = request.data
    
    event = PageViewed(
        aggregate_id=data.get('session_id', str(uuid.uuid4())),
        user_id=str(request.user.id) if request.user.is_authenticated else None,
        session_id=data['session_id'],
        page_url=data['page_url'],
        referrer=data.get('referrer', ''),
        timestamp=timezone.now(),
        correlation_id=getattr(request, 'correlation_id', None)
    )
    
    user_id = str(request.user.id) if request.user.is_authenticated else None
    event_store.append_event(event, user_id)
    
    return Response({'status': 'tracked'})

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def get_user_analytics(request):
    try:
        analytics = UserAnalytics.objects.get(user=request.user)
        
        # Get recent page views
        week_ago = timezone.now() - timedelta(days=7)
        recent_views = PageView.objects.filter(
            user=request.user,
            timestamp__gte=week_ago
        ).values('page_url').annotate(
            count=Count('id')
        ).order_by('-count')[:10]
        
        return Response({
            'total_sessions': analytics.total_sessions,
            'total_page_views': analytics.total_page_views,
            'engagement_score': analytics.engagement_score,
            'last_activity': analytics.last_activity,
            'top_pages_this_week': list(recent_views)
        })
        
    except UserAnalytics.DoesNotExist:
        return Response({
            'total_sessions': 0,
            'total_page_views': 0,
            'engagement_score': 0.0,
            'last_activity': None,
            'top_pages_this_week': []
        })