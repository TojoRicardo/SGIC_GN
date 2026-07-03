"""
Script pour vérifier les notifications de Ricardo
"""
from Notification.models import Notification
from Utilisateur.models import UtilisateurModel

print("\n" + "="*60)
print("VERIFICATION DES NOTIFICATIONS POUR RICARDO")
print("="*60)

try:
    # Trouver Ricardo
    ricardo = UtilisateurModel.objects.get(username="Ricardo")
    print(f"\nUtilisateur trouve: {ricardo.username}")
    print(f"Email: {ricardo.email}")
    print(f"Role: {ricardo.role}")
    
    # Ses notifications
    notifications = Notification.objects.filter(utilisateur=ricardo)
    print(f"\n{notifications.count()} notification(s) trouvee(s):")
    
    for notif in notifications.order_by('-date_creation'):
        statut = "NON LUE" if not notif.lue else "LUE"
        print(f"\n  [{statut}] {notif.titre}")
        print(f"      Type: {notif.type}")
        print(f"      Message: {notif.message}")
        print(f"      Date: {notif.date_creation.strftime('%d/%m/%Y %H:%M')}")
        if notif.lien:
            print(f"      Lien: {notif.lien}")
    
    non_lues = notifications.filter(lue=False).count()
    print(f"\n=> {non_lues} notification(s) non lue(s)")
    print("\nCES NOTIFICATIONS APPARAITRONT DANS LE FRONTEND!")
    
except UtilisateurModel.DoesNotExist:
    print("\nUtilisateur Ricardo non trouve")
except Exception as e:
    print(f"\nErreur: {e}")

print("="*60 + "\n")

