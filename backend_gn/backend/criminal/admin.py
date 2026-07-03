"""
Admin configuration for criminal app
"""
from django.contrib import admin
from .models import Criminal, FicheCriminelle, Antecedent


class AntecedentInline(admin.TabularInline):
    model = Antecedent
    extra = 1
    fields = ['type_infraction', 'description', 'date_infraction', 'peine_prononcee']


@admin.register(Criminal)
class CriminalAdmin(admin.ModelAdmin):
    list_display = ['nom', 'prenom', 'date_naissance', 'sexe', 'status', 'niveau_dangerosité', 'created_at']
    list_filter = ['status', 'sexe', 'wilaya', 'niveau_dangerosité']
    search_fields = ['nom', 'prenom', 'surnoms', 'numero_identite']
    inlines = [AntecedentInline]
    readonly_fields = ['created_by', 'created_at', 'updated_at']
    
    fieldsets = (
        ('Informations personnelles', {
            'fields': ('nom', 'prenom', 'nom_pere', 'nom_mere', 'date_naissance', 'lieu_naissance', 'sexe')
        }),
        ('Identification', {
            'fields': ('numero_identite', 'surnoms', 'photo')
        }),
        ('Caractéristiques physiques', {
            'fields': ('taille', 'poids', 'couleur_yeux', 'couleur_cheveux', 'signes_distinctifs')
        }),
        ('Localisation', {
            'fields': ('adresse_actuelle', 'wilaya', 'commune', 'telephone')
        }),
        ('Statut', {
            'fields': ('status', 'niveau_dangerosité')
        }),
        ('Métadonnées', {
            'fields': ('created_by', 'created_at', 'updated_at')
        }),
    )


@admin.register(FicheCriminelle)
class FicheCriminelleAdmin(admin.ModelAdmin):
    list_display = ['numero_fiche', 'criminel', 'date_creation', 'nombre_arrestations']
    search_fields = ['numero_fiche', 'criminel__nom', 'criminel__prenom']
    readonly_fields = ['created_by', 'created_at', 'updated_at']


@admin.register(Antecedent)
class AntecedentAdmin(admin.ModelAdmin):
    list_display = ['criminel', 'type_infraction', 'date_infraction', 'tribunal', 'peine_prononcee']
    list_filter = ['type_infraction', 'date_infraction']
    search_fields = ['criminel__nom', 'criminel__prenom', 'description']

