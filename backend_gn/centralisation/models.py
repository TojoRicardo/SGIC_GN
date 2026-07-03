"""
Modèles pour la centralisation des données des provinces
Gestion de la synchronisation automatique backend → backend
"""

from django.db import models


class Province(models.Model):
    """
    Modèle Province - Représente une province dans le système
    """
    nom = models.CharField(max_length=100, unique=True)
    code = models.CharField(max_length=10, unique=True)
    adresse_ip = models.GenericIPAddressField(blank=True, null=True)
    derniere_sync = models.DateTimeField(blank=True, null=True)
    
    def __str__(self):
        return self.nom


class Synchronisation(models.Model):
    """
    Modèle Synchronisation - Enregistre les logs de synchronisation
    """
    STATUT_CHOICES = [
        ('en_cours', 'En cours'),
        ('termine', 'Terminé'),
        ('erreur', 'Erreur')
    ]
    
    province = models.ForeignKey(
        Province,
        on_delete=models.CASCADE,
        related_name='syncs'
    )
    date_sync = models.DateTimeField(auto_now_add=True)
    donnees_envoyees = models.IntegerField(default=0)
    statut = models.CharField(
        max_length=30,
        choices=STATUT_CHOICES,
        default='en_cours'
    )
    message = models.TextField(blank=True, null=True)
    
    def __str__(self):
        return f"{self.province.nom} - {self.date_sync.strftime('%Y-%m-%d %H:%M')}"
