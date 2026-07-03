"""
Business logic services for authentication app
"""
from django.contrib.auth import get_user_model
from django.core.exceptions import ValidationError

User = get_user_model()


class UserService:
    """Service pour gérer la logique métier des utilisateurs"""
    
    @staticmethod
    def create_user_with_role(user_data, role_name):
        """
        Crée un utilisateur avec un rôle spécifique
        """
        from .models import Role
        
        try:
            role = Role.objects.get(nom=role_name)
        except Role.DoesNotExist:
            raise ValidationError(f"Le rôle {role_name} n'existe pas")
        
        user = User.objects.create_user(**user_data)
        user.role = role
        user.save()
        
        return user
    
    @staticmethod
    def deactivate_user(user_id):
        """
        Désactive un utilisateur
        """
        try:
            user = User.objects.get(id=user_id)
            user.is_active = False
            user.is_active_duty = False
            user.save()
            return user
        except User.DoesNotExist:
            raise ValidationError(f"L'utilisateur avec l'ID {user_id} n'existe pas")
    
    @staticmethod
    def get_users_by_gendarmerie(gendarmerie_id):
        """
        Retourne tous les utilisateurs d'une unité de gendarmerie
        """
        return User.objects.filter(gendarmerie_id=gendarmerie_id, is_active=True)

