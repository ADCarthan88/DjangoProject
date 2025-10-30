from django.urls import path
from . import views

urlpatterns = [
    path('track/session/', views.track_session_start, name='track_session'),
    path('track/pageview/', views.track_page_view, name='track_pageview'),
    path('users/stats/', views.get_user_analytics, name='user_analytics'),
]