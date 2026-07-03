"""
Script pour afficher les comptes administrateurs
"""

import sys
import os
import django

# Configurer Django
sys.path.append(os.path.dirname(os.path.abspath(__file__)))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'backend_gn.settings')
django.setup()

from django.contrib.auth import get_user_model

User = get_user_model()


def show_admin_accounts():
    """Affiche tous les comptes administrateurs"""
    
    print("\n" + "="*60)
    print("👤 COMPTES ADMINISTRATEURS")
    print("="*60)
    
    # Rechercher les administrateurs
    admins = User.objects.filter(role='Administrateur Système')
    
    if not admins.exists():
        print("\n❌ Aucun administrateur trouvé.")
        print("\n💡 Recherche de tous les utilisateurs...")
        
        all_users = User.objects.all()
        if all_users.exists():
            print(f"\n📊 Total utilisateurs: {all_users.count()}")
            for user in all_users:
                print(f"\n📧 Email: {user.email}")
                print(f"   Nom: {user.nom} {user.prenom}")
                print(f"   Rôle: {user.role or 'Pas de rôle'}")
                print(f"   Actif: {'✅ Oui' if user.is_active else '❌ Non'}")
        else:
            print("\n❌ Aucun utilisateur dans la base de données.")
        return
    
    print(f"\n✅ {admins.count()} administrateur(s) trouvé(s):\n")
    
    for admin in admins:
        print("="*60)
        print(f"📧 Email:      {admin.email}")
        print(f"👤 Nom:        {admin.nom} {admin.prenom}")
        print(f"🔐 Username:   {admin.username}")
        print(f"🏷️  Rôle:       {admin.role}")
        print(f"📞 Téléphone:  {admin.telephone or 'Non renseigné'}")
        print(f"🎖️  Grade:      {admin.grade or 'Non renseigné'}")
        print(f"🆔 Matricule:  {admin.matricule or 'Non renseigné'}")
        print(f"✅ Actif:      {'Oui' if admin.is_active else 'Non'}")
        print(f"🔑 Superuser:  {'Oui' if admin.is_superuser else 'Non'}")
        print(f"📅 Créé le:    {admin.dateCreation}")
        print(f"🕐 Dernière connexion: {admin.derniereConnexion or 'Jamais'}")
        print("="*60)
    
    print("\n" + "="*60)
    print("ℹ️  INFORMATIONS DE CONNEXION")
    print("="*60)
    print("\nPour vous connecter en tant qu'administrateur:")
    print("📧 Email:    (voir ci-dessus)")
    print("🔑 Mot de passe: (celui que vous avez défini)")
    print("\n⚠️  Si vous avez oublié le mot de passe, utilisez:")
    print("   python reset_users.py")
    print("="*60)


if __name__ == '__main__':
    show_admin_accounts()

