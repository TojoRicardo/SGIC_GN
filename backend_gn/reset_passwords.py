"""
Script pour réinitialiser tous les mots de passe des utilisateurs existants
Exécuter avec: python reset_passwords.py

Requiert DEV_DEFAULT_PASSWORD dans .env ou l'environnement.
"""

import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'backend_gn.settings')
django.setup()

from django.core.exceptions import ImproperlyConfigured
from utilisateur.models import UtilisateurModel


def _get_dev_password():
    password = os.environ.get('DEV_DEFAULT_PASSWORD')
    if not password:
        raise ImproperlyConfigured(
            'Set DEV_DEFAULT_PASSWORD in your environment or .env file before running this script.'
        )
    return password


def reset_all_passwords():
    default_password = _get_dev_password()

    print("\n" + "=" * 80)
    print("🔐 RÉINITIALISATION DES MOTS DE PASSE")
    print("=" * 80)

    users = UtilisateurModel.objects.all().order_by('id')

    if users.count() == 0:
        print("\n⚠️  AUCUN utilisateur dans la base de données!")
        return

    print(f"\n📊 Nombre total d'utilisateurs : {users.count()}\n")

    for user in users:
        user.set_password(default_password)
        user.save()
        print(f"✅ {user.email} - Mot de passe réinitialisé")

    print("\n" + "=" * 80)
    print("✅ TOUS LES MOTS DE PASSE ONT ÉTÉ RÉINITIALISÉS")
    print("=" * 80)
    print("\n💡 Mot de passe utilisé : valeur de DEV_DEFAULT_PASSWORD dans votre .env")
    print("   (non affiché ici pour des raisons de sécurité)\n")


if __name__ == '__main__':
    reset_all_passwords()
