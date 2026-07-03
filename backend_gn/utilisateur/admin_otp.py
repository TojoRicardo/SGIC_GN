"""
Administration Django pour les modèles MFA/OTP
"""

from django.contrib import admin
from .models_otp import OTPVerification, MFASecret


@admin.register(OTPVerification)
class OTPVerificationAdmin(admin.ModelAdmin):
    """Administration des vérifications OTP"""
    list_display = [
        'user',
        'method',
        'is_verified',
        'created_at',
        'expires_at',
        'attempts',
        'ip_address'
    ]
    list_filter = [
        'method',
        'is_verified',
        'created_at',
        'expires_at'
    ]
    search_fields = [
        'user__username',
        'user__email',
        'otp_code',
        'secret_key'
    ]
    readonly_fields = [
        'created_at',
        'expires_at',
        'verified_at'
    ]
    fieldsets = (
        ('Utilisateur', {
            'fields': ('user', 'ip_address')
        }),
        ('Code OTP', {
            'fields': ('secret_key', 'otp_code', 'method')
        }),
        ('Statut', {
            'fields': ('is_verified', 'attempts', 'max_attempts')
        }),
        ('Dates', {
            'fields': ('created_at', 'expires_at', 'verified_at')
        }),
    )
    ordering = ['-created_at']
    
    def has_add_permission(self, request):
        """Désactiver l'ajout manuel d'OTP"""
        return False


@admin.register(MFASecret)
class MFASecretAdmin(admin.ModelAdmin):
    """Administration des clés secrètes MFA"""
    list_display = [
        'user',
        'is_active',
        'created_at',
        'last_used'
    ]
    list_filter = [
        'is_active',
        'created_at',
        'last_used'
    ]
    search_fields = [
        'user__username',
        'user__email',
        'secret_key'
    ]
    readonly_fields = [
        'secret_key',
        'created_at',
        'last_used',
        'backup_codes'
    ]
    fieldsets = (
        ('Utilisateur', {
            'fields': ('user',)
        }),
        ('Configuration TOTP', {
            'fields': ('secret_key', 'is_active', 'backup_codes')
        }),
        ('Historique', {
            'fields': ('created_at', 'last_used')
        }),
    )
    ordering = ['-created_at']

