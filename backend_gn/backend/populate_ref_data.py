"""
Script to populate reference tables with initial data
"""
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from referentiels.models import (
    RefStatutFiche, RefTypeInfraction, RefStatutAffaire, RefTypePhoto,
    RefTypeRapport, RefFormatRapport, RefTypeNotification, RefStatutCompte,
    RefTypeSession, RefTypeBiometrie, RefTypePrediction
)

def populate_ref_statut_compte():
    statuts = [
        'Actif',
        'Inactif',
        'Suspendu',
        'En attente',
        'Verrouillé',
    ]
    for statut in statuts:
        RefStatutCompte.objects.get_or_create(nom=statut)
    print(f"✅ {len(statuts)} statuts de compte créés")

def populate_ref_statut_fiche():
    statuts = [
        'Active',
        'Archivée',
        'En cours',
        'Clôturée',
    ]
    for statut in statuts:
        RefStatutFiche.objects.get_or_create(nom=statut)
    print(f"✅ {len(statuts)} statuts de fiche créés")

def populate_ref_type_infraction():
    types = [
        'Vol',
        'Agression',
        'Fraude',
        'Trafic de drogue',
        'Homicide',
        'Cambriolage',
        'Escroquerie',
        'Vandalisme',
        'Terrorisme',
        'Cybercriminalité',
    ]
    for type_inf in types:
        RefTypeInfraction.objects.get_or_create(nom=type_inf)
    print(f"✅ {len(types)} types d'infraction créés")

def populate_ref_statut_affaire():
    statuts = [
        'Ouverte',
        'En cours',
        'Classée',
        'Jugée',
        'Appel',
    ]
    for statut in statuts:
        RefStatutAffaire.objects.get_or_create(nom=statut)
    print(f"✅ {len(statuts)} statuts d'affaire créés")

def populate_ref_type_photo():
    types = [
        'Portrait',
        'Profil',
        'Scène de crime',
        'Preuve',
        'Identification',
    ]
    for type_photo in types:
        RefTypePhoto.objects.get_or_create(nom=type_photo)
    print(f"✅ {len(types)} types de photo créés")

def populate_ref_type_rapport():
    types = [
        'Enquête',
        'Scientifique',
        'Statistique',
        'Analytique',
        'Audit',
    ]
    for type_rapport in types:
        RefTypeRapport.objects.get_or_create(nom=type_rapport)
    print(f"✅ {len(types)} types de rapport créés")

def populate_ref_format_rapport():
    formats = [
        'PDF',
        'Excel',
        'Word',
        'HTML',
        'CSV',
    ]
    for format_rapport in formats:
        RefFormatRapport.objects.get_or_create(nom=format_rapport)
    print(f"✅ {len(formats)} formats de rapport créés")

def populate_ref_type_notification():
    types = [
        'Email',
        'SMS',
        'Système',
        'Push',
        'Alerte',
    ]
    for type_notif in types:
        RefTypeNotification.objects.get_or_create(nom=type_notif)
    print(f"✅ {len(types)} types de notification créés")

def populate_ref_type_session():
    types = [
        'Web',
        'Mobile',
        'API',
        'Admin',
    ]
    for type_session in types:
        RefTypeSession.objects.get_or_create(nom=type_session)
    print(f"✅ {len(types)} types de session créés")

def populate_ref_type_biometrie():
    types = [
        'Empreinte digitale',
        'Reconnaissance faciale',
        'Iris',
        'ADN',
        'Voix',
    ]
    for type_bio in types:
        RefTypeBiometrie.objects.get_or_create(nom=type_bio)
    print(f"✅ {len(types)} types de biométrie créés")

def populate_ref_type_prediction():
    types = [
        'Récidive',
        'Dangerosité',
        'Identification',
        'Association criminelle',
        'Zone à risque',
    ]
    for type_pred in types:
        RefTypePrediction.objects.get_or_create(nom=type_pred)
    print(f"✅ {len(types)} types de prédiction créés")

if __name__ == '__main__':
    print("🚀 Début du peuplement des tables de référence...\n")
    
    populate_ref_statut_compte()
    populate_ref_statut_fiche()
    populate_ref_type_infraction()
    populate_ref_statut_affaire()
    populate_ref_type_photo()
    populate_ref_type_rapport()
    populate_ref_format_rapport()
    populate_ref_type_notification()
    populate_ref_type_session()
    populate_ref_type_biometrie()
    populate_ref_type_prediction()
    
    print("\n✅ Toutes les tables de référence ont été peuplées avec succès !")

