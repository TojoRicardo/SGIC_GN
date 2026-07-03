"""
Permissions RBAC pour INTERPOL IFRS
Contrôle d'accès basé sur les rôles conformes aux standards
"""

from rest_framework import permissions


class IsIFRSAdmin(permissions.BasePermission):
    """
    Permission pour les administrateurs INTERPOL IFRS
    Accès complet à toutes les fonctionnalités
    """
    def has_permission(self, request, view):
        return (
            request.user and 
            request.user.is_authenticated and
            (request.user.is_staff or 
             getattr(request.user, 'role', '') in ['Administrateur', 'Chef de Service'])
        )


class IsIFRSAnalyst(permissions.BasePermission):
    """
    Permission pour les analystes INTERPOL IFRS
    Peut rechercher, créer des profils, et valider des matches
    """
    def has_permission(self, request, view):
        if not request.user or not request.user.is_authenticated:
            return False
        
        user_role = getattr(request.user, 'role', '')
        return user_role in [
            'Administrateur',
            'Chef de Service', 
            'Enquêteur Principal',
            'Enquêteur',
            'Analyste',
        ]


class IsIFRSViewer(permissions.BasePermission):
    """
    Permission pour les viewers INTERPOL IFRS
    Lecture seule
    """
    def has_permission(self, request, view):
        if not request.user or not request.user.is_authenticated:
            return False
        
        # Lecture seule pour tous les utilisateurs authentifiés
        if request.method in permissions.SAFE_METHODS:
            return True
        
        return False


class CanCreatePerson(permissions.BasePermission):
    """Permission pour créer des profils biométriques"""
    def has_permission(self, request, view):
        return (
            request.user and 
            request.user.is_authenticated and
            request.user.has_perm('interpol_ifrs.can_create_person')
        )


class CanSearchPerson(permissions.BasePermission):
    """Permission pour effectuer des recherches"""
    def has_permission(self, request, view):
        return (
            request.user and 
            request.user.is_authenticated and
            request.user.has_perm('interpol_ifrs.can_search_person')
        )


class CanReviewMatch(permissions.BasePermission):
    """Permission pour valider des correspondances"""
    def has_permission(self, request, view):
        return (
            request.user and 
            request.user.is_authenticated and
            request.user.has_perm('interpol_ifrs.can_review_match')
        )


class CanPurgeData(permissions.BasePermission):
    """Permission pour purger les données"""
    def has_permission(self, request, view):
        return (
            request.user and 
            request.user.is_authenticated and
            request.user.has_perm('interpol_ifrs.can_purge_data')
        )


class IFRSReadOnlyOrAnalyst(permissions.BasePermission):
    """
    Permission combinée: Lecture pour tous, écriture pour analystes
    """
    def has_permission(self, request, view):
        if not request.user or not request.user.is_authenticated:
            return False
        
        # Lecture pour tous
        if request.method in permissions.SAFE_METHODS:
            return True
        
        # Écriture pour analystes et admins
        user_role = getattr(request.user, 'role', '')
        return user_role in [
            'Administrateur',
            'Chef de Service', 
            'Enquêteur Principal',
            'Enquêteur',
            'Analyste',
        ]

