"""
Middleware d'audit pour tracer toutes les actions sensibles
Conforme aux normes INTERPOL
"""

import logging
import json
from django.utils import timezone
from django.urls import resolve

# Logger d'audit dédié
audit_logger = logging.getLogger('audit')


class AuditMiddleware:
    """
    Middleware pour enregistrer toutes les actions des utilisateurs
    Spécialement pour les opérations sensibles (reconnaissance faciale, accès biométrie)
    """
    
    # Actions sensibles à logger
    SENSITIVE_PATHS = [
        '/api/ia/reconnaissance/',
        '/api/biometrie/',
        '/api/criminels/',
        '/api/utilisateurs/',
        '/admin/',
    ]
    
    # Méthodes à logger
    LOGGED_METHODS = ['POST', 'PUT', 'PATCH', 'DELETE']
    
    def __init__(self, get_response):
        self.get_response = get_response
    
    def __call__(self, request):
        # Avant la requête
        start_time = timezone.now()
        
        # Traiter la requête
        response = self.get_response(request)
        
        # Après la requête - Logger si nécessaire
        if self._should_log(request):
            self._log_action(request, response, start_time)
        
        return response
    
    def _should_log(self, request):
        """Détermine si l'action doit être loggée"""
        # Logger toutes les actions sensibles
        for path in self.SENSITIVE_PATHS:
            if request.path.startswith(path):
                return True
        
        # Logger les méthodes de modification
        if request.method in self.LOGGED_METHODS:
            return True
        
        # Logger tous les accès aux images biométriques
        if 'biometrie' in request.path or 'media' in request.path:
            return True
        
        return False
    
    def _log_action(self, request, response, start_time):
        """Enregistre l'action dans les logs d'audit"""
        end_time = timezone.now()
        duration = (end_time - start_time).total_seconds()
        
        # Informations utilisateur
        user_info = {
            'user_id': request.user.id if request.user.is_authenticated else None,
            'username': request.user.username if request.user.is_authenticated else 'Anonymous',
            'role': getattr(request.user, 'role', None) if request.user.is_authenticated else None,
        }
        
        # Informations requête
        request_info = {
            'method': request.method,
            'path': request.path,
            'full_path': request.get_full_path(),
            'ip_address': self._get_client_ip(request),
            'user_agent': request.META.get('HTTP_USER_AGENT', ''),
        }
        
        # Informations réponse
        response_info = {
            'status_code': response.status_code,
            'duration_seconds': duration,
        }
        
        # Données spécifiques pour reconnaissance faciale
        extra_data = {}
        if '/api/ia/reconnaissance/' in request.path:
            extra_data['action_type'] = 'RECONNAISSANCE_FACIALE'
            extra_data['sensitive'] = True
        elif '/api/biometrie/' in request.path:
            extra_data['action_type'] = 'ACCES_BIOMETRIE'
            extra_data['sensitive'] = True
        
        # Log complet
        audit_entry = {
            'timestamp': end_time.isoformat(),
            'user': user_info,
            'request': request_info,
            'response': response_info,
            'extra': extra_data,
        }
        
        # Enregistrer dans le log d'audit
        audit_logger.info(
            f"AUDIT: {request.method} {request.path} - User: {user_info['username']} - Status: {response.status_code}",
            extra={'audit_data': json.dumps(audit_entry)}
        )
    
    def _get_client_ip(self, request):
        """Récupère l'IP réelle du client (même derrière un proxy)"""
        x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
        if x_forwarded_for:
            ip = x_forwarded_for.split(',')[0]
        else:
            ip = request.META.get('REMOTE_ADDR')
        return ip

