#!/usr/bin/env python
"""
Script pour nettoyer et vérifier les rôles des utilisateurs
Usage: python clean_roles.py [--fix]
"""
import os
import sys
import django

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'backend_gn.settings')
django.setup()

from django.contrib.auth import get_user_model
from Utilisateur.permissions import ROLES_PREDEFINIS

User = get_user_model()

def main():
    fix_mode = '--fix' in sys.argv
    
    print('=' * 70)
    print('🔍 VÉRIFICATION DES RÔLES UTILISATEURS')
    print('=' * 70)
    print()
    
    # Rôles valides (uniquement les 4 rôles utilisés)
    valid_roles = list(ROLES_PREDEFINIS.keys())
    print('✅ Rôles valides définis (4 rôles utilisés):')
    for role in valid_roles:
        print(f'   • {role}')
    print()
    
    # Tous les utilisateurs
    users = User.objects.all()
    print(f'📊 Total utilisateurs: {users.count()}')
    print()
    
    # Statistiques
    roles_count = {}
    invalid_users = []
    no_role_users = []
    
    for user in users:
        if not user.role:
            no_role_users.append(user)
        elif user.role not in valid_roles:
            invalid_users.append(user)
            roles_count[user.role] = roles_count.get(user.role, 0) + 1
        else:
            roles_count[user.role] = roles_count.get(user.role, 0) + 1
    
    # Afficher distribution des rôles
    print('📈 Distribution des rôles:')
    for role, count in sorted(roles_count.items()):
        status = '✅' if role in valid_roles else '❌'
        print(f'{status} {role:35} : {count} utilisateur(s)')
    print()
    
    # Utilisateurs sans rôle
    if no_role_users:
        print(f'⚠️  {len(no_role_users)} utilisateur(s) SANS rôle:')
        for user in no_role_users:
            print(f'   • {user.email} (ID: {user.id})')
        print()
    
    # Utilisateurs avec rôles invalides
    if invalid_users:
        print(f'❌ {len(invalid_users)} utilisateur(s) avec rôle INVALIDE:')
        for user in invalid_users:
            print(f'   • {user.email:40} → "{user.role}"')
        print()
    
    # Mode correction
    if fix_mode and (invalid_users or no_role_users):
        print('=' * 70)
        print('🔧 MODE CORRECTION ACTIVÉ')
        print('=' * 70)
        print()
        
        # Mapping de correction (uniquement vers les 4 rôles utilisés)
        role_mapping = {
            'Administrateur': 'Administrateur Système',
            'Enquêteur': 'Enquêteur Principal',  # Enquêteur → Enquêteur Principal
            'Enqueteur': 'Enquêteur Principal',
            'Enquêteur principal': 'Enquêteur Principal',
            'Enquêteur junior': 'Observateur',  # Junior → Observateur
            'Enquêteur Junior': 'Observateur',
            'Opérateur de Saisie': 'Observateur',  # Opérateur → Observateur
            'Superviseur': 'Enquêteur Principal',  # Superviseur → Enquêteur Principal
        }
        
        corrections = 0
        
        # Corriger rôles invalides
        for user in invalid_users:
            old_role = user.role
            new_role = role_mapping.get(old_role, 'Enquêteur')  # Par défaut: Enquêteur
            
            user.role = new_role
            user.save()
            corrections += 1
            print(f'✅ {user.email:40} : "{old_role}" → "{new_role}"')
        
        # Corriger utilisateurs sans rôle
        for user in no_role_users:
            user.role = 'Observateur'  # Par défaut : Observateur (lecture seule)
            user.save()
            corrections += 1
            print(f'✅ {user.email:40} : (vide) → "Observateur"')
        
        print()
        print(f'✅ {corrections} correction(s) appliquée(s)!')
        
    elif invalid_users or no_role_users:
        print('💡 Utilisez --fix pour corriger automatiquement les rôles')
    else:
        print('✅ Tous les rôles sont VALIDES!')
    
    print()
    print('=' * 70)

if __name__ == '__main__':
    main()

