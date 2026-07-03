"""
Script de test local pour le LoginSerializer.
Requiert DEV_DEFAULT_PASSWORD dans .env pour les tests de mot de passe.
"""
import os
import json

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'backend_gn.settings')

import django
django.setup()

from django.test import RequestFactory
from utilisateur.serializers import LoginSerializer
from django.contrib.auth import get_user_model

User = get_user_model()

TEST_PASSWORD = os.environ.get('DEV_DEFAULT_PASSWORD', '')

if not TEST_PASSWORD:
    print("⚠️  DEV_DEFAULT_PASSWORD non défini — tests de mot de passe ignorés.")
    print("   Copiez .env.example vers .env et définissez DEV_DEFAULT_PASSWORD.\n")

print("=== Test 1: Login avec username 'Ricardo' ===")
data = {"username": "Ricardo", "password": TEST_PASSWORD or "placeholder", "pin": ""}
s = LoginSerializer(data=data)
if s.is_valid():
    print("  VALID:", s.validated_data.keys())
else:
    print("  ERRORS:", json.dumps(s.errors, ensure_ascii=False, default=str))

print("\n=== Test 2: Login avec email 'admin@gendarmerie.dz' ===")
data = {"email": "admin@gendarmerie.dz", "password": TEST_PASSWORD or "placeholder", "pin": ""}
s = LoginSerializer(data=data)
if s.is_valid():
    print("  VALID:", s.validated_data.keys())
else:
    print("  ERRORS:", json.dumps(s.errors, ensure_ascii=False, default=str))

print("\n=== Test 3: Login sans email ni username ===")
data = {"password": TEST_PASSWORD or "placeholder", "pin": ""}
s = LoginSerializer(data=data)
if s.is_valid():
    print("  VALID")
else:
    print("  ERRORS:", json.dumps(s.errors, ensure_ascii=False, default=str))

print("\n=== Test 4: Login avec email vide ===")
data = {"email": "", "password": TEST_PASSWORD or "placeholder", "pin": ""}
s = LoginSerializer(data=data)
if s.is_valid():
    print("  VALID")
else:
    print("  ERRORS:", json.dumps(s.errors, ensure_ascii=False, default=str))

if TEST_PASSWORD:
    print("\n=== Test 5: Verifier mot de passe utilisateur Ricardo ===")
    try:
        user = User.objects.get(username="Ricardo")
        print(f"  has_usable_password: {user.has_usable_password()}")
        print(f"  check_password(DEV_DEFAULT_PASSWORD): {user.check_password(TEST_PASSWORD)}")
    except User.DoesNotExist:
        print("  Utilisateur Ricardo introuvable")

    print("\n=== Test 6: Verifier si PIN est configure ===")
    try:
        user = User.objects.get(username="Ricardo")
        print(f"  has pin_code attr: {hasattr(user, 'pin_code')}")
        if hasattr(user, 'pin_code'):
            print(f"  pin_code value: {bool(user.pin_code)}")
    except User.DoesNotExist:
        pass
