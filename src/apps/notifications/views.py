from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response
from rest_framework import status
from django.utils import timezone
from .models import Notification
from .services import NotificationService
import structlog

logger = structlog.get_logger()

@api_view(['GET'])
@permission_classes([IsAuthenticated])
def get_notifications(request):
    """Get user's notifications with pagination"""
    notifications = Notification.objects.filter(
        user=request.user
    ).order_by('-sent_at')[:50]  # Last 50 notifications
    
    data = [{
        'id': str(n.id),
        'title': n.title,
        'message': n.message,
        'priority': n.priority,
        'data': n.data,
        'is_read': n.is_read,
        'sent_at': n.sent_at.isoformat(),
        'read_at': n.read_at.isoformat() if n.read_at else None
    } for n in notifications]
    
    unread_count = Notification.objects.filter(
        user=request.user,
        is_read=False
    ).count()
    
    return Response({
        'notifications': data,
        'unread_count': unread_count
    })

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def mark_all_read(request):
    """Mark all notifications as read"""
    updated_count = Notification.objects.filter(
        user=request.user,
        is_read=False
    ).update(
        is_read=True,
        read_at=timezone.now()
    )
    
    logger.info("notifications_marked_read", 
               user_id=str(request.user.id),
               count=updated_count)
    
    return Response({'marked_read': updated_count})

@api_view(['POST'])
@permission_classes([IsAuthenticated])
def test_notification(request):
    """Send test notification (for development)"""
    NotificationService.send_notification(
        user_id=str(request.user.id),
        title="Test Notification",
        message="This is a test notification from the API",
        priority="medium",
        data={"test": True}
    )
    
    return Response({'status': 'sent'})