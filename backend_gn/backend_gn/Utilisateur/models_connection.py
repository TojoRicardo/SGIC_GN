"""
Modèles pour le tracking et la détection des connexions utilisateurs
"""
from django.db import models
from django.contrib.auth import get_user_model
from django.utils import timezone
import uuid

User = get_user_model()


class UserConnectionLog(models.Model):
    """
    Historique des connexions utilisateurs avec détection automatique
    """
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='connection_logs')
    
    # Informations de connexion
    login_time = models.DateTimeField(default=timezone.now)
    logout_time = models.DateTimeField(null=True, blank=True)
    is_active = models.BooleanField(default=True)
    
    # Détails de la session
    ip_address = models.GenericIPAddressField(null=True, blank=True)
    user_agent = models.TextField(blank=True, null=True)
    device_type = models.CharField(max_length=50, blank=True, null=True)  # Desktop, Mobile, Tablet
    browser = models.CharField(max_length=100, blank=True, null=True)
    
    # Localisation (optionnel)
    country = models.CharField(max_length=100, blank=True, null=True)
    city = models.CharField(max_length=100, blank=True, null=True)
    
    # Informations utilisateur au moment de la connexion
    user_role = models.CharField(max_length=100, blank=True, null=True)
    user_email = models.EmailField(blank=True, null=True)
    user_name = models.CharField(max_length=200, blank=True, null=True)
    
    # Redirection effectuée
    redirect_url = models.CharField(max_length=500, blank=True, null=True)
    redirect_success = models.BooleanField(default=False)
    
    # Méta-données
    session_duration = models.IntegerField(null=True, blank=True, help_text="Durée en secondes")
    last_activity = models.DateTimeField(default=timezone.now)
    
    class Meta:
        db_table = 'utilisateur_connection_log'
        ordering = ['-login_time']
        indexes = [
            models.Index(fields=['user', '-login_time']),
            models.Index(fields=['is_active']),
            models.Index(fields=['-login_time']),
        ]
        verbose_name = 'Connexion Utilisateur'
        verbose_name_plural = 'Connexions Utilisateurs'

    def __str__(self):
        return f"{self.user.email} - {self.login_time.strftime('%Y-%m-%d %H:%M:%S')}"

    def calculate_session_duration(self):
        """Calcule la durée de la session en secondes"""
        if self.logout_time:
            duration = (self.logout_time - self.login_time).total_seconds()
            self.session_duration = int(duration)
            return self.session_duration
        elif self.is_active:
            # Session encore active
            duration = (timezone.now() - self.login_time).total_seconds()
            return int(duration)
        return 0

    def end_session(self):
        """Termine la session actuelle"""
        self.logout_time = timezone.now()
        self.is_active = False
        self.calculate_session_duration()
        self.save()

    @classmethod
    def get_active_connections(cls):
        """Retourne toutes les connexions actives"""
        return cls.objects.filter(is_active=True).select_related('user')

    @classmethod
    def get_active_connections_by_role(cls, role):
        """Retourne les connexions actives pour un rôle spécifique"""
        return cls.objects.filter(
            is_active=True,
            user_role=role
        ).select_related('user')

    @classmethod
    def get_user_active_sessions(cls, user):
        """Retourne les sessions actives d'un utilisateur"""
        return cls.objects.filter(user=user, is_active=True)

    @classmethod
    def end_all_user_sessions(cls, user):
        """Termine toutes les sessions actives d'un utilisateur"""
        active_sessions = cls.get_user_active_sessions(user)
        for session in active_sessions:
            session.end_session()


class UserConnectionStats(models.Model):
    """
    Statistiques agrégées des connexions par utilisateur
    """
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='connection_stats')
    
    # Compteurs
    total_connections = models.IntegerField(default=0)
    failed_login_attempts = models.IntegerField(default=0)
    last_failed_login = models.DateTimeField(null=True, blank=True)
    
    # Durées moyennes
    average_session_duration = models.IntegerField(null=True, blank=True, help_text="En secondes")
    longest_session_duration = models.IntegerField(null=True, blank=True, help_text="En secondes")
    
    # Dernière connexion
    last_login_ip = models.GenericIPAddressField(null=True, blank=True)
    last_login_device = models.CharField(max_length=50, blank=True, null=True)
    last_login_location = models.CharField(max_length=200, blank=True, null=True)
    
    # Alertes de sécurité
    suspicious_login_count = models.IntegerField(default=0)
    is_locked = models.BooleanField(default=False)
    locked_until = models.DateTimeField(null=True, blank=True)
    
    # Méta-données
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        db_table = 'utilisateur_connection_stats'
        verbose_name = 'Statistiques de Connexion'
        verbose_name_plural = 'Statistiques de Connexions'

    def __str__(self):
        return f"Stats - {self.user.email}"

    def increment_connections(self):
        """Incrémente le compteur de connexions"""
        self.total_connections += 1
        self.save()

    def record_failed_login(self):
        """Enregistre une tentative de connexion échouée"""
        self.failed_login_attempts += 1
        self.last_failed_login = timezone.now()
        
        # Verrouiller après 5 tentatives échouées
        if self.failed_login_attempts >= 5:
            self.is_locked = True
            self.locked_until = timezone.now() + timezone.timedelta(minutes=30)
        
        self.save()

    def reset_failed_attempts(self):
        """Réinitialise les tentatives échouées après une connexion réussie"""
        self.failed_login_attempts = 0
        self.last_failed_login = None
        self.is_locked = False
        self.locked_until = None
        self.save()

    def update_stats(self):
        """Met à jour les statistiques basées sur les logs de connexion"""
        logs = UserConnectionLog.objects.filter(user=self.user, logout_time__isnull=False)
        
        if logs.exists():
            # Calculer la durée moyenne
            durations = [log.session_duration for log in logs if log.session_duration]
            if durations:
                self.average_session_duration = int(sum(durations) / len(durations))
                self.longest_session_duration = max(durations)
        
        # Dernière connexion
        last_log = UserConnectionLog.objects.filter(user=self.user).first()
        if last_log:
            self.last_login_ip = last_log.ip_address
            self.last_login_device = last_log.device_type
            self.last_login_location = f"{last_log.city}, {last_log.country}" if last_log.city else None
        
        self.save()

