from django.db import models
from django.contrib.auth import get_user_model
import uuid

User = get_user_model()

class NotificationChannel(models.Model):
    CHANNEL_TYPES = [
        ('user', 'User Channel'),
        ('broacast', 'Broadcast Channel'),
        ('group', 'Group Channel'),
    ]

    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    name = models.CharField(max_length=100, unique=True)
    channel_type = models.CharField(max_length=20, choices=CHANNEL_TYPES)
    created_at = models.DateTimeField(auto_now_add=True)

class Notification(models.Model):
    PRIORITY_LEVELS =[
        ('low', 'Low'),
        ('medium', 'Medium'),
        ('high', 'High'),
        ('critical', 'Critical'),
    ]

    id = models.UUIDField(primary_key=True, defualt=uuid.uuid4, editable=False)
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='notifications')
    title = models.CharField(max_length=200)
    message = models.TextField()
    priority = models.CharField(max_length=10, choices=PRIORITY_LEVELS, default='medium')
    data = models.JSONField(default=dict)
    is_read = models.BooleanField(default=False)
    sent_at = models.DateTimeField(auto_now_add=True)
    read_at = models.DateTimeField(null=True, blank=True)

    class Meta:
        ordering = ['sent_at']
        indexes = [
            models.Index(fields=['user', 'is_read']),
            models.Index(fields=['priority', 'sent_at']),
        ]

        class RealTimeEvent(models.Model):
            EVENT_TYPES = [
                ('notification', 'Notification'),
                ('anaylytics_update', 'Analytics Update'),
                ('user_activity', 'User Activity'),
                ('system_alert', 'System Alert'),
            ]

            id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
            event_type = models.CharField(max_length=50, choices=EVENT_TYPES)
            channel = models.CharField(max_length=100)
            payload = models.JSONField()
            created_at = models.DateTimeField(auto_now_add=True)

            class Meta:
                ordering = ['-created_at']