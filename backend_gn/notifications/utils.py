"""Utilitaires pour la création de notifications."""

import logging

from django.contrib.auth import get_user_model

from .models import Notification

logger = logging.getLogger(__name__)
User = get_user_model()


def creer_notification(utilisateur, titre, message, type='info', lien=None):
    """Crée une notification pour un utilisateur."""
    if utilisateur is None:
        return None
    return Notification.objects.create(
        utilisateur=utilisateur,
        titre=titre,
        message=message,
        type=type,
        lien=lien,
    )


def creer_notification_pour_role(role, titre, message, type='info', lien=None):
    """Crée une notification pour tous les utilisateurs ayant le rôle indiqué."""
    utilisateurs = User.objects.filter(role__icontains=role, is_active=True)
    notifications = []
    for utilisateur in utilisateurs:
        try:
            notifications.append(
                creer_notification(
                    utilisateur=utilisateur,
                    titre=titre,
                    message=message,
                    type=type,
                    lien=lien,
                )
            )
        except Exception as exc:
            logger.error(
                "Erreur lors de la création de notification pour %s: %s",
                utilisateur.username,
                exc,
            )
    return notifications
