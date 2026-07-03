"""
Système de tracking des sessions utilisateurs actives
"""
from django.core.cache import cache
from django.utils import timezone
from datetime import timedelta
import json

# Durée de validité d'une session active (en secondes)
SESSION_TIMEOUT = 30 * 60  # 30 minutes


class SessionTracker:
    """Gestionnaire des sessions utilisateurs actives"""
    
    @staticmethod
    def _get_session_key(user_id):
        """Génère la clé de session pour un utilisateur"""
        return f"active_session_user_{user_id}"
    
    @staticmethod
    def _get_role_sessions_key(role):
        """Génère la clé pour lister les utilisateurs d'un rôle"""
        return f"active_sessions_role_{role}"
    
    @staticmethod
    def mark_user_active(user):
        """Marque un utilisateur comme actif (connecté)"""
        if not user or not user.is_authenticated:
            return
        
        session_data = {
            'user_id': user.id,
            'username': user.username,
            'email': user.email,
            'role': getattr(user, 'role', ''),
            'nom': getattr(user, 'nom', ''),
            'prenom': getattr(user, 'prenom', ''),
            'last_activity': timezone.now().isoformat(),
        }
        
        # Stocker la session utilisateur
        session_key = SessionTracker._get_session_key(user.id)
        cache.set(session_key, json.dumps(session_data), SESSION_TIMEOUT)
        
        # Ajouter à la liste des utilisateurs actifs par rôle
        if hasattr(user, 'role') and user.role:
            role_key = SessionTracker._get_role_sessions_key(user.role)
            active_users = cache.get(role_key, [])
            
            # Éviter les doublons
            if user.id not in active_users:
                active_users.append(user.id)
                cache.set(role_key, active_users, SESSION_TIMEOUT)
    
    @staticmethod
    def mark_user_inactive(user):
        """Marque un utilisateur comme inactif (déconnecté)"""
        if not user:
            return
        
        user_id = user.id if hasattr(user, 'id') else user
        
        # Supprimer la session utilisateur
        session_key = SessionTracker._get_session_key(user_id)
        session_data_str = cache.get(session_key)
        
        if session_data_str:
            session_data = json.loads(session_data_str)
            role = session_data.get('role')
            
            # Retirer de la liste des utilisateurs actifs par rôle
            if role:
                role_key = SessionTracker._get_role_sessions_key(role)
                active_users = cache.get(role_key, [])
                if user_id in active_users:
                    active_users.remove(user_id)
                    cache.set(role_key, active_users, SESSION_TIMEOUT)
        
        cache.delete(session_key)
    
    @staticmethod
    def is_user_active(user_id):
        """Vérifie si un utilisateur est actuellement actif"""
        session_key = SessionTracker._get_session_key(user_id)
        return cache.get(session_key) is not None
    
    @staticmethod
    def get_active_users_by_role(role):
        """Récupère tous les utilisateurs actifs pour un rôle donné"""
        role_key = SessionTracker._get_role_sessions_key(role)
        user_ids = cache.get(role_key, [])
        
        active_users = []
        for user_id in user_ids:
            session_key = SessionTracker._get_session_key(user_id)
            session_data_str = cache.get(session_key)
            
            if session_data_str:
                session_data = json.loads(session_data_str)
                active_users.append(session_data)
            else:
                # Nettoyer les IDs obsolètes
                user_ids.remove(user_id)
        
        # Mettre à jour la liste nettoyée
        cache.set(role_key, user_ids, SESSION_TIMEOUT)
        
        return active_users
    
    @staticmethod
    def get_all_active_users():
        """Récupère tous les utilisateurs actifs"""
        # Cette méthode nécessiterait de maintenir une liste globale
        # Pour l'instant, on peut l'implémenter en parcourant les rôles connus
        from .permissions import ROLES_PREDEFINIS
        
        all_active = []
        for role in ROLES_PREDEFINIS.keys():
            users = SessionTracker.get_active_users_by_role(role)
            all_active.extend(users)
        
        return all_active
    
    @staticmethod
    def get_active_investigators():
        """Récupère spécifiquement les Enquêteurs Principaux actifs"""
        return SessionTracker.get_active_users_by_role('Enquêteur Principal')
    
    @staticmethod
    def refresh_user_activity(user):
        """Rafraîchit l'activité d'un utilisateur (prolonge la session)"""
        if not user or not user.is_authenticated:
            return
        
        session_key = SessionTracker._get_session_key(user.id)
        session_data_str = cache.get(session_key)
        
        if session_data_str:
            session_data = json.loads(session_data_str)
            session_data['last_activity'] = timezone.now().isoformat()
            cache.set(session_key, json.dumps(session_data), SESSION_TIMEOUT)

