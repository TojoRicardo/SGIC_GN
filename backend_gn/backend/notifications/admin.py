"""
Admin configuration for notifications app
"""
from django.contrib import admin
from .models import Notification, EmailLog, SMSLog


@admin.register(Notification)
class NotificationAdmin(admin.ModelAdmin):
    list_display = [
        'titre', 'destinataire', 'type_notification',
        'canal', 'lu', 'envoye', 'created_at'
    ]
    list_filter = ['type_notification', 'canal', 'lu', 'envoye', 'created_at']
    search_fields = ['titre', 'message', 'destinataire__username']
    readonly_fields = ['created_at', 'date_lecture', 'date_envoi']


@admin.register(EmailLog)
class EmailLogAdmin(admin.ModelAdmin):
    list_display = [
        'destinataire_email', 'sujet', 'status',
        'date_creation', 'date_envoi', 'tentatives'
    ]
    list_filter = ['status', 'date_creation']
    search_fields = ['destinataire_email', 'sujet', 'corps']
    readonly_fields = ['date_creation', 'date_envoi']


@admin.register(SMSLog)
class SMSLogAdmin(admin.ModelAdmin):
    list_display = [
        'destinataire_telephone', 'message', 'status',
        'date_creation', 'date_envoi', 'tentatives'
    ]
    list_filter = ['status', 'date_creation']
    search_fields = ['destinataire_telephone', 'message']
    readonly_fields = ['date_creation', 'date_envoi']

