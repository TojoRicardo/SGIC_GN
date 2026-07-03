"""
Script de test pour la validation des mots de passe
Teste tous les critères de validation
"""

import sys
import os
import django

# Configurer Django
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'backend_gn.settings')
django.setup()

from Utilisateur.validators import validate_password_strength, validate_password_not_common
from django.core.exceptions import ValidationError


def test_password(password, description):
    """Teste un mot de passe et affiche le résultat"""
    print(f"\n{'='*60}")
    print(f"Test: {description}")
    print(f"Mot de passe: '{password}'")
    print('-' * 60)
    
    try:
        # Test de force du mot de passe
        validate_password_strength(password)
        print("✅ Validation de force: PASSÉ")
        
        # Test des mots de passe communs
        validate_password_not_common(password)
        print("✅ Validation mot de passe commun: PASSÉ")
        
        print("✅ RÉSULTAT GLOBAL: VALIDE")
        return True
        
    except ValidationError as e:
        print(f"❌ ERREUR: {e.message}")
        print("❌ RÉSULTAT GLOBAL: INVALIDE")
        return False


def main():
    print("\n" + "="*60)
    print("🔐 TEST DE VALIDATION DES MOTS DE PASSE")
    print("="*60)
    
    # Tests des mots de passe invalides
    print("\n\n" + "🔴 TESTS DE MOTS DE PASSE INVALIDES (doivent échouer)")
    print("="*60)
    
    invalid_passwords = [
        ("admin123", "Mot de passe trop commun"),
        ("password", "Mot de passe trop commun"),
        ("Court7!", "Moins de 8 caractères"),
        ("sansmajuscule1!", "Pas de lettre majuscule"),
        ("SANSMINUSCULE1!", "Pas de lettre minuscule"),
        ("SansChiffre!", "Pas de chiffre"),
        ("SansSymbole123", "Pas de symbole spécial"),
        ("12345678", "Mot de passe trop commun + pas de lettres"),
    ]
    
    failed_count = 0
    for password, desc in invalid_passwords:
        if not test_password(password, desc):
            failed_count += 1
    
    print(f"\n📊 Résultat: {failed_count}/{len(invalid_passwords)} tests ont échoué (comme attendu)")
    
    # Tests des mots de passe valides
    print("\n\n" + "🟢 TESTS DE MOTS DE PASSE VALIDES (doivent réussir)")
    print("="*60)
    
    valid_passwords = [
        ("Securite2025!", "Mot de passe robuste"),
        ("Gendarme@2024", "Mot de passe avec arobase"),
        ("MotDeP@sse123", "Mot de passe avec @ et chiffres"),
        ("Pr0tect!on#2025", "Mot de passe complexe"),
        ("C0mpl3x&Pass", "Mot de passe avec lettres et symboles"),
        ("Valid_Password1", "Mot de passe avec underscore"),
        ("Secure.Pass99", "Mot de passe avec point"),
    ]
    
    passed_count = 0
    for password, desc in valid_passwords:
        if test_password(password, desc):
            passed_count += 1
    
    print(f"\n📊 Résultat: {passed_count}/{len(valid_passwords)} tests ont réussi (comme attendu)")
    
    # Résumé final
    print("\n\n" + "="*60)
    print("📊 RÉSUMÉ FINAL")
    print("="*60)
    print(f"Mots de passe invalides: {failed_count}/{len(invalid_passwords)} ont échoué ✅")
    print(f"Mots de passe valides: {passed_count}/{len(valid_passwords)} ont réussi ✅")
    
    if failed_count == len(invalid_passwords) and passed_count == len(valid_passwords):
        print("\n✅ TOUS LES TESTS SONT PASSÉS!")
        print("Le système de validation fonctionne correctement.")
        return 0
    else:
        print("\n❌ CERTAINS TESTS ONT ÉCHOUÉ!")
        print("Vérifiez la configuration de la validation.")
        return 1


if __name__ == '__main__':
    exit_code = main()
    sys.exit(exit_code)

