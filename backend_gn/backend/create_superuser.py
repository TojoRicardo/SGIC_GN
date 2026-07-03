"""
Script to create a superuser with all required fields
"""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from authentication.models import AuthUtilisateur
from referentiels.models import RefStatutCompte
from django.contrib.auth.hashers import make_password

def create_superuser():
    # Vérifier si l'admin existe déjà
    if AuthUtilisateur.objects.filter(username='admin').exists():
        print("⚠️ Le superuser 'admin' existe déjà")
        return
    
    # Obtenir le statut "Actif"
    statut_actif = RefStatutCompte.objects.get(nom='Actif')
    
    # Créer le superuser
    superuser = AuthUtilisateur.objects.create(
        username='admin',
        email='admin@example.com',
        matricule='ADM001',
        nom='Administrateur',
        prenom='Système',
        password=make_password('Admin@123'),  # Mot de passe par défaut
        is_staff=True,
        is_superuser=True,
        is_active=True,
        statut_compte=statut_actif,
        grade='Colonel',
        unite_service='Direction Générale',
    )
    
    print("✅ Superuser créé avec succès !")
    print(f"   Username: admin")
    print(f"   Email: admin@example.com")
    print(f"   Password: Admin@123")
    print(f"   Matricule: ADM001")
    print("\n⚠️ IMPORTANT: Changez le mot de passe après la première connexion !")

if __name__ == '__main__':
    create_superuser()

