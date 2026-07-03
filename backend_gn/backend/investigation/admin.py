"""
Admin configuration for investigation app
"""
from django.contrib import admin
from .models import Enquete, Infraction, Suspect, TypeInfraction


class InfractionInline(admin.TabularInline):
    model = Infraction
    extra = 1
    fields = ['type_infraction', 'date_infraction', 'lieu_infraction', 'nombre_victimes']


class SuspectInline(admin.TabularInline):
    model = Suspect
    extra = 1
    fields = ['criminel', 'nom', 'prenom', 'status', 'niveau_implication']


@admin.register(Enquete)
class EnqueteAdmin(admin.ModelAdmin):
    list_display = [
        'numero_enquete', 'titre', 'status', 'priorite',
        'date_ouverture', 'enqueteur_principal', 'wilaya'
    ]
    list_filter = ['status', 'priorite', 'wilaya', 'date_ouverture']
    search_fields = ['numero_enquete', 'titre', 'description']
    inlines = [InfractionInline, SuspectInline]
    filter_horizontal = ['equipe']
    readonly_fields = ['created_by', 'created_at', 'updated_at']
    
    fieldsets = (
        ('Informations générales', {
            'fields': ('numero_enquete', 'titre', 'description')
        }),
        ('Dates', {
            'fields': ('date_ouverture', 'date_cloture')
        }),
        ('Statut et priorité', {
            'fields': ('status', 'priorite')
        }),
        ('Localisation', {
            'fields': ('lieu_infraction', 'wilaya', 'commune')
        }),
        ('Équipe', {
            'fields': ('enqueteur_principal', 'equipe')
        }),
        ('Documents', {
            'fields': ('rapport_final',)
        }),
        ('Métadonnées', {
            'fields': ('created_by', 'created_at', 'updated_at')
        }),
    )


@admin.register(Infraction)
class InfractionAdmin(admin.ModelAdmin):
    list_display = [
        'enquete', 'type_infraction', 'date_infraction',
        'lieu_infraction', 'nombre_victimes'
    ]
    list_filter = ['type_infraction', 'date_infraction']
    search_fields = ['enquete__numero_enquete', 'description_faits']


@admin.register(Suspect)
class SuspectAdmin(admin.ModelAdmin):
    list_display = [
        'get_suspect_name', 'enquete', 'status',
        'niveau_implication', 'date_interpellation'
    ]
    list_filter = ['status', 'niveau_implication']
    search_fields = ['nom', 'prenom', 'criminel__nom', 'criminel__prenom']
    
    def get_suspect_name(self, obj):
        if obj.criminel:
            return str(obj.criminel)
        return f"{obj.nom} {obj.prenom}"
    get_suspect_name.short_description = 'Suspect'


@admin.register(TypeInfraction)
class TypeInfractionAdmin(admin.ModelAdmin):
    list_display = ['nom', 'code', 'categorie', 'gravite']
    list_filter = ['categorie', 'gravite']
    search_fields = ['nom', 'code', 'description']

