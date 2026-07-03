"""
Administration Django pour INTERPOL IFRS
Interface d'administration sécurisée pour la gestion des profils biométriques
"""

from django.contrib import admin
from django.utils.html import format_html
from django.urls import reverse
from django.utils.safestring import mark_safe
from .models import Person, BiometricImage, FaceEncoding, AuditLog, SearchResult


@admin.register(Person)
class PersonAdmin(admin.ModelAdmin):
    """Administration des profils Person"""
    list_display = ('matricule', 'full_name', 'interpol_reference', 'is_flagged', 
                    'is_active', 'created_at', 'image_count', 'encoding_count')
    list_filter = ('is_active', 'is_flagged', 'consent_obtained', 'created_at')
    search_fields = ('matricule', 'full_name', 'interpol_reference')
    readonly_fields = ('uuid', 'created_at', 'updated_at', 'created_by')
    
    fieldsets = (
        ('Identification', {
            'fields': ('uuid', 'matricule', 'full_name', 'interpol_reference')
        }),
        ('Informations personnelles', {
            'fields': ('nationality', 'date_of_birth', 'metadata')
        }),
        ('Conformité légale', {
            'fields': ('legal_basis', 'consent_obtained', 'data_retention_date'),
            'classes': ('collapse',)
        }),
        ('Statut', {
            'fields': ('is_active', 'is_flagged')
        }),
        ('Audit', {
            'fields': ('created_by', 'created_at', 'updated_at'),
            'classes': ('collapse',)
        }),
        ('Intégration système', {
            'fields': ('criminel_fiche',),
            'classes': ('collapse',)
        }),
    )
    
    def image_count(self, obj):
        count = obj.biometric_images.count()
        return format_html('<strong>{}</strong> image(s)', count)
    image_count.short_description = 'Images'
    
    def encoding_count(self, obj):
        count = obj.face_encodings.count()
        return format_html('<strong>{}</strong> encodage(s)', count)
    encoding_count.short_description = 'Encodages'


@admin.register(BiometricImage)
class BiometricImageAdmin(admin.ModelAdmin):
    """Administration des images biométriques"""
    list_display = ('person_matricule', 'view_type', 'quality_score', 'iso_compliant', 
                    'uploaded_at', 'file_size_display', 'hash_display')
    list_filter = ('view_type', 'iso_compliant', 'liveness_check_passed', 'uploaded_at')
    search_fields = ('person__matricule', 'person__full_name', 'sha256_hash')
    readonly_fields = ('sha256_hash', 'uploaded_at', 'uploaded_by', 'file_size_bytes',
                       'resolution_x', 'resolution_y', 'image_preview')
    
    fieldsets = (
        ('Personne', {
            'fields': ('person',)
        }),
        ('Image', {
            'fields': ('image', 'image_preview', 'view_type')
        }),
        ('Qualité ISO/IEC 19794-5', {
            'fields': ('quality_score', 'iso_compliant', 'resolution_x', 'resolution_y', 'file_size_bytes')
        }),
        ('Sécurité', {
            'fields': ('sha256_hash', 'encrypted'),
            'classes': ('collapse',)
        }),
        ('Détection de fraude (ISO/IEC 30107-3)', {
            'fields': ('liveness_check_passed', 'liveness_score'),
            'classes': ('collapse',)
        }),
        ('Audit', {
            'fields': ('uploaded_at', 'uploaded_by'),
            'classes': ('collapse',)
        }),
    )
    
    def person_matricule(self, obj):
        return obj.person.matricule
    person_matricule.short_description = 'Matricule'
    person_matricule.admin_order_field = 'person__matricule'
    
    def file_size_display(self, obj):
        if obj.file_size_bytes:
            size_kb = obj.file_size_bytes / 1024
            return f"{size_kb:.1f} KB"
        return "N/A"
    file_size_display.short_description = 'Taille'
    
    def hash_display(self, obj):
        return obj.sha256_hash[:16] + '...' if obj.sha256_hash else 'N/A'
    hash_display.short_description = 'Hash'
    
    def image_preview(self, obj):
        if obj.image:
            return mark_safe(f'<img src="{obj.image.url}" style="max-width: 300px; max-height: 300px;" />')
        return "Pas d'image"
    image_preview.short_description = 'Aperçu'


