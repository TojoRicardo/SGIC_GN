"""
Models for notifications app
Modèles pour le système de notifications
"""
from django.db import models
from django.contrib.auth import get_user_model

User = get_user_model()


class Notification(models.Model):
    """Notification pour un utilisateur"""
    TYPE_CHOICES = [
        ('INFO', 'Information'),
        ('WARNING', 'Avertissement'),
        ('ERROR', 'Erreur'),
        ('SUCCESS', 'Succès'),
        ('ALERT', 'Alerte'),
    ]
    
    CANAL_CHOICES = [
        ('EMAIL', 'Email'),
        ('SMS', 'SMS'),
        ('IN_APP', 'In-App'),
    ]
    
    destinataire = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='notifications',
        verbose_name="Destinataire"
    )
    
    # Contenu
    type_notification = models.CharField(max_length=20, choices=TYPE_CHOICES, verbose_name="Type")
    titre = models.CharField(max_length=200, verbose_name="Titre")
    message = models.TextField(verbose_name="Message")
    
    # Canal
    canal = models.CharField(max_length=20, choices=CANAL_CHOICES, verbose_name="Canal")
    
    # Statut
    lu = models.BooleanField(default=False, verbose_name="Lu")
    date_lecture = models.DateTimeField(null=True, blank=True, verbose_name="Date de lecture")
    
    envoye = models.BooleanField(default=False, verbose_name="Envoyé")
    date_envoi = models.DateTimeField(null=True, blank=True, verbose_name="Date d'envoi")
    
    # Lien
    lien = models.URLField(blank=True, verbose_name="Lien")
    
    # Métadonnées
    metadata = models.JSONField(default=dict, verbose_name="Métadonnées")
    
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        verbose_name = "Notification"
        verbose_name_plural = "Notifications"
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['destinataire', '-created_at']),
            models.Index(fields=['lu', '-created_at']),
        ]
    
    def __str__(self):
        return f"{self.titre} - {self.destinataire}"


class EmailLog(models.Model):
    """Log des emails envoyés"""
    STATUS_CHOICES = [
        ('PENDING', 'En attente'),
        ('SENT', 'Envoyé'),
        ('FAILED', 'Échoué'),
    ]
    
    destinataire_email = models.EmailField(verbose_name="Email destinataire")
    sujet = models.CharField(max_length=300, verbose_name="Sujet")
    corps = models.TextField(verbose_name="Corps du message")
    
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='PENDING', verbose_name="Statut")
    erreur = models.TextField(blank=True, verbose_name="Message d'erreur")
    
    date_creation = models.DateTimeField(auto_now_add=True, verbose_name="Date de création")
    date_envoi = models.DateTimeField(null=True, blank=True, verbose_name="Date d'envoi")
    
    tentatives = models.IntegerField(default=0, verbose_name="Nombre de tentatives")
    
    class Meta:
        verbose_name = "Log Email"
        verbose_name_plural = "Logs Emails"
        ordering = ['-date_creation']
    
    def __str__(self):
        return f"{self.sujet} - {self.destinataire_email}"


class SMSLog(models.Model):
    """Log des SMS envoyés"""
    STATUS_CHOICES = [
        ('PENDING', 'En attente'),
        ('SENT', 'Envoyé'),
        ('FAILED', 'Échoué'),
    ]
    
    destinataire_telephone = models.CharField(max_length=20, verbose_name="Téléphone destinataire")
    message = models.TextField(verbose_name="Message")
    
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='PENDING', verbose_name="Statut")
    erreur = models.TextField(blank=True, verbose_name="Message d'erreur")
    
    date_creation = models.DateTimeField(auto_now_add=True, verbose_name="Date de création")
    date_envoi = models.DateTimeField(null=True, blank=True, verbose_name="Date d'envoi")
    
    tentatives = models.IntegerField(default=0, verbose_name="Nombre de tentatives")
    
    class Meta:
        verbose_name = "Log SMS"
        verbose_name_plural = "Logs SMS"
        ordering = ['-date_creation']
    
    def __str__(self):
        return f"SMS vers {self.destinataire_telephone}"

