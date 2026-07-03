"""
Global custom permissions
"""
from rest_framework import permissions


class IsOwnerOrReadOnly(permissions.BasePermission):
    """
    Permission personnalisée pour permettre uniquement au propriétaire de modifier
    """
    
    def has_object_permission(self, request, view, obj):
        # Les permissions en lecture sont autorisées pour tous
        if request.method in permissions.SAFE_METHODS:
            return True
        
        # Les permissions en écriture ne sont autorisées qu'au propriétaire
        return obj.created_by == request.user


class IsSameGendarmerie(permissions.BasePermission):
    """
    Permission pour vérifier que l'utilisateur appartient à la même gendarmerie
    """
    
    def has_object_permission(self, request, view, obj):
        if not hasattr(obj, 'gendarmerie'):
            return True
        
        return obj.gendarmerie == request.user.gendarmerie


class CanManageCriminals(permissions.BasePermission):
    """
    Permission pour gérer les criminels
    """
    
    def has_permission(self, request, view):
        if not request.user.is_authenticated:
            return False
        
        if not request.user.role:
            return False
        
        allowed_roles = ['ADMIN', 'INVESTIGATOR', 'ANALYST']
        return request.user.role.nom in allowed_roles


class CanManageInvestigations(permissions.BasePermission):
    """
    Permission pour gérer les enquêtes
    """
    
    def has_permission(self, request, view):
        if not request.user.is_authenticated:
            return False
        
        if not request.user.role:
            return False
        
        allowed_roles = ['ADMIN', 'INVESTIGATOR']
        return request.user.role.nom in allowed_roles


class CanManageBiometrics(permissions.BasePermission):
    """
    Permission pour gérer les données biométriques
    """
    
    def has_permission(self, request, view):
        if not request.user.is_authenticated:
            return False
        
        if not request.user.role:
            return False
        
        allowed_roles = ['ADMIN', 'BIOMETRIC_SPECIALIST', 'INVESTIGATOR']
        return request.user.role.nom in allowed_roles