@admin.register(FaceEncoding)
class FaceEncodingAdmin(admin.ModelAdmin):
    """Administration des encodages faciaux"""
    list_display = ('person_matricule', 'algorithm', 'vector_dimension', 
                    'extraction_confidence', 'face_detected', 'indexed', 'created_at')
    list_filter = ('algorithm', 'face_detected', 'indexed', 'multiple_faces_detected')
    search_fields = ('person__matricule', 'person__full_name')
    readonly_fields = ('created_at', 'vector_dimension', 'created_by_system')
    
    fieldsets = (
        ('Personne', {
            'fields': ('person', 'biometric_image')
        }),
        ('Algorithme', {
            'fields': ('algorithm', 'algorithm_version', 'created_by_system')
        }),
        ('Encodage', {
            'fields': ('vector_dimension', 'encoding_vector'),
            'classes': ('collapse',)
        }),
        ('Qualité', {
            'fields': ('extraction_confidence', 'face_detected', 'multiple_faces_detected')
        }),
        ('Indexation', {
            'fields': ('indexed',)
        }),
        ('Audit', {
            'fields': ('created_at',),
            'classes': ('collapse',)
        }),
    )
    
    def person_matricule(self, obj):
        return obj.person.matricule
    person_matricule.short_description = 'Matricule'
    person_matricule.admin_order_field = 'person__matricule'


@admin.register(AuditLog)
class AuditLogAdmin(admin.ModelAdmin):
    """Administration des logs d'audit - Lecture seule"""
    list_display = ('timestamp', 'action', 'user', 'target_type', 'target_matricule', 
                    'result_status', 'ip_address')
    list_filter = ('action', 'result_status', 'timestamp')
    search_fields = ('user__username', 'target_id', 'target_matricule', 'ip_address', 'case_reference')
    readonly_fields = ('uuid', 'timestamp', 'action', 'user', 'user_role', 'target_type', 
                       'target_id', 'target_matricule', 'ip_address', 'user_agent', 
                       'details', 'result_status', 'error_message', 'search_probe_hash', 
                       'search_result_count', 'search_top_match_score', 'legal_basis_cited', 
                       'case_reference')
    
    def has_add_permission(self, request):
        """Empêcher l'ajout manuel de logs"""
        return False
    
    def has_delete_permission(self, request, obj=None):
        """Empêcher la suppression de logs (intégrité audit)"""
        return False
    
    def has_change_permission(self, request, obj=None):
        """Empêcher la modification de logs (intégrité audit)"""
        return False


@admin.register(SearchResult)
class SearchResultAdmin(admin.ModelAdmin):
    """Administration des résultats de recherche"""
    list_display = ('uuid_short', 'probe_uploaded_at', 'candidate_person', 'rank', 
                    'similarity_score_display', 'review_decision', 'reviewed', 'reviewed_by')
    list_filter = ('reviewed', 'review_decision', 'threshold_met', 'probe_uploaded_at')
    search_fields = ('candidate_person__matricule', 'candidate_person__full_name', 
                     'probe_hash', 'case_reference')
    readonly_fields = ('uuid', 'probe_hash', 'probe_uploaded_at', 'search_performed_by', 
                       'candidate_person', 'rank', 'similarity_score', 'distance', 
                       'algorithm_used', 'threshold_met')
    
    fieldsets = (
        ('Identification', {
            'fields': ('uuid', 'probe_hash', 'case_reference')
        }),
        ('Recherche', {
            'fields': ('probe_uploaded_at', 'search_performed_by', 'legal_basis')
        }),
        ('Candidat', {
            'fields': ('candidate_person', 'rank')
        }),
        ('Scores', {
            'fields': ('similarity_score', 'distance', 'algorithm_used', 'threshold_met')
        }),
        ('Revue humaine', {
            'fields': ('reviewed', 'reviewed_at', 'reviewed_by', 'review_decision', 'review_notes')
        }),
    )
    
    def uuid_short(self, obj):
        return str(obj.uuid)[:8] + '...'
    uuid_short.short_description = 'UUID'
    
    def similarity_score_display(self, obj):
        color = 'green' if obj.similarity_score > 0.9 else 'orange' if obj.similarity_score > 0.7 else 'red'
        return format_html(
            '<span style="color: {}; font-weight: bold;">{:.2%}</span>',
            color, obj.similarity_score
        )
    similarity_score_display.short_description = 'Score'
    similarity_score_display.admin_order_field = 'similarity_score'


# Configuration de l'admin site
admin.site.site_header = "INTERPOL IFRS Administration"
admin.site.site_title = "INTERPOL IFRS"
admin.site.index_title = "Gestion du Système de Reconnaissance Faciale"
