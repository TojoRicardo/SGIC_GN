from django.contrib.auth.models import AbstractUser
from django.db import models
from django.utils.translation import gettext_lazy as _


class User(AbstractUser):
    ROLE_CHOICES = [
        ('admin', 'Administrateur'),
        ('enqueteur', 'Enquêteur principal'),
        ('technicien', 'Technicien d’investigation'),
        ('observateur', 'Observateur externe'),
    ]

    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='enqueteur')
    matricule = models.CharField(max_length=20, blank=True, null=True)
    grade = models.CharField(max_length=50, blank=True, null=True)
    supervisor = models.ForeignKey('self', on_delete=models.SET_NULL, null=True, blank=True, related_name='subordinates')
    groups = models.ManyToManyField(
        'auth.Group',
        verbose_name=_('groups'),
        blank=True,
        help_text=_(
            'Les groupes auxquels cet utilisateur appartient.'
            ' Un utilisateur hérite des permissions de tous les groupes auquel il appartient.'
        ),
        related_name='enquetes_users',
        related_query_name='enquetes_user',
    )
    user_permissions = models.ManyToManyField(
        'auth.Permission',
        verbose_name=_('user permissions'),
        blank=True,
        help_text=_('Permissions spécifiques à cet utilisateur.'),
        related_name='enquetes_users',
        related_query_name='enquetes_user',
    )

    def __str__(self):
        return f"{self.username} ({self.get_role_display()})"


class Assignation(models.Model):
    enqueteur = models.ForeignKey(User, on_delete=models.CASCADE, limit_choices_to={'role': 'enqueteur'})
    titre = models.CharField(max_length=255)
    resume = models.TextField(blank=True)
    suspect = models.CharField(max_length=255)
    date_assignation = models.DateTimeField(auto_now_add=True)
    confirme = models.BooleanField(default=False)

    class Meta:
        verbose_name = "Assignation d'enquête"
        verbose_name_plural = "Assignations d'enquête"
        ordering = ['-date_assignation']

    def __str__(self):
        return f"{self.titre} → {self.enqueteur.username}"


class Preuve(models.Model):
    assignation = models.ForeignKey(Assignation, on_delete=models.CASCADE, related_name='preuves')
    fichier = models.FileField(upload_to='preuves/')
    description = models.TextField(blank=True)
    uploaded_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    date_upload = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'Preuve'
        verbose_name_plural = 'Preuves'
        ordering = ['-date_upload']

    def __str__(self):
        return f"Preuve {self.id} - {self.assignation.titre}"


class JournalAction(models.Model):
    ACTION_CHOICES = [
        ('assignation', 'Assignation'),
        ('confirmation', 'Confirmation'),
        ('cloture', 'Clôture'),
        ('ajout_preuve', 'Ajout de preuve'),
        ('modification', 'Modification'),
    ]

    utilisateur = models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    assignation = models.ForeignKey(Assignation, on_delete=models.CASCADE)
    action = models.CharField(max_length=50, choices=ACTION_CHOICES)
    date_action = models.DateTimeField(auto_now_add=True)
    details = models.TextField(blank=True)

    class Meta:
        verbose_name = 'Action journalisée'
        verbose_name_plural = 'Actions journalisées'
        ordering = ['-date_action']

    def __str__(self):
        return f"{self.action} par {self.utilisateur} sur {self.assignation}"


class EmailInterne(models.Model):
    destinataire = models.ForeignKey(User, on_delete=models.CASCADE)
    sujet = models.CharField(max_length=255)
    message = models.TextField()
    lu = models.BooleanField(default=False)
    date_envoi = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = 'E-mail interne'
        verbose_name_plural = 'E-mails internes'
        ordering = ['-date_envoi']

    def __str__(self):
        return f"Email à {self.destinataire.username} - {self.sujet}"

