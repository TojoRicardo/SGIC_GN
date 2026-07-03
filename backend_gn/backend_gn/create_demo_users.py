#!/usr/bin/env python
"""
Script pour créer des utilisateurs de démonstration
"""
import os
import django
from datetime import date

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'backend_gn.settings')
django.setup()

from django.contrib.auth import get_user_model

User = get_user_model()

def main():
    print('=' * 70)
    print('👥 CRÉATION D\'UTILISATEURS DE DÉMONSTRATION')
    print('=' * 70)
    print()
    
    # Liste des utilisateurs à créer
    users_to_create = [
        {
            'username': 'enqueteur1',
            'email': 'tojoricardo42@gmail.com',
            'password': 'admin123',
            'nom': 'Ricardo',
            'prenom': 'Tojo',
            'role': 'Enquêteur Principal',
            'is_staff': False,
            'is_superuser': False,
        },
        {
            'username': 'analyste1',
            'email': 'badamena@gmail.com',  # Corrigé: gmail au lieu de gamil
            'password': 'admin123',
            'nom': 'Badamena',
            'prenom': 'Test',
            'role': 'Analyste',
            'is_staff': False,
            'is_superuser': False,
        },
        {
            'username': 'observateur1',
            'email': 'observateur@gn.mg',
            'password': 'admin123',
            'nom': 'Observateur',
            'prenom': 'Test',
            'role': 'Observateur',
            'is_staff': False,
            'is_superuser': False,
        },
    ]
    
    created_count = 0
    skipped_count = 0
    
    for user_data in users_to_create:
        email = user_data['email']
        
        # Vérifier si l'utilisateur existe déjà
        if User.objects.filter(email=email).exists():
            print(f'⚠️  {email} existe déjà - ignoré')
            skipped_count += 1
            continue
        
        # Créer l'utilisateur
        password = user_data.pop('password')
        user_data['is_active'] = True
        user_data['dateCreation'] = date.today()
        
        user = User.objects.create(**user_data)
        user.set_password(password)
        user.save()
        
        print(f'✅ {email} créé - Rôle: {user.role} - Password: admin123')
        created_count += 1
    
    print()
    print('=' * 70)
    print(f'✅ {created_count} utilisateur(s) créé(s)')
    if skipped_count > 0:
        print(f'⚠️  {skipped_count} utilisateur(s) ignoré(s) (déjà existant)')
    print('=' * 70)
    print()
    print('📋 Résumé des comptes:')
    print()
    
    for user in User.objects.all():
        print(f'  📧 {user.email:40} | Rôle: {user.role:25} | Password: admin123')
    
    print()
    print('💡 Tous les comptes utilisent le mot de passe: admin123')

if __name__ == '__main__':
    main()

