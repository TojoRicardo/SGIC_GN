import os, sys, json
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'backend_gn.settings')

import django
django.setup()

from django.test import RequestFactory
from utilisateur.serializers import LoginSerializer
from django.contrib.auth import get_user_model

User = get_user_model()

print("=== Test 1: Login avec username 'Ricardo' ===")
data = {"username": "Ricardo", "password": "test123", "pin": ""}
s = LoginSerializer(data=data)
if s.is_valid():
    print("  VALID:", s.validated_data.keys())
else:
    print("  ERRORS:", json.dumps(s.errors, ensure_ascii=False, default=str))

print("\n=== Test 2: Login avec email 'admin@gendarmerie.dz' ===")
data = {"email": "admin@gendarmerie.dz", "password": "test123", "pin": ""}
s = LoginSerializer(data=data)
if s.is_valid():
    print("  VALID:", s.validated_data.keys())
else:
    print("  ERRORS:", json.dumps(s.errors, ensure_ascii=False, default=str))

print("\n=== Test 3: Login sans email ni username ===")
data = {"password": "test123", "pin": ""}
s = LoginSerializer(data=data)
if s.is_valid():
    print("  VALID")
else:
    print("  ERRORS:", json.dumps(s.errors, ensure_ascii=False, default=str))
    print("  ERRORS bytes:", len(json.dumps(s.errors, ensure_ascii=False, default=str).encode('utf-8')))

print("\n=== Test 4: Login avec email vide ===")
data = {"email": "", "password": "test123", "pin": ""}
s = LoginSerializer(data=data)
if s.is_valid():
    print("  VALID")
else:
    print("  ERRORS:", json.dumps(s.errors, ensure_ascii=False, default=str))
    print("  ERRORS bytes:", len(json.dumps(s.errors, ensure_ascii=False, default=str).encode('utf-8')))

print("\n=== Test 5: Verifier mot de passe utilisateur Ricardo ===")
user = User.objects.get(username="Ricardo")
print(f"  has_usable_password: {user.has_usable_password()}")
print(f"  password hash prefix: {user.password[:30]}...")
print(f"  check_password('admin'): {user.check_password('admin')}")
print(f"  check_password('admin123'): {user.check_password('admin123')}")
print(f"  check_password('Ricardo'): {user.check_password('Ricardo')}")
print(f"  check_password('password'): {user.check_password('password')}")
print(f"  check_password('123456'): {user.check_password('123456')}")

print("\n=== Test 6: Verifier si PIN est configure ===")
has_pin = hasattr(user, 'pin_code') and user.pin_code
print(f"  has pin_code attr: {hasattr(user, 'pin_code')}")
if hasattr(user, 'pin_code'):
    print(f"  pin_code value: {bool(user.pin_code)}")
