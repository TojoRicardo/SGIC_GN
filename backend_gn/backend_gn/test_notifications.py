#!/usr/bin/env python
"""
Script de test pour le système de notifications
Exécuter avec: python manage.py shell < test_notifications.py
"""

print("=" * 60)
print("🔔 TEST DU SYSTÈME DE NOTIFICATIONS")
print("=" * 60)

# Import des modèles
from Notification.models import Notification
from Notification.utils import (
    creer_notification,
    creer_notification_pour_role,
    NotificationTypes,
    notifier_analyse_ia_terminee,
    notifier_rapport_genere
)
from Utilisateur.models import UtilisateurModel, RoleModel
from Criminel.models import CriminalFicheCriminelle

print("\n📊 État initial:")
print(f"   - Notifications existantes: {Notification.objects.count()}")
print(f"   - Utilisateurs: {UtilisateurModel.objects.count()}")
print(f"   - Rôles: {RoleModel.objects.count()}")
print(f"   - Fiches criminelles: {CriminalFicheCriminelle.objects.count()}")

# Test 1: Créer une notification simple
print("\n" + "=" * 60)
print("TEST 1: Création de notification simple")
print("=" * 60)

try:
    premier_utilisateur = UtilisateurModel.objects.first()
    if premier_utilisateur:
        notification = creer_notification(
            utilisateur=premier_utilisateur,
            titre="Test de notification",
            message="Ceci est un test du système de notifications",
            type="info",
            lien="/dashboard"
        )
        print(f"✅ Notification créée: ID={notification.id}")
        print(f"   Pour: {premier_utilisateur.username}")
        print(f"   Titre: {notification.titre}")
    else:
        print("❌ Aucun utilisateur trouvé dans la base")
except Exception as e:
    print(f"❌ Erreur: {e}")

# Test 2: Créer une notification pour un rôle
print("\n" + "=" * 60)
print("TEST 2: Notification pour un rôle")
print("=" * 60)

try:
    role_admin = RoleModel.objects.filter(nom__icontains="admin").first()
    if role_admin:
        notifications = creer_notification_pour_role(
            role=role_admin.nom,
            titre="Notification pour Administrateurs",
            message="Test de notification par rôle",
            type="warning"
        )
        print(f"✅ {len(notifications)} notification(s) créée(s) pour le rôle '{role_admin.nom}'")
        for notif in notifications:
            print(f"   → {notif.utilisateur.username}")
    else:
        print("⚠️  Aucun rôle 'Administrateur' trouvé")
except Exception as e:
    print(f"❌ Erreur: {e}")

# Test 3: Tester les types prédéfinis
print("\n" + "=" * 60)
print("TEST 3: Types de notifications prédéfinis")
print("=" * 60)

try:
    if premier_utilisateur:
        # Test fiche créée
        notif1 = NotificationTypes.fiche_creee(
            utilisateur=premier_utilisateur,
            numero_fiche="FC-TEST-001",
            createur="TestUser"
        )
        print(f"✅ Notification 'fiche_creee' créée: ID={notif1.id}")
        
        # Test analyse IA terminée
        notif2 = NotificationTypes.analyse_ia_terminee(
            utilisateur=premier_utilisateur,
            numero_fiche="FC-TEST-001"
        )
        print(f"✅ Notification 'analyse_ia_terminee' créée: ID={notif2.id}")
        
        # Test rapport généré
        notif3 = NotificationTypes.rapport_genere(
            utilisateur=premier_utilisateur,
            type_rapport="Rapport de Test"
        )
        print(f"✅ Notification 'rapport_genere' créée: ID={notif3.id}")
except Exception as e:
    print(f"❌ Erreur: {e}")

# Test 4: Simuler une création de fiche (signal)
print("\n" + "=" * 60)
print("TEST 4: Signal de création de fiche")
print("=" * 60)

try:
    count_avant = Notification.objects.count()
    
    # Créer une fiche (devrait déclencher le signal)
    fiche = CriminalFicheCriminelle.objects.create(
        nom="Test",
        prenom="Signal",
        date_naissance="1990-01-01",
        sexe="M"
    )
    
    count_apres = Notification.objects.count()
    nouvelles_notifs = count_apres - count_avant
    
    print(f"✅ Fiche créée: ID={fiche.id}")
    print(f"   Nouvelles notifications créées automatiquement: {nouvelles_notifs}")
    
    if nouvelles_notifs > 0:
        print("✅ Le signal fonctionne correctement!")
        dernières = Notification.objects.order_by('-date_creation')[:nouvelles_notifs]
        for notif in dernières:
            print(f"   → {notif.utilisateur.username}: {notif.titre}")
    else:
        print("⚠️  Aucune notification créée (vérifier les rôles)")
    
    # Nettoyer
    fiche.delete()
    print(f"   Fiche de test supprimée")
    
except Exception as e:
    print(f"❌ Erreur: {e}")

# Résumé final
print("\n" + "=" * 60)
print("📊 RÉSUMÉ FINAL")
print("=" * 60)

try:
    total = Notification.objects.count()
    non_lues = Notification.objects.filter(lue=False).count()
    
    print(f"   Total notifications: {total}")
    print(f"   Non lues: {non_lues}")
    print(f"   Lues: {total - non_lues}")
    
    # Statistiques par type
    print("\n   Par type:")
    for type_notif in ['info', 'success', 'warning', 'error']:
        count = Notification.objects.filter(type=type_notif).count()
        print(f"      - {type_notif}: {count}")
    
    # Statistiques par utilisateur
    print("\n   Par utilisateur:")
    for user in UtilisateurModel.objects.all()[:5]:
        count = Notification.objects.filter(utilisateur=user).count()
        non_lues_user = Notification.objects.filter(utilisateur=user, lue=False).count()
        print(f"      - {user.username}: {count} total ({non_lues_user} non lues)")
    
except Exception as e:
    print(f"❌ Erreur: {e}")

print("\n" + "=" * 60)
print("✅ TESTS TERMINÉS")
print("=" * 60)
print("\n💡 Pour voir les notifications dans l'interface:")
print("   1. Démarrez le frontend (npm run dev)")
print("   2. Connectez-vous")
print("   3. Regardez l'icône 🔔 en haut à droite")
print("   4. Cliquez pour voir les notifications")
print("\n💡 Pour tester via l'API:")
print("   POST http://localhost:8000/api/notifications/tester/")
print("=" * 60)

