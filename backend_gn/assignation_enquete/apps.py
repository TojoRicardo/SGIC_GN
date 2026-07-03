from django.apps import AppConfig


class AssignationEnqueteConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'assignation_enquete'
    verbose_name = "Assignations d'enquête"

    def ready(self):
        # Import des signaux pour envoi automatique des emails
        from . import signals  # noqa: F401

