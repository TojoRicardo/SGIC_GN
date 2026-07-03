"""
Admin configuration for evidence app
"""
from django.contrib import admin
from .models import Preuve, TypePreuve, RapportScientifique


class RapportScientifiqueInline(admin.TabularInline):
    model = RapportScientifique
    extra = 0
    fields = ['numero_rapport', 'type_analyse', 'analyste', 'date_debut_analyse', 'valide']
    readonly_fields = ['valide']


@admin.register(Preuve)
class PreuveAdmin(admin.ModelAdmin):
    list_display = [
        'numero_preuve', 'enquete', 'type_preuve',
        'date_collecte', 'status', 'collecte_par'
    ]
    list_filter = ['status', 'type_preuve', 'date_collecte']
    search_fields = ['numero_preuve', 'description', 'lieu_collecte']
    inlines = [RapportScientifiqueInline]
    readonly_fields = ['created_at', 'updated_at']
    
    fieldsets = (
        ('Informations générales', {
            'fields': ('numero_preuve', 'enquete', 'type_preuve', 'description')
        }),
        ('Collecte', {
            'fields': ('date_collecte', 'lieu_collecte', 'collecte_par', 'chaine_possession')
        }),
        ('Stockage', {
            'fields': ('lieu_stockage', 'conditions_stockage')
        }),
        ('Fichiers', {
            'fields': ('photo', 'fichier')
        }),
        ('Statut', {
            'fields': ('status',)
        }),
        ('Métadonnées', {
            'fields': ('created_at', 'updated_at')
        }),
    )


@admin.register(TypePreuve)
class TypePreuveAdmin(admin.ModelAdmin):
    list_display = ['nom', 'code', 'categorie', 'necessite_analyse']
    list_filter = ['categorie', 'necessite_analyse']
    search_fields = ['nom', 'code', 'description']


@admin.register(RapportScientifique)
class RapportScientifiqueAdmin(admin.ModelAdmin):
    list_display = [
        'numero_rapport', 'preuve', 'type_analyse',
        'analyste', 'date_debut_analyse', 'valide'
    ]
    list_filter = ['type_analyse', 'valide', 'date_debut_analyse']
    search_fields = ['numero_rapport', 'resultats', 'conclusions']
    readonly_fields = ['created_at', 'updated_at']
    
    fieldsets = (
        ('Informations générales', {
            'fields': ('numero_rapport', 'preuve', 'type_analyse')
        }),
        ('Analyse', {
            'fields': ('date_debut_analyse', 'date_fin_analyse', 'analyste', 'laboratoire', 'methodologie')
        }),
        ('Résultats', {
            'fields': ('resultats', 'conclusions')
        }),
        ('Documents', {
            'fields': ('rapport_pdf', 'fichiers_annexes')
        }),
        ('Validation', {
            'fields': ('valide', 'valide_par', 'date_validation')
        }),
        ('Métadonnées', {
            'fields': ('created_at', 'updated_at')
        }),
    )

