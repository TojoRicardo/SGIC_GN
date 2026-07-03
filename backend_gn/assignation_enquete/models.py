from django.conf import settings
from django.db import models


class AssignationEnquete(models.Model):
    """Assignation d'un enquêteur sur un dossier criminel."""

    class EtatChoices(models.TextChoices):
        EN_ATTENTE = 'en_attente', 'En attente'
        EN_COURS = 'en_cours', 'En cours'
        CLOTUREE = 'cloturee', 'Clôturée'

    dossier = models.ForeignKey(
        'criminel.CriminalFicheCriminelle',
        on_delete=models.CASCADE,
        related_name='assignations_enquete',
        verbose_name='Dossier criminel'
    )
    enqueteur = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='assignations_enquete',
        verbose_name='Enquêteur'
    )
    date_assignation = models.DateTimeField(auto_now_add=True, verbose_name="Date d'assignation")
    etat_enquete = models.CharField(
        max_length=20,
        choices=EtatChoices.choices,
        default=EtatChoices.EN_ATTENTE,
        verbose_name="État de l'enquête"
    )
    commentaire = models.TextField(blank=True, verbose_name='Commentaire')

    class Meta:
        verbose_name = "Assignation d'enquête"
        verbose_name_plural = "Assignations d'enquête"
        ordering = ['-date_assignation']
        unique_together = ('dossier', 'enqueteur')

    def __str__(self):
        return f"{self.dossier} → {self.enqueteur}"


class EmailNotification(models.Model):
    """Historique des emails envoyés lors des assignations."""

    assignation = models.ForeignKey(
        AssignationEnquete,
        on_delete=models.CASCADE,
        related_name='emails_envoyes',
        verbose_name='Assignation liée'
    )
    destinataire = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='emails_assignations',
        verbose_name='Destinataire'
    )
    sujet = models.CharField(max_length=255, verbose_name='Sujet')
    message = models.TextField(verbose_name='Message')
    date_envoi = models.DateTimeField(auto_now_add=True, verbose_name='Date d\'envoi')

    class Meta:
        verbose_name = 'Email d’assignation'
        verbose_name_plural = 'Emails d’assignation'
        ordering = ['-date_envoi']

    def __str__(self):
        return f"{self.sujet} ({self.destinataire})"


class EmailInterneQuerySet(models.QuerySet):
    def inbox_for(self, user):
        return self.filter(destinataire=user)

    def sent_by(self, user):
        return self.filter(expediteur=user)


class EmailInterne(models.Model):
    """Messagerie interne pour le suivi des procédures judiciaires."""

    expediteur = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='emails_envoyes',
        verbose_name='Expéditeur'
    )
    destinataire = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='emails_recus',
        verbose_name='Destinataire'
    )
    sujet = models.CharField(max_length=200, verbose_name='Sujet')
    message = models.TextField(verbose_name='Message')
    lu = models.BooleanField(default=False, verbose_name='Lu')
    date_envoi = models.DateTimeField(auto_now_add=True, verbose_name='Date d\'envoi')
    lien_action = models.URLField(blank=True, null=True, verbose_name='Lien associé')
    reponse_a = models.ForeignKey(
        'self',
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name='reponses',
        verbose_name='Réponse à'
    )

    objects = EmailInterneQuerySet.as_manager()

    class Meta:
        verbose_name = 'E-mail interne'
        verbose_name_plural = 'E-mails internes'
        ordering = ['-date_envoi']
        indexes = [
            models.Index(fields=['destinataire', 'lu']),
            models.Index(fields=['expediteur', '-date_envoi']),
        ]

    def __str__(self):
        destinataire = getattr(self.destinataire, 'username', self.destinataire_id)
        return f"{self.sujet} ({destinataire})"

