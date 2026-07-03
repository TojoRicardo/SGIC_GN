from django.apps import AppConfig


class EnquetesConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'enquetes'
    verbose_name = 'Gestion des enquêtes criminelles'

    def ready(self):
        # Import des signaux pour enregistrement des receivers
        from . import signals  # noqa: F401

