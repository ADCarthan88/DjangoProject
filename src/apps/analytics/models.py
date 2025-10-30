from django.db import models
from django.contrib.auth import get_user_model
import uuid
import json

User = get_user_model()

class Event(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    aggregate_id = models.UUIDField(db_index=True)
    event_type = models.CharField(max_length=100, db_index=True)
    event_data = models.JSONField()
    user = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    timestamp = models.DateTimeField(auto_now_add=True, db_index=True)
    version = models.PositiveIntegerField()
    correlation_id = models.UUIDField(null=True, blank=True)
    
    class Meta:
        ordering = ['timestamp']
        indexes = [
            models.Index(fields=['aggregate_id', 'version']),
            models.Index(fields=['event_type', 'timestamp']),
        ]

class UserAnalytics(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='analytics')
    total_sessions = models.PositiveIntegerField(default=0)
    total_page_views = models.PositiveIntegerField(default=0)
    last_activity = models.DateTimeField(null=True, blank=True)
    engagement_score = models.FloatField(default=0.0)
    updated_at = models.DateTimeField(auto_now=True)

class PageView(models.Model):
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(User, on_delete=models.CASCADE, null=True, blank=True)
    session_id = models.UUIDField()
    page_url = models.URLField()
    referrer = models.URLField(blank=True)
    duration_seconds = models.PositiveIntegerField(null=True)
    timestamp = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        indexes = [
            models.Index(fields=['user', 'timestamp']),
            models.Index(fields=['session_id']),
        ]