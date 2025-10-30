from django.urls import path
from . import views

urlpatterns = [
    path('list/', views.get_notifications, name='notifications_list'),
    path('mark-all-read/', views.mark_all_read, name='markall_read'),
    path('test/', views.test_notification, name='test_notification'),
]