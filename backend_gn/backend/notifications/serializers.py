"""
Serializers for notifications app
"""
from rest_framework import serializers
from .models import Notification, EmailLog, SMSLog


class NotificationSerializer(serializers.ModelSerializer):
    type_notification_display = serializers.CharField(source='get_type_notification_display', read_only=True)
    canal_display = serializers.CharField(source='get_canal_display', read_only=True)
    
    class Meta:
        model = Notification
        fields = '__all__'
        read_only_fields = ['created_at', 'date_lecture', 'date_envoi']


class EmailLogSerializer(serializers.ModelSerializer):
    status_display = serializers.CharField(source='get_status_display', read_only=True)
    
    class Meta:
        model = EmailLog
        fields = '__all__'
        read_only_fields = ['date_creation', 'date_envoi']


class SMSLogSerializer(serializers.ModelSerializer):
    status_display = serializers.CharField(source='get_status_display', read_only=True)
    
    class Meta:
        model = SMSLog
        fields = '__all__'
        read_only_fields = ['date_creation', 'date_envoi']

