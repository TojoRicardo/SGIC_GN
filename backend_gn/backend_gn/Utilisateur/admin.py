from django.contrib import admin
from .models_connection import UserConnectionLog, UserConnectionStats


@admin.register(UserConnectionLog)
class UserConnectionLogAdmin(admin.ModelAdmin):
    """Administration des logs de connexion"""
    list_display = [
        'user_email',
        'user_role',
        'login_time',
        'logout_time',
        'is_active',
        'ip_address',
        'device_type',
        'session_duration_display'
    ]
    list_filter = [
        'is_active',
        'user_role',
        'device_type',
        'login_time'
    ]
    search_fields = [
        'user__email',
        'user__username',
        'ip_address',
        'user_role'
    ]
    readonly_fields = [
        'id',
        'login_time',
        'session_duration',
        'last_activity'
    ]
    date_hierarchy = 'login_time'
    ordering = ['-login_time']

    def session_duration_display(self, obj):
        """Affiche la durée de session de manière formatée"""
        duration = obj.calculate_session_duration()
        if duration:
            hours = duration // 3600
            minutes = (duration % 3600) // 60
            if hours > 0:
                return f"{hours}h {minutes}m"
            return f"{minutes}m"
        return "En cours" if obj.is_active else "N/A"
    session_duration_display.short_description = 'Durée'

    def user_email(self, obj):
        return obj.user.email
    user_email.short_description = 'Email'


@admin.register(UserConnectionStats)
class UserConnectionStatsAdmin(admin.ModelAdmin):
    """Administration des statistiques de connexion"""
    list_display = [
        'user_email',
        'total_connections',
        'failed_login_attempts',
        'average_session_formatted',
        'is_locked',
        'updated_at'
    ]
    list_filter = [
        'is_locked',
        'last_failed_login'
    ]
    search_fields = [
        'user__email',
        'user__username'
    ]
    readonly_fields = [
        'total_connections',
        'average_session_duration',
        'longest_session_duration',
        'created_at',
        'updated_at'
    ]
    
    def user_email(self, obj):
        return obj.user.email
    user_email.short_description = 'Email'
    
    def average_session_formatted(self, obj):
        """Affiche la durée moyenne formatée"""
        if obj.average_session_duration:
            hours = obj.average_session_duration // 3600
            minutes = (obj.average_session_duration % 3600) // 60
            return f"{hours}h {minutes}m" if hours > 0 else f"{minutes}m"
        return "N/A"
    average_session_formatted.short_description = 'Durée moy.'
