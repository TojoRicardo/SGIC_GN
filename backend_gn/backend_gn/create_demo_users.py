#!/usr/bin/env python
"""
Script pour créer des utilisateurs de démonstration.
Requiert DEV_DEFAULT_PASSWORD dans .env ou l'environnement.
"""
import os
import django
from datetime import date

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'backend_gn.settings')
django.setup()

from django.core.exceptions import ImproperlyConfigured
from django.contrib.auth import get_user_model

User = get_user_model()


def _get_dev_password():
    password = os.environ.get('DEV_DEFAULT_PASSWORD')
    if not password:
        raise ImproperlyConfigured(
            'Set DEV_DEFAULT_PASSWORD in your environment or .env file before running this script.'
        )
    return password


def main():
    default_password = _get_dev_password()

    print('=' * 70)
    print('👥 CRÉATION D\'UTILISATEURS DE DÉMONSTRATION')
    print('=' * 70)
    print()

    users_to_create = [
        {
            'username': 'enqueteur1',
            'email': 'enqueteur1@gendarmerie.dz',
            'nom': 'Demo',
            'prenom': 'Enqueteur',
            'role': 'Enquêteur Principal',
            'is_staff': False,
            'is_superuser': False,
        },
        {
            'username': 'analyste1',
            'email': 'analyste1@gendarmerie.dz',
            'nom': 'Demo',
            'prenom': 'Analyste',
            'role': 'Analyste',
            'is_staff': False,
            'is_superuser': False,
        },
        {
            'username': 'observateur1',
            'email': 'observateur1@gendarmerie.dz',
            'nom': 'Demo',
            'prenom': 'Observateur',
            'role': 'Observateur',
            'is_staff': False,
            'is_superuser': False,
        },
    ]

    created_count = 0
    skipped_count = 0

    for user_data in users_to_create:
        email = user_data['email']

        if User.objects.filter(email=email).exists():
            print(f'⚠️  {email} existe déjà - ignoré')
            skipped_count += 1
            continue

        user_data['is_active'] = True
        user_data['dateCreation'] = date.today()

        user = User.objects.create(**user_data)
        user.set_password(default_password)
        user.save()

        print(f'✅ {email} créé - Rôle: {user.role}')
        created_count += 1

    print()
    print('=' * 70)
    print(f'✅ {created_count} utilisateur(s) créé(s)')
    if skipped_count > 0:
        print(f'⚠️  {skipped_count} utilisateur(s) ignoré(s) (déjà existant)')
    print('=' * 70)
    print('\n💡 Mot de passe : valeur de DEV_DEFAULT_PASSWORD dans votre .env\n')


if __name__ == '__main__':
    main()
