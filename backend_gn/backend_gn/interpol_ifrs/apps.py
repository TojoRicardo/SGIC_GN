from django.apps import AppConfig


class InterpolIfrsConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'interpol_ifrs'
    verbose_name = 'INTERPOL IFRS - Système de Reconnaissance Faciale'
    
    def ready(self):
        """Importer les signals quand l'app est prête"""
        import interpol_ifrs.signals  # noqa
