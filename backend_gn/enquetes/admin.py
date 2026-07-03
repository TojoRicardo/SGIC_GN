from django.contrib import admin

from .models import Assignation, EmailInterne, JournalAction, Preuve, User


@admin.register(User)
class UserAdmin(admin.ModelAdmin):
    list_display = ('username', 'email', 'role', 'matricule', 'grade')
    list_filter = ('role',)
    search_fields = ('username', 'email', 'matricule', 'grade')


@admin.register(Assignation)
class AssignationAdmin(admin.ModelAdmin):
    list_display = ('titre', 'enqueteur', 'confirme', 'date_assignation')
    list_filter = ('confirme', 'date_assignation', 'enqueteur__role')
    search_fields = ('titre', 'resume', 'suspect', 'enqueteur__username')
    actions = ['confirmer_assignation']

    @admin.action(description="Confirmer la prise en charge sélectionnée")
    def confirmer_assignation(self, request, queryset):
        queryset.update(confirme=True)


@admin.register(Preuve)
class PreuveAdmin(admin.ModelAdmin):
    list_display = ('assignation', 'uploaded_by', 'date_upload')
    list_filter = ('date_upload', 'assignation')
    search_fields = ('assignation__titre', 'uploaded_by__username', 'description')


@admin.register(JournalAction)
class JournalActionAdmin(admin.ModelAdmin):
    list_display = ('action', 'utilisateur', 'assignation', 'date_action')
    list_filter = ('action', 'date_action')
    search_fields = ('assignation__titre', 'utilisateur__username', 'details')


@admin.register(EmailInterne)
class EmailInterneAdmin(admin.ModelAdmin):
    list_display = ('destinataire', 'sujet', 'lu', 'date_envoi')
    list_filter = ('lu', 'date_envoi')
    search_fields = ('destinataire__username', 'sujet', 'message')

