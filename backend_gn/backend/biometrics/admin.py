"""
Admin configuration for biometrics app
"""
from django.contrib import admin
from .models import Empreinte, PhotoCriminelle, ReconnaissanceFaciale, CorrespondanceFaciale


@admin.register(Empreinte)
class EmpreinteAdmin(admin.ModelAdmin):
    list_display = ['criminel', 'type_doigt', 'qualite', 'date_capture', 'capture_par']
    list_filter = ['type_doigt', 'qualite', 'date_capture']
    search_fields = ['criminel__nom', 'criminel__prenom', 'hash_empreinte']
    readonly_fields = ['created_at', 'updated_at']


@admin.register(PhotoCriminelle)
class PhotoCriminelleAdmin(admin.ModelAdmin):
    list_display = ['criminel', 'type_photo', 'date_prise', 'lieu_prise', 'prise_par']
    list_filter = ['type_photo', 'date_prise']
    search_fields = ['criminel__nom', 'criminel__prenom', 'lieu_prise', 'description']
    readonly_fields = ['created_at', 'updated_at']


class CorrespondanceFacialeInline(admin.TabularInline):
    model = CorrespondanceFaciale
    extra = 0
    fields = ['criminel', 'photo_correspondante', 'score_confiance', 'validee']
    readonly_fields = ['score_confiance', 'distance_euclidienne']


@admin.register(ReconnaissanceFaciale)
class ReconnaissanceFacialeAdmin(admin.ModelAdmin):
    list_display = ['date_recherche', 'recherche_par', 'enquete', 'get_correspondances_count']
    list_filter = ['date_recherche']
    search_fields = ['notes', 'recherche_par__username']
    inlines = [CorrespondanceFacialeInline]
    
    def get_correspondances_count(self, obj):
        return obj.correspondances_trouvees.count()
    get_correspondances_count.short_description = 'Correspondances'


@admin.register(CorrespondanceFaciale)
class CorrespondanceFacialeAdmin(admin.ModelAdmin):
    list_display = [
        'reconnaissance', 'criminel', 'score_confiance',
        'distance_euclidienne', 'validee', 'validee_par'
    ]
    list_filter = ['validee', 'created_at']
    search_fields = ['criminel__nom', 'criminel__prenom']
    readonly_fields = ['created_at']

