from django.contrib.auth.models import AbstractUser
from django.db import models

class UtilisateurModel(AbstractUser):
    """
    Modèle Utilisateur personnalisé pour le système SGIC
    """
    
    # Définition des choix de rôles (uniquement les rôles utilisés)
    ROLE_CHOICES = [
        ('Administrateur Système', 'Administrateur Système'),
        ('Observateur', 'Observateur'),
        ('Enquêteur Principal', 'Enquêteur Principal'),
        ('Analyste', 'Analyste'),
    ]
    
    STATUT_CHOICES = [
        ('actif', 'Actif'),
        ('inactif', 'Inactif'),
        ('suspendu', 'Suspendu'),
    ]
    
    email = models.EmailField(unique=True)
    grade = models.CharField(max_length=100, blank=True, null=True)
    matricule = models.CharField(max_length=50, unique=True, null=True, blank=True)
    
    # Informations personnelles
    nom = models.CharField(max_length=100, blank=True, null=True)
    prenom = models.CharField(max_length=100, blank=True, null=True)
    telephone = models.CharField(max_length=20, blank=True, null=True)
    dateNaissance = models.DateField(blank=True, null=True)
    adresse = models.TextField(blank=True, null=True)
    
    # Rôle avec contraintes
    role = models.CharField(
        max_length=100, 
        choices=ROLE_CHOICES,
        blank=True, 
        null=True,
        help_text="Rôle de l'utilisateur dans le système"
    )
    
    # Statut avec contraintes
    statut = models.CharField(
        max_length=20, 
        choices=STATUT_CHOICES,
        default='actif',
        blank=True, 
        null=True
    )

    dateCreation = models.DateField(blank=True, null=True)
    derniereConnexion = models.DateTimeField(blank=True, null=True)

    class Meta:
        verbose_name = 'Utilisateur'
        verbose_name_plural = 'Utilisateurs'
        ordering = ['-dateCreation']

    def __str__(self):
        if self.role:
            return f"{self.email} ({self.role})"
        return f"{self.email}"
    
    def get_full_name(self):
        """Retourne le nom complet de l'utilisateur"""
        if self.nom and self.prenom:
            return f"{self.prenom} {self.nom}"
        return self.username or self.email


# Importer les modèles de connexion
from .models_connection import UserConnectionLog, UserConnectionStats


