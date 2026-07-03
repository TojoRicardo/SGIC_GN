from django.conf import settings
from django.contrib.auth import get_user_model
from django.core.mail import send_mail
from django.db.models.signals import post_save, pre_save
from django.dispatch import receiver

from .models import AssignationEnquete, EmailNotification, EmailInterne

User = get_user_model()


@receiver(post_save, sender=AssignationEnquete)
def send_assignation_email(sender, instance, created, **kwargs):
    """
    Envoie automatiquement un e-mail à l'enquêteur lorsqu'une assignation est créée.
    """
    if not created:
        return

    enqueteur = instance.enqueteur
    if not enqueteur or not enqueteur.email:
        return

    dossier = instance.dossier
    dossier_titre = getattr(dossier, 'titre', None) or getattr(dossier, 'numero_fiche', 'Dossier')

    subject = "Nouvelle Assignation d’Enquête"
    message = (
        f"Bonjour {enqueteur.get_full_name() or enqueteur.username},\n\n"
        f"Vous avez été assigné au dossier « {dossier_titre} ».\n"
        f"Date d’assignation : {instance.date_assignation.strftime('%d/%m/%Y %H:%M')}\n"
        f"État : {dict(AssignationEnquete.EtatChoices.choices).get(instance.etat_enquete, instance.etat_enquete)}\n\n"
        "Merci de vous connecter à la plateforme pour consulter les détails et assurer le suivi de l’enquête.\n\n"
        "Ceci est un message automatique, merci de ne pas y répondre."
    )

    send_mail(
        subject=subject,
        message=message,
        from_email=getattr(settings, 'DEFAULT_FROM_EMAIL', 'noreply@gendarmerie.mg'),
        recipient_list=[enqueteur.email],
        fail_silently=True,
    )

    if created:
        EmailNotification.objects.create(
            assignation=instance,
            destinataire=enqueteur,
            sujet=subject,
            message=message,
        )

        EmailInterne.objects.create(
            expediteur=getattr(instance, '_assigned_by', None),
            destinataire=enqueteur,
            sujet=subject,
            message=message,
            lien_action=f"/assignations/{instance.id}/"
        )
        return

    previous_etat = getattr(instance, '_previous_etat', None)
    if previous_etat != instance.etat_enquete and instance.etat_enquete == AssignationEnquete.EtatChoices.CLOTUREE:
        expediteur = getattr(instance, '_assigned_by', None)
        destinataires = {instance.enqueteur}
        administrateurs = User.objects.filter(role__icontains='administrateur', is_active=True)
        destinataires.update(administrateurs)

        for dest in destinataires:
            if not dest:
                continue
            closure_subject = f"Dossier clôturé - {dossier_titre}"
            closure_message = (
                f"Bonjour {dest.get_full_name() or dest.username},\n\n"
                f"L'enquête liée au dossier « {dossier_titre} » a été clôturée.\n"
                f"Commentaire final : {instance.commentaire or 'N/A'}\n\n"
                "Consultez la plateforme pour les détails de clôture.\n"
            )

            if dest.email:
                send_mail(
                    subject=closure_subject,
                    message=closure_message,
                    from_email=getattr(settings, 'DEFAULT_FROM_EMAIL', 'noreply@gendarmerie.mg'),
                    recipient_list=[dest.email],
                    fail_silently=True,
                )

            EmailInterne.objects.create(
                expediteur=expediteur,
                destinataire=dest,
                sujet=closure_subject,
                message=closure_message,
                lien_action=f"/assignations/{instance.id}/"
            )


@receiver(pre_save, sender=AssignationEnquete)
def track_assigner(sender, instance, **kwargs):
    """
    Capture l'utilisateur ayant créé l'assignation si disponible (injecté via serializer)
    et conserve l'état précédent pour les notifications.
    """
    if not hasattr(instance, '_assigned_by'):
        instance._assigned_by = None

    if instance.pk and not hasattr(instance, '_previous_etat'):
        previous = AssignationEnquete.objects.filter(pk=instance.pk).values('etat_enquete').first()
        instance._previous_etat = previous['etat_enquete'] if previous else None

