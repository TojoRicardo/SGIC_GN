from django.contrib import admin

from .models import Notification


@admin.register(Notification)
class NotificationAdmin(admin.ModelAdmin):
    list_display = ('titre', 'utilisateur', 'type', 'lue', 'date_creation')
    list_filter = ('type', 'lue', 'date_creation')
    search_fields = ('titre', 'message', 'utilisateur__username')
