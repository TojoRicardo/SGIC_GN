#!/usr/bin/env python
"""
Script pour réinitialiser les utilisateurs.
Supprime tous les utilisateurs et crée UN seul administrateur.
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
    print('🔄 RÉINITIALISATION DES UTILISATEURS')
    print('=' * 70)
    print()

    current_count = User.objects.count()
    print(f'📊 Utilisateurs actuels: {current_count}')

    if current_count > 0:
        print('\n📋 Liste:')
        for user in User.objects.all():
            print(f'  • {user.email} ({user.role})')

    print()
    print('🗑️  Suppression de tous les utilisateurs...')

    deleted_count = User.objects.all().delete()[0]
    print(f'✅ {deleted_count} utilisateur(s) supprimé(s)')

    print()
    print('=' * 70)
    print('👤 CRÉATION DU COMPTE ADMINISTRATEUR')
    print('=' * 70)
    print()

    admin_email = os.environ.get('ADMIN_EMAIL', 'admin@gn.mg')
    admin = User.objects.create(
        username=os.environ.get('ADMIN_USERNAME', 'admin'),
        email=admin_email,
        nom='Administrateur',
        prenom='Système',
        role='Administrateur Système',
        is_staff=True,
        is_superuser=True,
        is_active=True,
        dateCreation=date.today(),
    )
    admin.set_password(default_password)
    admin.save()

    print('✅ Administrateur créé avec succès!')
    print()
    print(f'📧 Email:    {admin_email}')
    print('🔑 Password: DEV_DEFAULT_PASSWORD (.env — non affiché)')
    print('👤 Rôle:     Administrateur Système')
    print()
    print('=' * 70)
    print('✅ RÉINITIALISATION TERMINÉE')
    print('=' * 70)


if __name__ == '__main__':
    main()
