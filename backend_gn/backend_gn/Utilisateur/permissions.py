"""
Système de gestion des permissions
"""

# Définition des permissions par module
PERMISSIONS = {
    # Dashboard
    'dashboard.view': 'Voir le tableau de bord',
    
    # Fiches criminelles
    'fiches.view': 'Voir les fiches criminelles',
    'fiches.create': 'Créer une fiche criminelle',
    'fiches.edit': 'Modifier une fiche criminelle',
    'fiches.delete': 'Supprimer une fiche criminelle',
    
    # Biométrie
    'biometrie.view': 'Voir les données biométriques',
    'biometrie.add': 'Ajouter des données biométriques',
    'biometrie.edit': 'Modifier les données biométriques',
    'biometrie.delete': 'Supprimer les données biométriques',
    
    # Rapports
    'reports.view': 'Voir les rapports',
    'reports.create': 'Créer des rapports',
    'reports.export': 'Exporter des rapports',
    
    # Intelligence Artificielle
    'ia.view_results': 'Voir les résultats IA',
    'ia.use_recognition': 'Utiliser la reconnaissance faciale',
    'ia.use_prediction': 'Utiliser l\'analyse prédictive',
    
    # Audit
    'audit.view': 'Voir le journal d\'audit',
    'audit.view_own': 'Voir ses propres actions dans l\'audit',
    'audit.view_all': 'Voir toutes les actions dans l\'audit',
    
    # Utilisateurs
    'users.view': 'Voir les utilisateurs',
    'users.create': 'Créer des utilisateurs',
    'users.edit': 'Modifier des utilisateurs',
    'users.delete': 'Supprimer des utilisateurs',
    
    # Rôles
    'roles.view': 'Voir les rôles',
    'roles.manage': 'Gérer les rôles',
    
    # Enquêtes
    'investigations.create': 'Créer des enquêtes',
    'investigations.edit': 'Modifier des enquêtes',
    'investigations.close': 'Clôturer des enquêtes',
    'investigations.view': 'Voir les enquêtes',
    
    # Suspects
    'suspects.create': 'Enregistrer des suspects',
    'suspects.edit': 'Modifier des suspects',
    'suspects.view': 'Voir les suspects',
    
    # Preuves
    'evidence.manage': 'Gérer les preuves',
    'evidence.view': 'Voir les preuves',
    
    # Analyses
    'analytics.view': 'Voir les analyses statistiques',
}

# Définition des rôles prédéfinis avec leurs permissions (uniquement les rôles utilisés)
ROLES_PREDEFINIS = {
    'Administrateur Système': {
        'description': 'Accès complet à toutes les fonctionnalités du système',
        'permissions': list(PERMISSIONS.keys()),  # Toutes les permissions
    },
    
    'Observateur': {
        'description': 'Consultation uniquement, sans modification',
        'permissions': [
            # Dashboard
            'dashboard.view',
            
            # Fiches criminelles - Lecture seule
            'fiches.view',
            
            # Biométrie - Lecture seule
            'biometrie.view',
            
            # Rapports - Consultation et export
            'reports.view',
            'reports.export',
            
            # Intelligence Artificielle - Consultation résultats
            'ia.view_results',
            
            # Enquêtes - Consultation uniquement
            'investigations.view',
            
            # Suspects - Consultation uniquement
            'suspects.view',
            
            # Preuves - Consultation uniquement
            'evidence.view',
        ],
    },
    
    'Enquêteur Principal': {
        'description': 'Responsable des enquêtes, création et gestion complète des dossiers criminels',
        'permissions': [
            # Dashboard
            'dashboard.view',
            
            # Fiches criminelles - Accès complet
            'fiches.view',
            'fiches.create',
            'fiches.edit',
            'fiches.delete',
            
            # Biométrie - Accès complet
            'biometrie.view',
            'biometrie.add',
            'biometrie.edit',
            
            # Rapports - Génération et consultation
            'reports.view',
            'reports.create',
            'reports.export',
            
            # Intelligence Artificielle - Accès complet
            'ia.view_results',
            'ia.use_recognition',
            'ia.use_prediction',
            
            # Audit - Lecture seule (ses propres enquêtes)
            'audit.view',
            'audit.view_own',
            
            # Enquêtes
            'investigations.create',
            'investigations.edit',
            'investigations.close',
            'investigations.view',
            
            # Suspects
            'suspects.create',
            'suspects.edit',
            'suspects.view',
            
            # Preuves
            'evidence.manage',
            'evidence.view',
            
            # Analyses
            'analytics.view',
        ],
    },
    
    'Analyste': {
        'description': 'Spécialiste en analyse de données et rapports',
        'permissions': [
            'dashboard.view',
            'fiches.view',
            'biometrie.view',
            'reports.view',
            'reports.create',
            'reports.export',
            'ia.view_results',
            'ia.use_prediction',
            'audit.view_own',
            'analytics.view',
            'evidence.view',
        ],
    },
}


def get_role_permissions(role_name):
    """Retourne les permissions pour un rôle donné"""
    return ROLES_PREDEFINIS.get(role_name, {}).get('permissions', [])


def has_permission(user, permission_code):
    """Vérifie si un utilisateur a une permission spécifique"""
    if not user or not user.is_authenticated:
        return False
    
    # Les superusers ont toutes les permissions
    if user.is_superuser:
        return True
    
    # Récupérer les permissions du rôle
    role_name = getattr(user, 'role', None)
    if not role_name:
        return False
    
    permissions = get_role_permissions(role_name)
    return permission_code in permissions


def get_user_permissions(user):
    """Retourne toutes les permissions d'un utilisateur"""
    if not user or not user.is_authenticated:
        return []
    
    # Les superusers ont toutes les permissions
    if user.is_superuser:
        return list(PERMISSIONS.keys())
    
    # Récupérer les permissions du rôle
    role_name = getattr(user, 'role', None)
    if not role_name:
        return []
    
    return get_role_permissions(role_name)

