"""
Script pour réinitialiser tous les mots de passe des utilisateurs existants
Exécuter avec: python reset_passwords.py
"""

import os
import django

# Configuration Django
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'backend_gn.settings')
django.setup()

from utilisateur.models import UtilisateurModel

def reset_all_passwords():
    """Réinitialise tous les mots de passe des utilisateurs"""
    
    print("\n" + "="*80)
    print("🔐 RÉINITIALISATION DES MOTS DE PASSE")
    print("="*80)
    
    users = UtilisateurModel.objects.all().order_by('id')
    
    if users.count() == 0:
        print("\n⚠️  AUCUN utilisateur dans la base de données!")
        return
    
    print(f"\n📊 Nombre total d'utilisateurs : {users.count()}\n")
    
    # Créer un dictionnaire pour mapper les rôles à des mots de passe par défaut
    role_passwords = {
        'Administrateur Système': 'Admin123!',
        'Administrateur Systeme': 'Admin123!',
        'administrateur': 'Admin123!',
        'Enquêteur Principal': 'Enqueteur123!',
        'Analyste': 'Analyste123!',
        'Observateur': 'Observateur123!',
        'Opérateur de Saisie': 'Operateur123!',
        'Superviseur': 'Superviseur123!',
        'Enquêteur Junior': 'Junior123!',
    }
    
    results = []
    
    for user in users:
        # Déterminer le mot de passe par défaut selon le rôle
        default_password = role_passwords.get(user.role, 'Password123!')
        
        # Pour les superusers, utiliser un mot de passe admin
        if user.is_superuser:
            default_password = 'Admin123!'
        
        # Réinitialiser le mot de passe
        user.set_password(default_password)
        user.save()
        
        results.append({
            'id': user.id,
            'email': user.email,
            'username': getattr(user, 'username', 'N/A'),
            'nom': f"{user.nom or ''} {user.prenom or ''}".strip() or 'N/A',
            'role': user.role or 'N/A',
            'password': default_password
        })
        
        print(f"✅ {user.email} - Mot de passe réinitialisé : {default_password}")
    
    # Afficher le résumé
    print("\n" + "="*80)
    print("📋 RÉSUMÉ DES UTILISATEURS AVEC LEURS MOTS DE PASSE")
    print("="*80)
    print(f"\n{'ID':<5} {'Email':<35} {'Username':<20} {'Nom':<25} {'Rôle':<25} {'Mot de passe':<20}")
    print("-"*140)
    
    for result in results:
        print(f"{result['id']:<5} {result['email']:<35} {result['username']:<20} {result['nom']:<25} {result['role']:<25} {result['password']:<20}")
    
    print("\n" + "="*80)
    print("✅ TOUS LES MOTS DE PASSE ONT ÉTÉ RÉINITIALISÉS")
    print("="*80)
    print("\n💡 Vous pouvez maintenant vous connecter avec :")
    print("   - Email/Username de l'utilisateur")
    print("   - Le mot de passe correspondant (voir le tableau ci-dessus)")
    print("\n")


if __name__ == '__main__':
    reset_all_passwords()

