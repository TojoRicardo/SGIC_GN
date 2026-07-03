"""
Démonstration des différents styles de reconnaissance faciale
Exécuter : python demo_styles_reconnaissance.py photo.jpg
"""

import sys
import os
from reconnaissance_faciale_web import ReconnaissanceFacialeWeb


def demo_tous_les_styles(image_path):
    """
    Génère tous les styles de reconnaissance faciale disponibles
    """
    if not os.path.exists(image_path):
        print(f"❌ Erreur: Le fichier '{image_path}' n'existe pas")
        return
    
    rf = ReconnaissanceFacialeWeb()
    
    print("\n" + "🎨" * 30)
    print("DÉMONSTRATION DES STYLES DE RECONNAISSANCE FACIALE")
    print("🎨" * 30 + "\n")
    
    # Style 1 : Analyse Professionnelle
    print("1️⃣  Génération: Style Professionnel avec annotations...")
    try:
        resultats1 = rf.analyser_avec_annotations(image_path, "style1_professionnel.jpg")
        print(f"   ✅ Terminé: {resultats1['nombre_visages']} visage(s) détecté(s)")
        print(f"   📁 Fichier créé: style1_professionnel.jpg")
        
        for visage in resultats1['visages']:
            qualite = "✅ CONFORME" if visage['conforme'] else "⚠️  NON CONFORME"
            print(f"      - Visage #{visage['numero']}: Qualité {visage['qualite']}% {qualite}")
    except Exception as e:
        print(f"   ❌ Erreur: {str(e)}")
    
    # Style 2 : Surveillance
    print("\n2️⃣  Génération: Style Surveillance...")
    try:
        resultats2 = rf.detection_multiple_style_surveillance(image_path, "style2_surveillance.jpg")
        print(f"   ✅ Terminé: {resultats2['nombre_visages']} sujet(s) identifié(s)")
        print(f"   📁 Fichier créé: style2_surveillance.jpg")
    except Exception as e:
        print(f"   ❌ Erreur: {str(e)}")
    
    print("\n" + "="*60)
    print("✅ DÉMON STRATION TERMINÉE")
    print("="*60)
    
    print("\n📂 Fichiers générés:")
    print("   1. style1_professionnel.jpg  - Analyse détaillée avec infos")
    print("   2. style2_surveillance.jpg   - Style système de surveillance")
    
    print("\n💡 Pour comparer deux visages:")
    print("   python demo_styles_reconnaissance.py photo1.jpg photo2.jpg")


def demo_comparaison(image1_path, image2_path):
    """
    Génère une comparaison visuelle de deux visages
    """
    rf = ReconnaissanceFacialeWeb()
    
    print("\n" + "🔍" * 30)
    print("COMPARAISON DE DEUX VISAGES")
    print("🔍" * 30 + "\n")
    
    print(f"📸 Image 1: {image1_path}")
    print(f"📸 Image 2: {image2_path}")
    print("\n⏳ Analyse en cours...")
    
    try:
        resultats = rf.comparer_deux_visages_visuel(image1_path, image2_path, "comparaison_visuelle.jpg")
        
        print("\n" + "="*60)
        print("📊 RÉSULTATS DE LA COMPARAISON")
        print("="*60)
        
        if resultats['correspondance']:
            print("\n✅ CORRESPONDANCE TROUVÉE!")
            print(f"   Score de confiance: {resultats['confiance']}%")
        else:
            print("\n❌ PAS DE CORRESPONDANCE")
            print(f"   Score de confiance: {resultats['confiance']}%")
        
        print(f"\n📏 Distance faciale: {resultats['distance']}")
        print(f"📁 Image créée: {resultats['image_resultat']}")
        
        # Interprétation
        print("\n💡 Interprétation:")
        confiance = resultats['confiance']
        if confiance >= 70:
            print("   Très probablement la même personne")
        elif confiance >= 50:
            print("   Ressemblance possible, vérification manuelle recommandée")
        else:
            print("   Probablement deux personnes différentes")
            
    except Exception as e:
        print(f"\n❌ Erreur: {str(e)}")


def afficher_aide():
    """Affiche l'aide d'utilisation"""
    print("""
╔══════════════════════════════════════════════════════════════════════════════╗
║                                                                              ║
║           🎨 DÉMONSTRATION - STYLES DE RECONNAISSANCE FACIALE                ║
║                                                                              ║
╚══════════════════════════════════════════════════════════════════════════════╝

📖 UTILISATION:

1️⃣  Analyser une image (génère 2 styles):
   python demo_styles_reconnaissance.py photo.jpg

2️⃣  Comparer deux visages:
   python demo_styles_reconnaissance.py photo1.jpg photo2.jpg


🎨 STYLES DISPONIBLES:

📌 Style 1: PROFESSIONNEL
   - Rectangles verts autour des visages
   - Informations détaillées (dimensions, qualité)
   - Points faciaux (landmarks) affichés
   - Score de qualité avec indicateur de conformité
   - Bandeau d'informations en bas

📌 Style 2: SURVEILLANCE
   - Style système de sécurité
   - Coins marqués style "scan"
   - Croix de ciblage
   - En-tête "Gendarmerie Nationale"
   - Timestamp et numéro de sujet
   - Panneau d'état en bas

📌 Style 3: COMPARAISON
   - Deux images côte à côte
   - Zone centrale avec résultat
   - Flèches de connexion
   - Barre de confiance
   - Indicateur visuel (vert/rouge)


📝 EXEMPLES:

# Analyser une photo
python demo_styles_reconnaissance.py ma_photo.jpg

# Comparer deux personnes
python demo_styles_reconnaissance.py jean.jpg marie.jpg

# Avec chemin complet
python demo_styles_reconnaissance.py "D:\\Photos\\suspect.jpg"


💡 CONSEILS:

✅ Utilisez des photos avec des visages bien visibles
✅ Bonne luminosité
✅ Visage de face (pas de profil)
✅ Résolution minimum 200x200 pixels


📁 SORTIE:

Les images annotées seront créées dans le même dossier:
- style1_professionnel.jpg
- style2_surveillance.jpg
- comparaison_visuelle.jpg


═══════════════════════════════════════════════════════════════════════════════
""")


if __name__ == "__main__":
    if len(sys.argv) == 1:
        # Aucun argument - afficher l'aide
        afficher_aide()
    
    elif len(sys.argv) == 2:
        # Une image - générer tous les styles
        demo_tous_les_styles(sys.argv[1])
    
    elif len(sys.argv) == 3:
        # Deux images - comparaison
        demo_comparaison(sys.argv[1], sys.argv[2])
    
    else:
        print("❌ Erreur: Trop d'arguments")
        print("\nUsage:")
        print("   python demo_styles_reconnaissance.py photo.jpg")
        print("   python demo_styles_reconnaissance.py photo1.jpg photo2.jpg")

