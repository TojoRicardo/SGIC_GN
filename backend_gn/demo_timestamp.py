"""
Démonstration de la reconnaissance faciale avec HORODATAGE (Timestamp)
Usage: python demo_timestamp.py photo.jpg
"""

import sys
import os
from reconnaissance_faciale_avec_timestamp import ReconnaissanceFacialeTimestamp


def demo_avec_timestamp(image_path):
    """
    Génère tous les formats avec timestamp visible
    """
    if not os.path.exists(image_path):
        print(f"❌ Erreur: Le fichier '{image_path}' n'existe pas")
        return
    
    rf = ReconnaissanceFacialeTimestamp()
    
    print("\n" + "⏰" * 30)
    print("DÉMONSTRATION RECONNAISSANCE FACIALE AVEC TIMESTAMP")
    print("⏰" * 30 + "\n")
    
    # Format 1 : Analyse complète avec timestamp
    print("1️⃣  Génération : Format Professionnel avec Timestamp...")
    try:
        resultats = rf.analyser_avec_timestamp_complet(image_path, "format1_avec_timestamp.jpg")
        print(f"   ✅ Terminé !")
        print(f"   📁 Fichier : format1_avec_timestamp.jpg")
        print(f"   📅 Date : {resultats['date']}")
        print(f"   🕐 Heure : {resultats['heure']}")
        print(f"   👤 Visages : {resultats['nombre_visages']}")
        
        for visage in resultats['visages']:
            print(f"      - Visage #{visage['numero']}: Qualité {visage['qualite']}% | Timestamp: {visage['timestamp_detection']}")
    
    except Exception as e:
        print(f"   ❌ Erreur : {str(e)}")
    
    # Format 2 : Surveillance temps réel
    print("\n2️⃣  Génération : Surveillance avec Timestamp Temps Réel...")
    try:
        resultats = rf.surveillance_avec_timestamp(image_path, "format2_surveillance_timestamp.jpg")
        print(f"   ✅ Terminé !")
        print(f"   📁 Fichier : format2_surveillance_timestamp.jpg")
        print(f"   ⏱️  Timestamp : {resultats['timestamp']}")
        print(f"   👥 Sujets détectés : {resultats['nombre_visages']}")
        print(f"   🎥 Mode : {resultats['mode'].upper()}")
    except Exception as e:
        print(f"   ❌ Erreur : {str(e)}")
    
    print("\n" + "="*60)
    print("✅ GÉNÉRATION TERMINÉE")
    print("="*60)
    
    print("\n📂 Fichiers créés avec timestamp :")
    print("   1. format1_avec_timestamp.jpg         - Analyse complète")
    print("   2. format2_surveillance_timestamp.jpg - Style surveillance")
    
    print("\n✨ Les deux images incluent :")
    print("   ✅ Date et heure en haut (header)")
    print("   ✅ Timestamp complet en bas (footer)")
    print("   ✅ Horodatage pour chaque visage détecté")


def demo_comparaison_timestamp(image1_path, image2_path):
    """
    Comparaison avec timestamp
    """
    rf = ReconnaissanceFacialeTimestamp()
    
    print("\n" + "⏰" * 30)
    print("COMPARAISON AVEC HORODATAGE")
    print("⏰" * 30 + "\n")
    
    print(f"📸 Image 1 : {image1_path}")
    print(f"📸 Image 2 : {image2_path}")
    print("\n⏳ Analyse en cours...")
    
    try:
        resultats = rf.comparaison_avec_timestamp(image1_path, image2_path, "comparaison_avec_timestamp.jpg")
        
        print("\n" + "="*60)
        print("📊 RÉSULTATS DE LA COMPARAISON")
        print("="*60)
        
        print(f"\n🕐 Timestamp : {resultats['timestamp']}")
        
        if resultats['correspondance']:
            print("\n✅ MATCH POSITIF !")
            print(f"   Confiance : {resultats['confiance']}%")
        else:
            print("\n❌ PAS DE CORRESPONDANCE")
            print(f"   Confiance : {resultats['confiance']}%")
        
        print(f"\n📏 Distance faciale : {resultats['distance']}")
        print(f"📁 Fichier créé : {resultats['image_resultat']}")
        
        print("\n💡 L'image inclut :")
        print("   ✅ Timestamp complet en haut")
        print("   ✅ Date d'analyse en bas")
        print("   ✅ Rapport horodaté")
        
    except Exception as e:
        print(f"\n❌ Erreur : {str(e)}")


