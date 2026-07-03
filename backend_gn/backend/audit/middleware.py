"""
Middleware for audit logging
"""
from .models import AuditTrail


class AuditMiddleware:
    """
    Middleware pour enregistrer automatiquement les actions des utilisateurs
    """
    
    def __init__(self, get_response):
        self.get_response = get_response
    
    def __call__(self, request):
        response = self.get_response(request)
        
        # Enregistrer l'action si l'utilisateur est authentifié
        if request.user.is_authenticated and request.method in ['POST', 'PUT', 'PATCH', 'DELETE']:
            self.log_action(request, response)
        
        return response
    
    def log_action(self, request, response):
        """
        Enregistre l'action dans l'audit trail
        """
        # Déterminer le type d'action
        action_map = {
            'POST': 'CREATE',
            'PUT': 'UPDATE',
            'PATCH': 'UPDATE',
            'DELETE': 'DELETE',
        }
        
        action = action_map.get(request.method, 'VIEW')
        
        # Extraire l'IP
        ip_address = self.get_client_ip(request)
        
        # Créer l'entrée d'audit
        try:
            AuditTrail.objects.create(
                user=request.user,
                action=action,
                description=f"{action} sur {request.path}",
                ip_address=ip_address,
                user_agent=request.META.get('HTTP_USER_AGENT', ''),
                metadata={
                    'path': request.path,
                    'method': request.method,
                    'status_code': response.status_code,
                }
            )
        except Exception as e:
            # Ne pas interrompre la requête en cas d'erreur d'audit
            pass
    
    def get_client_ip(self, request):
        """
        Récupère l'adresse IP du client
        """
        x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
        if x_forwarded_for:
            ip = x_forwarded_for.split(',')[0]
        else:
            ip = request.META.get('REMOTE_ADDR')
        return ip

