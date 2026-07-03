"""
Service d'audit pour la centralisation
Enregistre automatiquement toutes les actions importantes
"""

from django.utils import timezone
from ..models import AuditLog


class AuditService:
    """
    Service pour gérer l'audit des actions dans le système de centralisation
    """
    
    @staticmethod
    def enregistrer_action(action, utilisateur=None, description="", province=None, 
                          data_sync=None, details=None, ip_address=None, user_agent=None):
        """
        Enregistre une action dans le journal d'audit
        
        Args:
            action: Type d'action (voir ACTION_CHOICES dans AuditLog)
            utilisateur: Utilisateur ayant effectué l'action (optionnel)
            description: Description de l'action
            province: Province concernée (optionnel)
            data_sync: Synchronisation concernée (optionnel)
            details: Détails supplémentaires (dict, optionnel)
            ip_address: Adresse IP (optionnel)
            user_agent: User Agent (optionnel)
        
        Returns:
            AuditLog: Instance AuditLog créée
        """
        return AuditLog.objects.create(
            action=action,
            utilisateur=utilisateur,
            description=description,
            province=province,
            data_sync=data_sync,
            details=details or {},
            ip_address=ip_address,
            user_agent=user_agent
        )
    
    @staticmethod
    def enregistrer_sync_reception(province, type_donnee, nombre_elements, utilisateur=None, 
                                   data_sync=None, request=None):
        """Enregistre une réception de synchronisation"""
        ip_address = None
        user_agent = None
        if request:
            ip_address = AuditService._get_client_ip(request)
            user_agent = request.META.get('HTTP_USER_AGENT', '')
        
        return AuditService.enregistrer_action(
            action='sync_reception',
            utilisateur=utilisateur,
            description=f"Réception de {nombre_elements} {type_donnee}(s) depuis {province.nom}",
            province=province,
            data_sync=data_sync,
            details={'type_donnee': type_donnee, 'nombre_elements': nombre_elements},
            ip_address=ip_address,
            user_agent=user_agent
        )
    
    @staticmethod
    def enregistrer_sync_traitement(data_sync, utilisateur=None):
        """Enregistre un traitement de synchronisation"""
        return AuditService.enregistrer_action(
            action='sync_traitement',
            utilisateur=utilisateur,
            description=f"Traitement de {data_sync.nombre_elements} {data_sync.type_donnee}(s) de {data_sync.province.nom}",
            province=data_sync.province,
            data_sync=data_sync,
            details={'type_donnee': data_sync.type_donnee, 'nombre_elements': data_sync.nombre_elements}
        )
    
    @staticmethod
    def enregistrer_sync_erreur(province, type_donnee, erreur, utilisateur=None, request=None):
        """Enregistre une erreur de synchronisation"""
        ip_address = None
        user_agent = None
        if request:
            ip_address = AuditService._get_client_ip(request)
            user_agent = request.META.get('HTTP_USER_AGENT', '')
        
        return AuditService.enregistrer_action(
            action='sync_erreur',
            utilisateur=utilisateur,
            description=f"Erreur lors de la réception de données depuis {province.nom}: {str(erreur)}",
            province=province,
            details={'type_donnee': type_donnee, 'erreur': str(erreur)},
            ip_address=ip_address,
            user_agent=user_agent
        )
    
    @staticmethod
    def _get_client_ip(request):
        """Récupère l'adresse IP du client"""
        x_forwarded_for = request.META.get('HTTP_X_FORWARDED_FOR')
        if x_forwarded_for:
            ip = x_forwarded_for.split(',')[0]
        else:
            ip = request.META.get('REMOTE_ADDR')
        return ip

