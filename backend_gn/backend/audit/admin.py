"""
Admin configuration for audit app
"""
from django.contrib import admin
from .models import AuditTrail, HistoriqueModification


@admin.register(AuditTrail)
class AuditTrailAdmin(admin.ModelAdmin):
    list_display = ['user', 'action', 'description', 'ip_address', 'timestamp']
    list_filter = ['action', 'timestamp', 'content_type']
    search_fields = ['user__username', 'description', 'ip_address']
    readonly_fields = ['user', 'action', 'description', 'content_type', 'object_id',
                       'ip_address', 'user_agent', 'changes', 'metadata', 'timestamp']
    
    def has_add_permission(self, request):
        return False
    
    def has_delete_permission(self, request, obj=None):
        return False


@admin.register(HistoriqueModification)
class HistoriqueModificationAdmin(admin.ModelAdmin):
    list_display = [
        'content_type', 'object_id', 'champ_modifie',
        'modifie_par', 'date_modification'
    ]
    list_filter = ['content_type', 'date_modification']
    search_fields = ['champ_modifie', 'ancienne_valeur', 'nouvelle_valeur']
    readonly_fields = [
        'content_type', 'object_id', 'champ_modifie',
        'ancienne_valeur', 'nouvelle_valeur', 'modifie_par', 'date_modification'
    ]
    
    def has_add_permission(self, request):
        return False
    
    def has_delete_permission(self, request, obj=None):
        return False

