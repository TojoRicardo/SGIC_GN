"""
Configuration de l'interface d'administration Django
Enregistrement des modèles simplifiés
"""

from django.contrib import admin
from .models import Province, Synchronisation


@admin.register(Province)
class ProvinceAdmin(admin.ModelAdmin):
    """
    Admin pour le modèle Province
    """
    list_display = ['nom', 'code', 'adresse_ip', 'derniere_sync']
    list_filter = ['derniere_sync']
    search_fields = ['nom', 'code', 'adresse_ip']
    ordering = ['nom']


@admin.register(Synchronisation)
class SynchronisationAdmin(admin.ModelAdmin):
    """
    Admin pour le modèle Synchronisation
    """
    list_display = ['province', 'date_sync', 'donnees_envoyees', 'statut', 'message']
    list_filter = ['statut', 'date_sync', 'province']
    search_fields = ['province__nom', 'province__code', 'message']
    ordering = ['-date_sync']
    readonly_fields = ['date_sync']
    date_hierarchy = 'date_sync'
