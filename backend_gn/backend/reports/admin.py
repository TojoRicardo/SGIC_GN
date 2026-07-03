"""
Admin configuration for reports app
"""
from django.contrib import admin
from .models import Rapport, Statistique


@admin.register(Rapport)
class RapportAdmin(admin.ModelAdmin):
    list_display = [
        'titre', 'type_rapport', 'format_sortie',
        'date_generation', 'genere_par', 'duree_generation'
    ]
    list_filter = ['type_rapport', 'format_sortie', 'date_generation']
    search_fields = ['titre', 'description']
    readonly_fields = ['date_generation']


@admin.register(Statistique)
class StatistiqueAdmin(admin.ModelAdmin):
    list_display = [
        'nom_metrique', 'categorie', 'valeur',
        'periode', 'date_periode'
    ]
    list_filter = ['categorie', 'periode', 'date_periode']
    search_fields = ['nom_metrique']
    readonly_fields = ['created_at']

