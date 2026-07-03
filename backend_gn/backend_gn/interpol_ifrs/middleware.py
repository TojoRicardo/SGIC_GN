"""
Middleware d'audit pour INTERPOL IFRS
Capture automatiquement IP, User-Agent, et autres métadonnées
"""

import logging
from django.utils.deprecation import MiddlewareMixin

logger = logging.getLogger(__name__)


class IFRSAuditMiddleware(MiddlewareMixin):
    """
    Middleware pour enrichir automatiquement les audits logs
    Capture IP, User-Agent pour traçabilité complète
    """
    
    def process_request(self, request):
        """Capturer les métadonnées de la requête"""
        # Récupérer l'IP
        x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
        if x_forwarded_for:
            ip = x_forwarded_for.split(',')[0].strip()
        else:
            ip = request.META.get('REMOTE_ADDR', '')
        
        # Récupérer le User-Agent
        user_agent = request.META.get('HTTP_USER_AGENT', '')
        
        # Attacher à la requête pour utilisation dans les views
        request.client_ip = ip
        request.user_agent = user_agent
        
        return None
    
    def process_response(self, request, response):
        """Log des requêtes INTERPOL IFRS"""
        # Logger uniquement les requêtes vers INTERPOL API
        if hasattr(request, 'resolver_match') and request.resolver_match:
            if 'interpol_ifrs' in str(request.resolver_match.app_name):
                logger.info(
                    f"IFRS Request: {request.method} {request.path} "
                    f"| User: {request.user} | IP: {getattr(request, 'client_ip', 'unknown')} "
                    f"| Status: {response.status_code}"
                )
        
        return response

