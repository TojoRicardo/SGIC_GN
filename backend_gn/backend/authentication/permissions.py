"""
Custom permissions for authentication app
"""
from rest_framework import permissions


class IsAdministrator(permissions.BasePermission):
    """
    Permission pour les administrateurs uniquement
    """
    def has_permission(self, request, view):
        return (
            request.user and 
            request.user.is_authenticated and 
            request.user.role and 
            request.user.role.nom == 'ADMIN'
        )


class IsInvestigator(permissions.BasePermission):
    """
    Permission pour les enquêteurs
    """
    def has_permission(self, request, view):
        return (
            request.user and 
            request.user.is_authenticated and 
            request.user.role and 
            request.user.role.nom in ['ADMIN', 'INVESTIGATOR']
        )


class IsAnalyst(permissions.BasePermission):
    """
    Permission pour les analystes
    """
    def has_permission(self, request, view):
        return (
            request.user and 
            request.user.is_authenticated and 
            request.user.role and 
            request.user.role.nom in ['ADMIN', 'ANALYST']
        )

