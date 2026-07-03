"""
Script pour supprimer toutes les données de démo
Supprime tous les utilisateurs sauf l'administrateur principal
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


def delete_all_demo_data():
    """Supprime tous les utilisateurs de démo"""
    
    print("\n" + "="*60)
    print("🗑️  SUPPRESSION DES DONNÉES DE DÉMO")
    print("="*60)
    
    # Compter les utilisateurs actuels
    total_users = User.objects.count()
    print(f"\n📊 Total utilisateurs actuels: {total_users}")
    
    if total_users == 0:
        print("\n✅ Aucun utilisateur à supprimer.")
        return
    
    # Afficher tous les utilisateurs
    print("\n📋 Liste des utilisateurs actuels:")
    for user in User.objects.all():
        print(f"  - {user.email} ({user.role or 'Pas de rôle'})")
    
    # Demander confirmation
    print("\n" + "⚠️ " * 30)
    print("⚠️  ATTENTION: Cette action va supprimer TOUS les utilisateurs!")
    print("⚠️ " * 30)
    
    confirmation = input("\n🔴 Voulez-vous vraiment TOUT supprimer? (tapez 'OUI' en majuscules): ")
    
    if confirmation != "OUI":
        print("\n❌ Suppression annulée.")
        return
    
    # Deuxième confirmation
    confirmation2 = input("\n🔴 Dernière confirmation - tapez 'SUPPRIMER TOUT': ")
    
    if confirmation2 != "SUPPRIMER TOUT":
        print("\n❌ Suppression annulée.")
        return
    
    # Supprimer tous les utilisateurs
    print("\n🗑️  Suppression en cours...")
    deleted_count = User.objects.all().delete()[0]
    
    print(f"\n✅ {deleted_count} utilisateur(s) supprimé(s)")
    
    # Vérifier qu'il n'y a plus d'utilisateurs
    remaining = User.objects.count()
    print(f"📊 Utilisateurs restants: {remaining}")
    
    if remaining == 0:
        print("\n" + "="*60)
        print("✅ BASE DE DONNÉES NETTOYÉE")
        print("="*60)
        print("\n💡 Vous pouvez maintenant:")
        print("   1. Créer un nouvel administrateur")
        print("   2. Importer de nouvelles données")
        print("   3. Commencer avec une base propre")
        print("\n📝 Pour créer un superuser:")
        print("   python manage.py createsuperuser")
    else:
        print("\n⚠️  Attention: Il reste des utilisateurs dans la base")


def delete_only_demo_users():
    """Supprime uniquement les utilisateurs de démo, garde l'admin principal"""
    
    print("\n" + "="*60)
    print("🗑️  SUPPRESSION DES UTILISATEURS DE DÉMO SEULEMENT")
    print("="*60)
    
    # Demander quel email garder
    admin_email = input("\n📧 Email de l'administrateur à GARDER (ex: admin@gn.mg): ").strip().lower()
    
    if not admin_email:
        print("\n❌ Email requis.")
        return
    
    # Vérifier que l'admin existe
    try:
        admin_user = User.objects.get(email=admin_email)
        print(f"\n✅ Administrateur trouvé: {admin_user.email}")
    except User.DoesNotExist:
        print(f"\n❌ Aucun utilisateur avec l'email '{admin_email}' n'existe.")
        return
    
    # Compter les utilisateurs à supprimer
    users_to_delete = User.objects.exclude(email=admin_email)
    count_to_delete = users_to_delete.count()
    
    if count_to_delete == 0:
        print(f"\n✅ Aucun autre utilisateur à supprimer (seulement {admin_email}).")
        return
    
    print(f"\n📋 Utilisateurs qui seront supprimés ({count_to_delete}):")
    for user in users_to_delete:
        print(f"  - {user.email} ({user.role or 'Pas de rôle'})")
    
    # Demander confirmation
    confirmation = input(f"\n🔴 Supprimer ces {count_to_delete} utilisateur(s)? (tapez 'OUI'): ")
    
    if confirmation != "OUI":
        print("\n❌ Suppression annulée.")
        return
    
    # Supprimer
    print("\n🗑️  Suppression en cours...")
    deleted_count = users_to_delete.delete()[0]
    
    print(f"\n✅ {deleted_count} utilisateur(s) supprimé(s)")
    print(f"✅ Utilisateur conservé: {admin_email}")
    
    # Afficher le résumé
    remaining = User.objects.count()
    print(f"\n📊 Utilisateurs restants: {remaining}")
    
    print("\n" + "="*60)
    print("✅ NETTOYAGE TERMINÉ")
    print("="*60)


def main():
    """Menu principal"""
    
    print("\n" + "="*60)
    print("🗑️  SUPPRESSION DES DONNÉES")
    print("="*60)
    
    print("\nChoisissez une option:")
    print("  1. Supprimer TOUS les utilisateurs")
    print("  2. Supprimer les utilisateurs de démo (garder 1 admin)")
    print("  3. Annuler")
    
    choice = input("\nVotre choix (1/2/3): ").strip()
    
    if choice == "1":
        delete_all_demo_data()
    elif choice == "2":
        delete_only_demo_users()
    elif choice == "3":
        print("\n❌ Opération annulée.")
    else:
        print("\n❌ Choix invalide.")


if __name__ == '__main__':
    main()

