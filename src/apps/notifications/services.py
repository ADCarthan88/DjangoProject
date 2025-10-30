from typing import List, Optional, Dict, Any
from channels.layers import get_channel_layer
from asgiref.sync import async_to_sync
from django.contrib.auth import get_user_model
from django.utils import timezone
from .models import Notification, RealTimeEvent
import structlog

logger = structlog.get_logger()
User = get_user_model()
channel_layer = get_channel_layer()

class NotificationService:
    @staticmethod
    def send_notification(
        user_id: str,
        title: str,
        message: str,
        priority: str = 'medium',
        data: Optional[Dict[str, Any]] = None
    ) -> Notification:
        """Send notification to specific user"""
        user = User.objects.get(id=user_id)
        
        notification = Notification.objects.create(
            user=user,
            title=title,
            message=message,
            priority=priority,
            data=data or {}
        )
        
        # Send real-time notification
        async_to_sync(channel_layer.group_send)(
            f"user_{user_id}",
            {
                'type': 'notification_message',
                'data': {
                    'id': str(notification.id),
                    'title': title,
                    'message': message,
                    'priority': priority,
                    'data': data or {},
                    'sent_at': notification.sent_at.isoformat()
                }
            }
        )
        
        logger.info("notification_sent", 
                   user_id=user_id,
                   notification_id=str(notification.id),
                   priority=priority)
        
        return notification

    @staticmethod
    def broadcast_notification(
        title: str,
        message: str,
        priority: str = 'medium',
        data: Optional[Dict[str, Any]] = None
    ):
        """Broadcast notification to all connected users"""
        async_to_sync(channel_layer.group_send)(
            "broadcast",
            {
                'type': 'notification_message',
                'data': {
                    'title': title,
                    'message': message,
                    'priority': priority,
                    'data': data or {},
                    'broadcast': True
                }
            }
        )
        
        logger.info("broadcast_notification_sent", 
                   title=title,
                   priority=priority)

    @staticmethod
    def send_analytics_update(user_id: str, analytics_data: Dict[str, Any]):
        """Send real-time analytics update"""
        async_to_sync(channel_layer.group_send)(
            f"user_{user_id}",
            {
                'type': 'analytics_update',
                'data': analytics_data
            }
        )

    @staticmethod
    def send_system_alert(message: str, severity: str = 'info'):
        """Send system-wide alert"""
        async_to_sync(channel_layer.group_send)(
            "broadcast",
            {
                'type': 'system_alert',
                'data': {
                    'message': message,
                    'severity': severity,
                    'timestamp': timezone.now().isoformat()
                }
            }
        )

class RealTimeEventService:
    @staticmethod
    def track_event(event_type: str, channel: str, payload: Dict[str, Any]):
        """Track real-time events for analytics"""
        event = RealTimeEvent.objects.create(
            event_type=event_type,
            channel=channel,
            payload=payload
        )
        
        logger.info("realtime_event_tracked",
                   event_type=event_type,
                   channel=channel,
                   event_id=str(event.id))
        
        return event