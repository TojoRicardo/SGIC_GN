"""
Admin configuration for referentiels app
"""
from django.contrib import admin
from .models import (
    RefStatutFiche, RefTypeInfraction, RefStatutAffaire,
    RefTypePhoto, RefTypeRapport, RefFormatRapport,
    RefTypeNotification, RefStatutCompte, RefTypeSession,
    RefTypeBiometrie, RefTypePrediction
)


@admin.register(RefStatutFiche)
class RefStatutFicheAdmin(admin.ModelAdmin):
    list_display = ['nom', 'ordre', 'actif']
    list_filter = ['actif']
    search_fields = ['nom', 'description']


@admin.register(RefTypeInfraction)
class RefTypeInfractionAdmin(admin.ModelAdmin):
    list_display = ['nom', 'ordre', 'actif']
    list_filter = ['actif']
    search_fields = ['nom', 'description']


@admin.register(RefStatutAffaire)
class RefStatutAffaireAdmin(admin.ModelAdmin):
    list_display = ['nom', 'ordre', 'actif']
    list_filter = ['actif']
    search_fields = ['nom', 'description']


@admin.register(RefTypePhoto)
class RefTypePhotoAdmin(admin.ModelAdmin):
    list_display = ['nom', 'ordre', 'actif']
    list_filter = ['actif']
    search_fields = ['nom', 'description']


@admin.register(RefTypeRapport)
class RefTypeRapportAdmin(admin.ModelAdmin):
    list_display = ['nom', 'ordre', 'actif']
    list_filter = ['actif']
    search_fields = ['nom', 'description']


@admin.register(RefFormatRapport)
class RefFormatRapportAdmin(admin.ModelAdmin):
    list_display = ['nom', 'extension', 'mime_type', 'actif']
    list_filter = ['actif']
    search_fields = ['nom', 'extension']


@admin.register(RefTypeNotification)
class RefTypeNotificationAdmin(admin.ModelAdmin):
    list_display = ['nom', 'icone', 'couleur', 'actif']
    list_filter = ['actif']
    search_fields = ['nom', 'description']


@admin.register(RefStatutCompte)
class RefStatutCompteAdmin(admin.ModelAdmin):
    list_display = ['nom', 'actif']
    list_filter = ['actif']
    search_fields = ['nom', 'description']


@admin.register(RefTypeSession)
class RefTypeSessionAdmin(admin.ModelAdmin):
    list_display = ['nom', 'duree_max_minutes', 'actif']
    list_filter = ['actif']
    search_fields = ['nom', 'description']


@admin.register(RefTypeBiometrie)
class RefTypeBiometrieAdmin(admin.ModelAdmin):
    list_display = ['nom', 'actif']
    list_filter = ['actif']
    search_fields = ['nom', 'description']


@admin.register(RefTypePrediction)
class RefTypePredictionAdmin(admin.ModelAdmin):
    list_display = ['nom', 'modele_ia', 'actif']
    list_filter = ['actif']
    search_fields = ['nom', 'description', 'modele_ia']

