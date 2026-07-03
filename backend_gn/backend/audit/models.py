"""
Models for audit app
Modèles pour la journalisation et l'audit
"""
from django.db import models
from django.contrib.auth import get_user_model
from django.contrib.contenttypes.models import ContentType
from django.contrib.contenttypes.fields import GenericForeignKey

User = get_user_model()


class AuditTrail(models.Model):
    """Trace d'audit pour toutes les actions du système"""
    ACTION_CHOICES = [
        ('CREATE', 'Création'),
        ('UPDATE', 'Modification'),
        ('DELETE', 'Suppression'),
        ('VIEW', 'Consultation'),
        ('LOGIN', 'Connexion'),
        ('LOGOUT', 'Déconnexion'),
        ('EXPORT', 'Export'),
        ('PRINT', 'Impression'),
    ]
    
    # Utilisateur
    user = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        related_name='audit_trails',
        verbose_name="Utilisateur"
    )
    
    # Action
    action = models.CharField(max_length=20, choices=ACTION_CHOICES, verbose_name="Action")
    description = models.TextField(verbose_name="Description")
    
    # Objet concerné (Generic Foreign Key)
    content_type = models.ForeignKey(
        ContentType,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )
    object_id = models.PositiveIntegerField(null=True, blank=True)
    content_object = GenericForeignKey('content_type', 'object_id')
    
    # Métadonnées
    ip_address = models.GenericIPAddressField(null=True, blank=True, verbose_name="Adresse IP")
    user_agent = models.TextField(blank=True, verbose_name="User Agent")
    
    # Données
    changes = models.JSONField(default=dict, verbose_name="Changements")
    metadata = models.JSONField(default=dict, verbose_name="Métadonnées")
    
    # Timestamp
    timestamp = models.DateTimeField(auto_now_add=True, verbose_name="Date et heure")
    
    class Meta:
        verbose_name = "Trace d'Audit"
        verbose_name_plural = "Traces d'Audit"
        ordering = ['-timestamp']
        indexes = [
            models.Index(fields=['-timestamp']),
            models.Index(fields=['user', '-timestamp']),
            models.Index(fields=['action', '-timestamp']),
        ]
    
    def __str__(self):
        return f"{self.user} - {self.get_action_display()} - {self.timestamp.strftime('%d/%m/%Y %H:%M')}"


class HistoriqueModification(models.Model):
    """Historique des modifications d'un objet"""
    # Objet modifié
    content_type = models.ForeignKey(ContentType, on_delete=models.CASCADE)
    object_id = models.PositiveIntegerField()
    content_object = GenericForeignKey('content_type', 'object_id')
    
    # Modification
    champ_modifie = models.CharField(max_length=200, verbose_name="Champ modifié")
    ancienne_valeur = models.TextField(blank=True, verbose_name="Ancienne valeur")
    nouvelle_valeur = models.TextField(blank=True, verbose_name="Nouvelle valeur")
    
    # Utilisateur
    modifie_par = models.ForeignKey(
        User,
        on_delete=models.SET_NULL,
        null=True,
        verbose_name="Modifié par"
    )
    
    # Timestamp
    date_modification = models.DateTimeField(auto_now_add=True, verbose_name="Date de modification")
    
    class Meta:
        verbose_name = "Historique de Modification"
        verbose_name_plural = "Historiques de Modifications"
        ordering = ['-date_modification']
    
    def __str__(self):
        return f"{self.champ_modifie} - {self.date_modification.strftime('%d/%m/%Y %H:%M')}"

