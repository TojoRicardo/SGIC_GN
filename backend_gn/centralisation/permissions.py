"""
Permissions personnalisées pour l'application centralisation
"""

from rest_framework.permissions import BasePermission


class IsSuperAdmin(BasePermission):
    """
    Permission : Seuls les super admins peuvent accéder
    """
    def has_permission(self, request, view):
        return bool(request.user and request.user.is_superuser)
