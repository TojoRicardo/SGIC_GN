#!/usr/bin/env python
"""
Script pour réinitialiser les utilisateurs
Supprime tous les utilisateurs et crée UN seul administrateur
"""
import os
import django

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'backend_gn.settings')
django.setup()

from django.contrib.auth import get_user_model
from datetime import date

User = get_user_model()

def main():
    print('=' * 70)
    print('🔄 RÉINITIALISATION DES UTILISATEURS')
    print('=' * 70)
    print()
    
    # Compter les utilisateurs actuels
    current_count = User.objects.count()
    print(f'📊 Utilisateurs actuels: {current_count}')
    
    if current_count > 0:
        print('\n📋 Liste:')
        for user in User.objects.all():
            print(f'  • {user.email} ({user.role})')
    
    print()
    print('🗑️  Suppression de tous les utilisateurs...')
    
    # Supprimer TOUS les utilisateurs
    deleted_count = User.objects.all().delete()[0]
    print(f'✅ {deleted_count} utilisateur(s) supprimé(s)')
    
    print()
    print('=' * 70)
    print('👤 CRÉATION DU COMPTE ADMINISTRATEUR')
    print('=' * 70)
    print()
    
    # Créer UN seul administrateur
    admin = User.objects.create(
        username='admin',
        email='admin@gn.mg',
        nom='Administrateur',
        prenom='Système',
        role='Administrateur Système',
        is_staff=True,
        is_superuser=True,
        is_active=True,
        dateCreation=date.today(),
    )
    admin.set_password('admin123')
    admin.save()
    
    print('✅ Administrateur créé avec succès!')
    print()
    print('📧 Email:    admin@gn.mg')
    print('🔑 Password: admin123')
    print('👤 Rôle:     Administrateur Système')
    print()
    print('=' * 70)
    print('✅ RÉINITIALISATION TERMINÉE')
    print('=' * 70)
    print()
    print('Vous pouvez maintenant vous connecter avec:')
    print('  Email: admin@gn.mg')
    print('  Password: admin123')

if __name__ == '__main__':
    main()

