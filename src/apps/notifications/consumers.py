import json
from channels.generic.websocket import AsyncWebsocketConsumer
from channels.db import database_sync_to_async
from django.contrib.auth import get_user_model
from django.core.cache import cache
import structlog

logger = structlog.get_logger()
User = get_user_model()

class NotificationConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        self.user = self.scope["user"]

        if not self.user.is_authenticated:
            await self.close()
            return
        
        self.user_channel = f"user_{self.user.id}"
        self.broadcast_channel = 'broadcast"
        
        # Join broadcast channel
        await self.channel_layer.group_add(
            self.broadcast_channel,
            self.channel_name
        )

        # Join user broadcast channel
        await self.channel_layer.group_add(
            self.broadcast_channel,
            self.channel_name
        )

        await self.accept()

        # Track active connection
        await self.track_user_online()

        logger.info("websocket_connected", user_id=str(self.user.id))

    async def disconnect(self, close_code):
        if hasattr(self, 'user') and self.user.is_authenticated:
            # Leave channels
            await self.channel_layer.group_discard(
                self.broadcast_channel,
                self.channel_name
            )

            await self.channel_layer.group_discard(
                self.broadcast_channel,
                self.channel_name
            )

            # Track user offline
            await self.track_user_offline()

            logger.info("websocket_disconnected", user_id=str(self.user.id))

    async def recieve(self, text_data):
        try:
            data = json.loads(text_data)
            message_type = data.get('type')

            if message_type == 'mark_notification_read':
                await self.mark_notification_read(data.get('notification_id'))
            elif message_type == 'ping':
                await self.send(text_data=json.dumps({'type': 'pong'}))

        except json.JSONDecodeError:
            await self.send(text_data=json.dumps({
                'type': 'error',
                'message': 'Invalid JSON'
            }))

    # Recieve message from channel layer
    async def notification_message(self, event):
        await self.send(text_data=json.dumps({
            'type': 'notification',
            'data': event['data']
        }))

    async def analytics_update(self, event):
        await self.send(text_data=json.dumps({
            'type': 'analytics_update',
            'data': event['data']
        }))

    async def system_alert(self, event):
        await self.send(text_data=json.dumps({
            'type': 'system_alert',
            'data': event['data']
    }))

    @database_sync_to_async
    def mark_notification_read(self, notification_id):
        from .models import Notification
        from django.utils import timezone

        try:
            notification = Notification.objects.get(
                id=notification_id,
                user=self.user
            )
            notification.is_read = True
            notification.read_at = timezone()
            notification.save()

            logger.info("notification_marked_read",
                notification_id=notification_id,
                user_id=str(self.user.id))
        except Notification.DoseNotExist:
            pass

    async def track_user_online(self):
        cache.set(f"user_online_{self.user.id}", True, 300) # 5 min timeout

        # Broadcast user online status
        await self.channel_layer.group_send(
            "broadcast",
            {
                'type': 'user_status_update',
                'data': {
                    'user_id': str(self.user.id),
                    'status': 'online'
                }
            }
        )

    async def track_user_offline(self):
        cache.delete(f"user_online_{self.user.id}")

        # Broadcast user offline status
        await self.channel_layer.group_send(
            "broadcast",
            {
                'type': 'user_status_update',
                'data': {
                    'user_id': str(self.user.id),
                    'status': 'offline'
                }
            }
        )

    async def user_status_update(self, event):
        await self.send(text_data=json.dumps({
            'type': 'user_status',
            'data': event['data']
        }))