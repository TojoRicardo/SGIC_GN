from django.apps import AppConfig


class BiometricsConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'biometrics'
    verbose_name = 'Biométrie et Reconnaissance Faciale'
    
    def ready(self):
        """Import signals when Django starts"""
        import biometrics.signals  # noqa

