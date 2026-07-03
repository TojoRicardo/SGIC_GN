"""Helpers sécurité — variables d'environnement pour secrets et mots de passe dev."""
import os
import secrets

from django.core.exceptions import ImproperlyConfigured


def get_secret_key(env_name='DJANGO_SECRET_KEY', debug=None):
    """Clé secrète Django : obligatoire en production, fallback dev uniquement."""
    key = os.environ.get(env_name)
    if key:
        return key
    if debug is None:
        debug = os.environ.get('DEBUG', 'True') == 'True'
    if debug:
        return 'django-insecure-dev-only-do-not-use-in-production'
    raise ImproperlyConfigured(
        f'{env_name} must be set when DEBUG=False.'
    )


def get_dev_password(env_name='DEV_DEFAULT_PASSWORD'):
    """Mot de passe pour scripts/commandes de dev — jamais de valeur en dur."""
    password = os.environ.get(env_name)
    if not password:
        raise ImproperlyConfigured(
            f'Set {env_name} in your environment or .env file before running dev scripts.'
        )
    return password


def get_optional_password(env_name, cli_password=None):
    """Mot de passe depuis CLI ou variable d'environnement."""
    return cli_password or os.environ.get(env_name)


def generate_password(length=16):
    return secrets.token_urlsafe(length)
