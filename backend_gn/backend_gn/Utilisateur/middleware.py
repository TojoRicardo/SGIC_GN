"""
Middleware pour la gestion des permissions et le tracking des sessions
"""
# pylint: disable=import-error
from django.utils.deprecation import MiddlewareMixin
from .session_tracker import SessionTracker
from .audit_middleware import AuditMiddleware


class SessionTrackingMiddleware(MiddlewareMixin):
    """
    Middleware pour rafraîchir automatiquement l'activité des utilisateurs
    à chaque requête authentifiée
    """
    
    def process_request(self, request):
        """
        Rafraîchit l'activité de l'utilisateur pour chaque requête
        """
        if request.user and request.user.is_authenticated:
            # Rafraîchir l'activité de l'utilisateur
            SessionTracker.refresh_user_activity(request.user)
        
        return None


class PermissionCheckMiddleware(MiddlewareMixin):
    """
    Middleware optionnel pour logger les tentatives d'accès non autorisées
    """
    
    def process_response(self, request, response):
        """
        Logger les accès refusés (403)
        """
        if response.status_code == 403 and request.user.is_authenticated:
            # Logger l'accès refusé
            import logging
            logger = logging.getLogger('permissions')
            logger.warning(
                f'Accès refusé: {request.user.username} ({request.user.role}) '
                f'a tenté d\'accéder à {request.path}'
            )
        
        return response

