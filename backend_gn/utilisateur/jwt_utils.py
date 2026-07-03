"""Utilitaires JWT pour la pré-authentification PIN."""

from datetime import timedelta

import jwt
from django.utils import timezone
from rest_framework_simplejwt.settings import api_settings

from .authentication import PRE_AUTH_TOKEN_TYPE


def create_pre_auth_token(user):
    """Génère un token JWT temporaire avant validation du PIN."""
    now = timezone.now()
    lifetime = timedelta(minutes=5)
    exp = now + lifetime
    payload = {
        'token_type': PRE_AUTH_TOKEN_TYPE,
        'user_id': user.id,
        'exp': int(exp.timestamp()),
        'iat': int(now.timestamp()),
    }
    token = jwt.encode(
        payload,
        api_settings.SIGNING_KEY,
        algorithm=api_settings.ALGORITHM,
    )
    if isinstance(token, bytes):
        token = token.decode('utf-8')
    return token
