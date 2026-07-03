#!/usr/bin/env python
"""
Script de test pour vérifier tous les messages d'erreur de connexion
"""
import os
import django
import requests
import json

# Setup Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'backend_gn.settings')
django.setup()

from django.contrib.auth import get_user_model

User = get_user_model()

API_URL = 'http://localhost:8000/api/utilisateur/login/'
TEST_PASSWORD = os.environ.get('DEV_DEFAULT_PASSWORD', '')

def test_login(email, password, test_name):
    """Teste une tentative de connexion et affiche le résultat"""
    print(f"\n{'='*70}")
    print(f"🧪 TEST: {test_name}")
    print(f"{'='*70}")
    print(f"📧 Email: {email}")
    print(f"🔑 Password: {'*' * len(password) if password else '(vide)'}")
    print()
    
    try:
        response = requests.post(
            API_URL,
            json={'email': email, 'password': password},
            headers={'Content-Type': 'application/json'}
        )
        
        if response.status_code == 200:
            print(f"✅ SUCCÈS - Connexion réussie!")
            data = response.json()
            print(f"   Utilisateur: {data.get('user', {}).get('email')}")
            print(f"   Rôle: {data.get('user', {}).get('role')}")
        else:
            print(f"❌ ERREUR {response.status_code}")
            try:
                error_data = response.json()
                print(f"   Message d'erreur:")
                
                if 'email' in error_data:
                    print(f"   📧 Email: {error_data['email'][0] if isinstance(error_data['email'], list) else error_data['email']}")
                
                if 'password' in error_data:
                    print(f"   🔑 Password: {error_data['password'][0] if isinstance(error_data['password'], list) else error_data['password']}")
                
                if 'non_field_errors' in error_data:
                    print(f"   ⚠️  Erreur: {error_data['non_field_errors'][0] if isinstance(error_data['non_field_errors'], list) else error_data['non_field_errors']}")
                
                if 'detail' in error_data:
                    print(f"   ℹ️  Détail: {error_data['detail']}")
                    
            except:
                print(f"   Réponse: {response.text}")
                
    except requests.exceptions.ConnectionError:
        print(f"❌ ERREUR: Impossible de se connecter au serveur")
        print(f"   Assurez-vous que le serveur Django est démarré sur http://localhost:8000")
    except Exception as e:
        print(f"❌ ERREUR INATTENDUE: {str(e)}")

def main():
    print('=' * 70)
    print('🧪 TEST DES MESSAGES D\'ERREUR DE CONNEXION')
    print('=' * 70)
    print()
    print('Ce script teste tous les scénarios d\'erreur possibles')
    print()
    
    # Vérifier qu'il y a au moins un utilisateur
    users_count = User.objects.count()
    print(f'📊 Utilisateurs dans la base: {users_count}')
    
    if users_count > 0:
        user = User.objects.first()
        print(f'✅ Utilisateur de test: {user.email}')
        print()
    else:
        print('⚠️  Aucun utilisateur trouvé. Créez-en un avec: python reset_users.py')
        return

    if not TEST_PASSWORD:
        print('⚠️  DEV_DEFAULT_PASSWORD non défini dans .env — tests de connexion ignorés.')
        return

    input('Appuyez sur Entrée pour commencer les tests...')

    # TEST 1: Email vide
    test_login('', TEST_PASSWORD, 'Email vide')
    
    # TEST 2: Mot de passe vide
    test_login('admin@gn.mg', '', 'Mot de passe vide')
    
    # TEST 3: Format email invalide
    test_login('adminATgn.mg', TEST_PASSWORD, 'Format email invalide (sans @)')

    # TEST 4: Format email invalide (sans point)
    test_login('admin@gnmg', TEST_PASSWORD, 'Format email invalide (sans point après @)')

    # TEST 5: Email inexistant
    test_login('utilisateur_inexistant@exemple.com', TEST_PASSWORD, 'Email inexistant')

    # TEST 6: Mot de passe incorrect
    test_login('admin@gn.mg', 'mauvais_mot_de_passe', 'Mot de passe incorrect')

    # TEST 7: Connexion réussie
    test_login('admin@gn.mg', TEST_PASSWORD, 'Connexion réussie (cas normal)')

    # TEST 8: Email avec espaces
    test_login('  admin@gn.mg  ', TEST_PASSWORD, 'Email avec espaces (doit fonctionner)')

    # TEST 9: Email en majuscules
    test_login('ADMIN@GN.MG', TEST_PASSWORD, 'Email en majuscules (doit fonctionner)')
    
    print()
    print('=' * 70)
    print('✅ TESTS TERMINÉS')
    print('=' * 70)
    print()
    print('Résumé des messages d\'erreur attendus:')
    print('  1. Email vide → "L\'adresse email est requise"')
    print('  2. Mot de passe vide → "Le mot de passe est requis"')
    print('  3. Format email invalide → "Format d\'email invalide"')
    print('  4. Email inexistant → "Aucun compte n\'existe avec l\'email..."')
    print('  5. Mot de passe incorrect → "Mot de passe incorrect"')
    print('  6. Connexion réussie → Status 200 avec token')

if __name__ == '__main__':
    main()

