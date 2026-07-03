"""
Modèles pour la gestion des OTP (One-Time Password) et MFA
"""

from django.db import models
from django.conf import settings
from django.utils import timezone
from datetime import timedelta

User = settings.AUTH_USER_MODEL


class OTPVerification(models.Model):
    """
    Modèle pour stocker les codes OTP temporaires pour l'authentification MFA.
    """
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='otp_verifications',
        verbose_name='Utilisateur'
    )
    
    secret_key = models.CharField(
        max_length=64,
        verbose_name='Clé secrète',
        help_text='Clé secrète pour générer/vérifier l\'OTP'
    )
    
    otp_code = models.CharField(
        max_length=10,
        blank=True,
        null=True,
        verbose_name='Code OTP',
        help_text='Code OTP généré (optionnel, pour historique)'
    )
    
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name='Date de création',
        db_index=True
    )
    
    expires_at = models.DateTimeField(
        verbose_name='Date d\'expiration',
        help_text='Date d\'expiration du code OTP (5 minutes par défaut)'
    )
    
    is_verified = models.BooleanField(
        default=False,
        verbose_name='Vérifié',
        help_text='Indique si le code OTP a été vérifié avec succès'
    )
    
    verified_at = models.DateTimeField(
        null=True,
        blank=True,
        verbose_name='Date de vérification'
    )
    
    ip_address = models.GenericIPAddressField(
        null=True,
        blank=True,
        verbose_name='Adresse IP',
        help_text='Adresse IP de la requête de vérification'
    )
    
    method = models.CharField(
        max_length=20,
        choices=[
            ('email', 'Email'),
            ('totp', 'TOTP (Google Authenticator)'),
            ('sms', 'SMS'),
        ],
        default='email',
        verbose_name='Méthode',
        help_text='Méthode utilisée pour envoyer/générer l\'OTP'
    )
    
    attempts = models.IntegerField(
        default=0,
        verbose_name='Tentatives',
        help_text='Nombre de tentatives de vérification'
    )
    
    max_attempts = models.IntegerField(
        default=5,
        verbose_name='Tentatives maximales',
        help_text='Nombre maximum de tentatives autorisées'
    )
    
    blocked_until = models.DateTimeField(
        null=True,
        blank=True,
        verbose_name='Bloqué jusqu\'à',
        help_text='Date jusqu\'à laquelle l\'utilisateur est bloqué après échecs répétés'
    )
    
    class Meta:
        verbose_name = 'Vérification OTP'
        verbose_name_plural = 'Vérifications OTP'
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['user', '-created_at']),
            models.Index(fields=['is_verified', 'expires_at']),
        ]
    
    def __str__(self):
        return f"OTP pour {self.user.username} - {self.created_at.strftime('%Y-%m-%d %H:%M')}"
    
    def is_expired(self):
        """Vérifie si le code OTP a expiré."""
        return timezone.now() > self.expires_at
    
    def is_valid(self):
        """Vérifie si le code OTP est valide (non expiré, non vérifié, tentatives restantes, non bloqué)."""
        if self.is_verified:
            return False
        if self.is_expired():
            return False
        if self.attempts >= self.max_attempts:
            return False
        if self.is_blocked():
            return False
        return True
    
    def is_blocked(self):
        """Vérifie si l'utilisateur est temporairement bloqué."""
        if self.blocked_until:
            from django.utils import timezone
            return timezone.now() < self.blocked_until
        return False
    
    def increment_attempts(self):
        """Incrémente le nombre de tentatives et bloque si nécessaire."""
        from django.utils import timezone
        from datetime import timedelta
        
        self.attempts += 1
        
        # Bloquer si le nombre maximum de tentatives est atteint
        if self.attempts >= self.max_attempts:
            self.blocked_until = timezone.now() + timedelta(seconds=300)  # 5 minutes
        
        self.save(update_fields=['attempts', 'blocked_until'])
    
    def mark_as_verified(self, ip_address=None):
        """Marque le code OTP comme vérifié."""
        self.is_verified = True
        self.verified_at = timezone.now()
        if ip_address:
            self.ip_address = ip_address
        self.save(update_fields=['is_verified', 'verified_at', 'ip_address'])


class MFASecret(models.Model):
    """
    Modèle pour stocker les clés secrètes TOTP des utilisateurs (pour Google Authenticator).
    """
    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name='mfa_secret',
        verbose_name='Utilisateur'
    )
    
    secret_key = models.CharField(
        max_length=64,
        verbose_name='Clé secrète TOTP',
        help_text='Clé secrète pour générer les codes TOTP'
    )
    
    backup_codes = models.JSONField(
        default=list,
        blank=True,
        verbose_name='Codes de secours',
        help_text='Codes de secours à usage unique'
    )
    
    is_active = models.BooleanField(
        default=False,
        verbose_name='Actif',
        help_text='Indique si le MFA TOTP est activé pour cet utilisateur'
    )
    
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name='Date de création'
    )
    
    last_used = models.DateTimeField(
        null=True,
        blank=True,
        verbose_name='Dernière utilisation'
    )
    
    class Meta:
        verbose_name = 'Clé secrète MFA'
        verbose_name_plural = 'Clés secrètes MFA'
    
    def __str__(self):
        return f"MFA Secret pour {self.user.username} - {'Actif' if self.is_active else 'Inactif'}"

