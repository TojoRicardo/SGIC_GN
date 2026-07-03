from django.conf import settings
from django.core.mail import send_mail
from django.db.models.signals import post_save
from django.dispatch import receiver

from .models import Assignation, EmailInterne, JournalAction, Preuve


@receiver(post_save, sender=Assignation)
def send_assignation_notifications(sender, instance, created, **kwargs):
    """
    Envoi d'une notification interne (et par email si disponible) lors d'une nouvelle assignation.
    """
    if not created:
        return

    enqueteur = instance.enqueteur

    sujet = f"Nouvelle assignation : {instance.titre}"
    corps_message = (
        f"Vous avez été assigné au dossier : {instance.titre}\n"
        f"Suspect : {instance.suspect}\n"
        f"Résumé : {instance.resume}\n\n"
        f"Veuillez confirmer la prise en charge de l'enquête."
    )

    # Enregistrement dans la messagerie interne
    EmailInterne.objects.create(
        destinataire=enqueteur,
        sujet=sujet,
        message=corps_message,
    )

    # Envoi d'un email si l'utilisateur possède une adresse
    if enqueteur.email:
        send_mail(
            sujet,
            corps_message,
            getattr(settings, 'DEFAULT_FROM_EMAIL', 'noreply@gendarmerie.mg'),
            [enqueteur.email],
            fail_silently=True,
        )

    # Journalisation de l'action
    JournalAction.objects.create(
        utilisateur=enqueteur,
        assignation=instance,
        action='assignation',
        details='Assignation envoyée à l’enquêteur',
    )


@receiver(post_save, sender=Assignation)
def journal_confirmation(sender, instance, created, **kwargs):
    """
    Journalisation de la confirmation d'une assignation.
    """
    if not instance.confirme:
        return

    JournalAction.objects.create(
        utilisateur=instance.enqueteur,
        assignation=instance,
        action='confirmation',
        details='Assignation confirmée',
    )


@receiver(post_save, sender=Preuve)
def notify_preuve(sender, instance, created, **kwargs):
    """
    Notification à l'équipe lorsqu'une nouvelle preuve est ajoutée au dossier.
    """
    if not created:
        return

    assignation = instance.assignation
    description = instance.description or "Une nouvelle preuve a été ajoutée."
    auteur = instance.uploaded_by

    auteur_username = getattr(auteur, 'username', 'Utilisateur inconnu')

    message = (
        f"Une nouvelle preuve a été ajoutée pour l'assignation {assignation.titre}.\n"
        f"Ajoutée par : {auteur_username}.\n"
        f"Description : {description}"
    )
    sujet = f"Nouveau fichier pour {assignation.titre}"

    destinataires = [assignation.enqueteur]

    for destinataire in destinataires:
        EmailInterne.objects.create(
            destinataire=destinataire,
            sujet=sujet,
            message=message,
        )

        if destinataire.email:
            send_mail(
                sujet,
                message,
                getattr(settings, 'DEFAULT_FROM_EMAIL', 'noreply@gendarmerie.mg'),
                [destinataire.email],
                fail_silently=True,
            )

    JournalAction.objects.create(
        utilisateur=auteur,
        assignation=assignation,
        action='ajout_preuve',
        details=f"Preuve {instance.fichier.name} ajoutée",
    )

