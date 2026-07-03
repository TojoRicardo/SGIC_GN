"""
URL configuration for notifications app
"""
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import NotificationViewSet, EmailLogViewSet, SMSLogViewSet

router = DefaultRouter()
router.register('notifications', NotificationViewSet, basename='notification')
router.register('email-logs', EmailLogViewSet, basename='email-log')
router.register('sms-logs', SMSLogViewSet, basename='sms-log')

urlpatterns = [
    path('', include(router.urls)),
]

