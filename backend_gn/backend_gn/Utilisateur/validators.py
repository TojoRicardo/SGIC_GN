"""
Validateurs personnalisés pour le module Utilisateur
"""
import re
from django.core.exceptions import ValidationError
from django.utils.translation import gettext as _


def validate_password_strength(password):
    """
    Valide la force du mot de passe.
    
    Exigences :
    - Au moins 8 caractères
    - Au moins une lettre majuscule
    - Au moins une lettre minuscule
    - Au moins un chiffre
    - Au moins un symbole spécial (!@#$%^&*()_+-=[]{}|;:,.<>?)
    
    Args:
        password (str): Le mot de passe à valider
        
    Raises:
        ValidationError: Si le mot de passe ne respecte pas les critères
    """
    if not password:
        raise ValidationError("Le mot de passe est requis.")
    
    # Vérifier la longueur minimale
    if len(password) < 8:
        raise ValidationError(
            "Le mot de passe doit contenir au moins 8 caractères."
        )
    
    # Vérifier la présence d'une lettre majuscule
    if not re.search(r'[A-Z]', password):
        raise ValidationError(
            "Le mot de passe doit contenir au moins une lettre majuscule (A-Z)."
        )
    
    # Vérifier la présence d'une lettre minuscule
    if not re.search(r'[a-z]', password):
        raise ValidationError(
            "Le mot de passe doit contenir au moins une lettre minuscule (a-z)."
        )
    
    # Vérifier la présence d'un chiffre
    if not re.search(r'\d', password):
        raise ValidationError(
            "Le mot de passe doit contenir au moins un chiffre (0-9)."
        )
    
    # Vérifier la présence d'un symbole spécial
    if not re.search(r'[!@#$%^&*()_+\-=\[\]{}|;:,.<>?/\\]', password):
        raise ValidationError(
            "Le mot de passe doit contenir au moins un symbole spécial (!@#$%^&*()_+-=[]{}|;:,.<>?/\\)."
        )
    
    return password


def validate_password_not_common(password):
    """
    Vérifie que le mot de passe n'est pas trop commun
    """
    common_passwords = [
        'password', 'password123', '12345678', 'qwerty', 'abc123',
        'admin', 'admin123', 'letmein', 'welcome', 'monkey',
        '1234567890', 'password1', '123456789'
    ]
    
    if password.lower() in common_passwords:
        raise ValidationError(
            "Ce mot de passe est trop commun. Veuillez en choisir un plus sécurisé."
        )
    
    return password


def get_password_requirements_message():
    """
    Retourne un message décrivant les exigences du mot de passe
    """
    return (
        "Le mot de passe doit contenir:\n"
        "• Au moins 8 caractères\n"
        "• Au moins une lettre majuscule (A-Z)\n"
        "• Au moins une lettre minuscule (a-z)\n"
        "• Au moins un chiffre (0-9)\n"
        "• Au moins un symbole spécial (!@#$%^&*()_+-=[]{}|;:,.<>?)"
    )

