"""
Admin configuration for authentication app
"""
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from django.utils.translation import gettext_lazy as _
from .models import (
    AuthUtilisateur, AuthRole, AuthPermission,
    AuthRolePermission, AuthUtilisateurRole,
    Grade, Gendarmerie
)


@admin.register(AuthUtilisateur)
class AuthUtilisateurAdmin(BaseUserAdmin):
    fieldsets = (
        (None, {'fields': ('username', 'password')}),
        (_('Informations personnelles'), {
            'fields': ('nom', 'prenom', 'email', 'matricule', 'telephone', 'unite_service', 'grade')
        }),
        (_('Sécurité'), {
            'fields': ('tentatives_connexion', 'compte_verrouille', 'date_verrouillage', 'mfa_active', 'statut_compte')
        }),
        (_('Profil'), {
            'fields': ('photo_profil', 'preferences_json', 'derniere_activite')
        }),
        (_('Permissions'), {
            'fields': ('is_active', 'is_staff', 'is_superuser', 'groups', 'user_permissions')
        }),
        (_('Dates importantes'), {
            'fields': ('last_login', 'date_joined')
        }),
    )
    list_display = ['username', 'matricule', 'nom', 'prenom', 'email', 'is_active', 'compte_verrouille']
    list_filter = ['is_active', 'is_staff', 'compte_verrouille', 'mfa_active', 'statut_compte']
    search_fields = ['username', 'nom', 'prenom', 'matricule', 'email']
    readonly_fields = ['last_login', 'date_joined', 'derniere_activite']


@admin.register(AuthRole)
class AuthRoleAdmin(admin.ModelAdmin):
    list_display = ['nom', 'niveau_acces', 'couleur', 'actif', 'date_creation']
    list_filter = ['actif', 'niveau_acces']
    search_fields = ['nom', 'description']


@admin.register(AuthPermission)
class AuthPermissionAdmin(admin.ModelAdmin):
    list_display = ['nom', 'codename', 'content_type', 'action', 'critique']
    list_filter = ['content_type', 'action', 'critique']
    search_fields = ['nom', 'codename', 'description']


@admin.register(AuthRolePermission)
class AuthRolePermissionAdmin(admin.ModelAdmin):
    list_display = ['role', 'permission', 'date_attribution', 'attribue_par']
    list_filter = ['role']
    search_fields = ['role__nom', 'permission__nom']


@admin.register(AuthUtilisateurRole)
class AuthUtilisateurRoleAdmin(admin.ModelAdmin):
    list_display = ['utilisateur', 'role', 'date_attribution', 'date_expiration', 'actif']
    list_filter = ['role', 'actif']
    search_fields = ['utilisateur__nom', 'utilisateur__prenom', 'role__nom']


@admin.register(Gendarmerie)
class GendarmerieAdmin(admin.ModelAdmin):
    list_display = ['nom', 'code', 'wilaya', 'commune', 'telephone']
    list_filter = ['wilaya']
    search_fields = ['nom', 'code', 'wilaya', 'commune']


@admin.register(Grade)
class GradeAdmin(admin.ModelAdmin):
    list_display = ['nom', 'code', 'niveau']
    ordering = ['-niveau']