def afficher_aide():
    """Affiche l'aide"""
    print("""
╔══════════════════════════════════════════════════════════════════════════════╗
║                                                                              ║
║        ⏰ RECONNAISSANCE FACIALE AVEC HORODATAGE (TIMESTAMP)                 ║
║                                                                              ║
╚══════════════════════════════════════════════════════════════════════════════╝

📖 UTILISATION :

1️⃣  Analyser une image avec timestamp :
   python demo_timestamp.py photo.jpg

2️⃣  Comparer deux visages avec timestamp :
   python demo_timestamp.py photo1.jpg photo2.jpg


✨ NOUVEAUTÉ : HORODATAGE COMPLET

📌 Format 1 : ANALYSE AVEC TIMESTAMP
   ┌─────────────────────────────────────────────┐
   │ SYSTEME RECONNAISSANCE FACIALE              │
   │ DATE: Vendredi 25 Octobre 2025              │
   │ HEURE: 03:48:25                             │
   ├─────────────────────────────────────────────┤
   │                                             │
   │  [IMAGE AVEC ANNOTATIONS]                   │
   │  VISAGE #1 | Qualité: 85%                  │
   │  Detect: 03:48:25                           │
   │                                             │
   ├─────────────────────────────────────────────┤
   │ ANALYSE COMPLETE - 1 visage(s)              │
   │ Timestamp: 25/10/2025 03:48:25              │
   └─────────────────────────────────────────────┘

📌 Format 2 : SURVEILLANCE TEMPS RÉEL
   ┌─────────────────────────────────────────────┐
   │ [ SURVEILLANCE ACTIVE ]                     │
   │ Vendredi 25 Octobre 2025                    │
   │ 03:48:25                          REC ●     │
   ├─────────────────────────────────────────────┤
   │                                             │
   │  SUJET #001                                 │
   │  T: 03:48:25                                │
   │                                             │
   ├─────────────────────────────────────────────┤
   │ DETECTES: 1 | TIMESTAMP: 25/10/2025 03:48  │
   └─────────────────────────────────────────────┘

📌 Format 3 : COMPARAISON HORODATÉE
   ┌─────────────────────────────────────────────┐
   │ COMPARAISON - Timestamp: 25/10/2025 03:48   │
   ├─────────────────────────────────────────────┤
   │ [Photo 1] → MATCH! → [Photo 2]              │
   │              87.3%                          │
   ├─────────────────────────────────────────────┤
   │ Analyse effectuee le: 25/10/2025 03:48      │
   └─────────────────────────────────────────────┘


🎯 AVANTAGES DE L'HORODATAGE :

✅ Traçabilité complète
✅ Date et heure d'analyse
✅ Timestamp pour chaque détection
✅ Valeur légale (preuve horodatée)
✅ Format professionnel
✅ Audit et conformité


💡 EXEMPLES :

# Analyser un suspect avec horodatage
python demo_timestamp.py suspect.jpg

# Comparer avec timestamp
python demo_timestamp.py suspect.jpg fiche.jpg


📁 SORTIE :

Les images incluent TOUTES le timestamp :
- format1_avec_timestamp.jpg
- format2_surveillance_timestamp.jpg
- comparaison_avec_timestamp.jpg


═══════════════════════════════════════════════════════════════════════════════
""")


if __name__ == "__main__":
    if len(sys.argv) == 1:
        afficher_aide()
    
    elif len(sys.argv) == 2:
        demo_avec_timestamp(sys.argv[1])
    
    elif len(sys.argv) == 3:
        demo_comparaison_timestamp(sys.argv[1], sys.argv[2])
    
    else:
        print("❌ Erreur : Trop d'arguments")
        print("\nUsage :")
        print("   python demo_timestamp.py photo.jpg")
        print("   python demo_timestamp.py photo1.jpg photo2.jpg")

