"""
Models for authentication app
Modèles pour la gestion des utilisateurs, rôles, permissions et sécurité
"""
from django.contrib.auth.models import AbstractUser
from django.db import models
import uuid


class AuthUtilisateur(AbstractUser):
    """Utilisateur principal du système avec fonctionnalités de sécurité avancées"""
    uuid = models.UUIDField(default=uuid.uuid4, unique=True, editable=False)
    matricule = models.CharField(max_length=20, unique=True)
    nom = models.CharField(max_length=100)
    prenom = models.CharField(max_length=100)
    telephone = models.CharField(max_length=20, blank=True, null=True)
    unite_service = models.CharField(max_length=100, blank=True, null=True)
    grade = models.CharField(max_length=50, blank=True, null=True)
    
    # Sécurité
    tentatives_connexion = models.IntegerField(default=0)
    compte_verrouille = models.BooleanField(default=False)
    date_verrouillage = models.DateTimeField(blank=True, null=True)
    secret_mfa = models.CharField(max_length=255, blank=True, null=True)
    mfa_active = models.BooleanField(default=False)
    
    # Statut
    statut_compte = models.ForeignKey(
        'referentiels.RefStatutCompte',
        on_delete=models.SET_DEFAULT,
        default=1
    )
    
    # Profil
    photo_profil = models.ImageField(upload_to='users/profils/', blank=True, null=True)
    preferences_json = models.JSONField(default=dict, blank=True)
    derniere_activite = models.DateTimeField(blank=True, null=True)
    
    # Traçabilité
    adresse_ip_creation = models.GenericIPAddressField(blank=True, null=True)
    user_agent_creation = models.TextField(blank=True, null=True)
    created_by = models.ForeignKey(
        'self',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='utilisateurs_crees'
    )
    updated_by = models.ForeignKey(
        'self',
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='utilisateurs_modifies'
    )
    
    class Meta:
        verbose_name = "Utilisateur"
        verbose_name_plural = "Utilisateurs"
        ordering = ['nom', 'prenom']
    
    def __str__(self):
        return f"{self.nom} {self.prenom} ({self.matricule})"


class AuthRole(models.Model):
    """Rôles utilisateur dans le système"""
    nom = models.CharField(max_length=50, unique=True)
    description = models.TextField(blank=True, null=True)
    niveau_acces = models.IntegerField(default=1)
    couleur = models.CharField(max_length=7, default='#6c757d')
    actif = models.BooleanField(default=True)
    date_creation = models.DateTimeField(auto_now_add=True)
    created_by = models.ForeignKey(
        AuthUtilisateur,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )
    
    class Meta:
        verbose_name = "Rôle"
        verbose_name_plural = "Rôles"
        ordering = ['-niveau_acces', 'nom']
    
    def __str__(self):
        return self.nom


class AuthPermission(models.Model):
    """Permissions système"""
    nom = models.CharField(max_length=100, unique=True)
    codename = models.CharField(max_length=100, unique=True)
    content_type = models.CharField(max_length=50)
    action = models.CharField(max_length=20)
    description = models.TextField(blank=True, null=True)
    critique = models.BooleanField(default=False)
    
    class Meta:
        verbose_name = "Permission"
        verbose_name_plural = "Permissions"
        ordering = ['content_type', 'action']
    
    def __str__(self):
        return self.nom


class AuthRolePermission(models.Model):
    """Association entre rôles et permissions"""
    role = models.ForeignKey(AuthRole, on_delete=models.CASCADE)
    permission = models.ForeignKey(AuthPermission, on_delete=models.CASCADE)
    date_attribution = models.DateTimeField(auto_now_add=True)
    attribue_par = models.ForeignKey(
        AuthUtilisateur,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )
    
    class Meta:
        unique_together = ('role', 'permission')
        verbose_name = "Rôle-Permission"
        verbose_name_plural = "Rôles-Permissions"
    
    def __str__(self):
        return f"{self.role} - {self.permission}"


class AuthUtilisateurRole(models.Model):
    """Attribution de rôles aux utilisateurs"""
    utilisateur = models.ForeignKey(AuthUtilisateur, on_delete=models.CASCADE)
    role = models.ForeignKey(AuthRole, on_delete=models.CASCADE)
    date_attribution = models.DateTimeField(auto_now_add=True)
    date_expiration = models.DateTimeField(blank=True, null=True)
    attribue_par = models.ForeignKey(
        AuthUtilisateur,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='roles_attribues'
    )
    actif = models.BooleanField(default=True)
    
    class Meta:
        unique_together = ('utilisateur', 'role')
        verbose_name = "Utilisateur-Rôle"
        verbose_name_plural = "Utilisateurs-Rôles"
    
    def __str__(self):
        return f"{self.utilisateur} - {self.role}"


# Garde les anciens modèles pour compatibilité
class Grade(models.Model):
    """Grades de la gendarmerie"""
    nom = models.CharField(max_length=100, unique=True)
    code = models.CharField(max_length=20, unique=True)
    niveau = models.IntegerField(default=0)
    description = models.TextField(blank=True)
    
    class Meta:
        verbose_name = "Grade"
        verbose_name_plural = "Grades"
        ordering = ['-niveau']
    
    def __str__(self):
        return self.nom


class Gendarmerie(models.Model):
    """Unités de gendarmerie"""
    nom = models.CharField(max_length=200)
    code = models.CharField(max_length=50, unique=True)
    wilaya = models.CharField(max_length=100)
    commune = models.CharField(max_length=100, blank=True)
    adresse = models.TextField(blank=True)
    telephone = models.CharField(max_length=20, blank=True)
    email = models.EmailField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        verbose_name = "Gendarmerie"
        verbose_name_plural = "Gendarmeries"
        ordering = ['wilaya', 'nom']
    
    def __str__(self):
        return f"{self.nom} - {self.wilaya}"


# Alias pour compatibilité
User = AuthUtilisateur
Role = AuthRole

