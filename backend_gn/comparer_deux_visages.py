"""
Script Simple : Comparer Deux Visages
Usage: python comparer_deux_visages.py photo1.jpg photo2.jpg
"""

import face_recognition
import sys
import os

def comparer_visages(photo1, photo2):
    """Compare deux photos de visages"""
    
    print("\n" + "🔍" * 30)
    print("COMPARAISON DE DEUX VISAGES")
    print("🔍" * 30)
    
    # Vérifier que les fichiers existent
    if not os.path.exists(photo1):
        print(f"\n❌ Erreur: Le fichier '{photo1}' n'existe pas")
        return
    
    if not os.path.exists(photo2):
        print(f"\n❌ Erreur: Le fichier '{photo2}' n'existe pas")
        return
    
    print(f"\n📸 Photo 1: {photo1}")
    print(f"📸 Photo 2: {photo2}")
    
    try:
        # Charger les images
        print("\n1️⃣  Chargement des images...")
        image1 = face_recognition.load_image_file(photo1)
        image2 = face_recognition.load_image_file(photo2)
        print("   ✅ Images chargées")
        
        # Détecter les visages
        print("\n2️⃣  Détection des visages...")
        print("   (Cela peut prendre quelques secondes...)")
        
        visages1 = face_recognition.face_locations(image1, model="hog")
        visages2 = face_recognition.face_locations(image2, model="hog")
        
        print(f"   ✅ Photo 1: {len(visages1)} visage(s) détecté(s)")
        print(f"   ✅ Photo 2: {len(visages2)} visage(s) détecté(s)")
        
        if len(visages1) == 0:
            print("\n❌ Aucun visage détecté dans la Photo 1")
            print("\n💡 Conseils:")
            print("   - Utilisez une photo avec un visage bien visible")
            print("   - Le visage doit être de face, pas de profil")
            print("   - Assurez-vous d'un bon éclairage")
            return
        
        if len(visages2) == 0:
            print("\n❌ Aucun visage détecté dans la Photo 2")
            print("\n💡 Conseils:")
            print("   - Utilisez une photo avec un visage bien visible")
            print("   - Le visage doit être de face, pas de profil")
            print("   - Assurez-vous d'un bon éclairage")
            return
        
        # Encoder les visages
        print("\n3️⃣  Encodage des caractéristiques faciales...")
        encoding1 = face_recognition.face_encodings(image1, visages1)[0]
        encoding2 = face_recognition.face_encodings(image2, visages2)[0]
        print("   ✅ Encodages générés (128 dimensions chacun)")
        
        # Comparer
        print("\n4️⃣  Comparaison des visages...")
        distance = face_recognition.face_distance([encoding1], encoding2)[0]
        correspondance = distance < 0.6
        confiance = (1 - distance) * 100
        
        # Afficher les résultats
        print("\n" + "="*60)
        print("📊 RÉSULTATS DE LA COMPARAISON")
        print("="*60)
        
        print(f"\n🎯 Distance faciale    : {distance:.4f}")
        print(f"🎯 Score de confiance  : {confiance:.2f}%")
        print(f"🎯 Seuil de référence  : 0.6000 (60%)")
        print(f"🎯 Correspondance      : {'✅ OUI' if correspondance else '❌ NON'}")
        
        # Interprétation
        print("\n" + "-"*60)
        print("💡 INTERPRÉTATION:")
        print("-"*60)
        
        if confiance >= 70:
            print("✅ FORTE CORRESPONDANCE")
            print("   → Très probablement la MÊME PERSONNE")
            print("   → Confiance élevée dans le résultat")
        elif confiance >= 50:
            print("⚠️  CORRESPONDANCE POSSIBLE")
            print("   → Ressemblance détectée, mais incertaine")
            print("   → Vérification manuelle recommandée")
        else:
            print("❌ PAS DE CORRESPONDANCE")
            print("   → Très probablement DEUX PERSONNES DIFFÉRENTES")
            print("   → Faible ressemblance faciale")
        
        # Barre de progression visuelle
        print("\n📊 Visualisation du score:")
        barre_longueur = 50
        rempli = int(confiance / 100 * barre_longueur)
        vide = barre_longueur - rempli
        barre = "█" * rempli + "░" * vide
        print(f"   0% [{barre}] 100%")
        print(f"       {' ' * (rempli - 5)}↑ {confiance:.1f}%")
        
        print("\n" + "="*60)
        print("✅ ANALYSE TERMINÉE")
        print("="*60)
        
    except Exception as e:
        print(f"\n❌ Erreur lors de l'analyse: {str(e)}")
        import traceback
        traceback.print_exc()


def main():
    """Fonction principale"""
    
    if len(sys.argv) == 1:
        # Mode aide
        print("\n" + "📖" * 30)
        print("GUIDE D'UTILISATION")
        print("📖" * 30)
        
        print("\n🎯 Comment utiliser ce script:")
        print("-" * 60)
        print("\npython comparer_deux_visages.py photo1.jpg photo2.jpg")
        
        print("\n📝 Exemples:")
        print("   python comparer_deux_visages.py selfie1.jpg selfie2.jpg")
        print("   python comparer_deux_visages.py jean.jpg marie.jpg")
        print("   python comparer_deux_visages.py avant.jpg apres.jpg")
        
        print("\n💡 Conseils pour de bons résultats:")
        print("   ✅ Photos avec visages bien visibles")
        print("   ✅ Visages de face (pas de profil)")
        print("   ✅ Bonne luminosité")
        print("   ✅ Résolution correcte (min 200x200 px)")
        
        print("\n❌ À éviter:")
        print("   • Photos floues")
        print("   • Mauvais éclairage")
        print("   • Visages partiellement cachés")
        print("   • Angles extrêmes")
        
        print("\n" + "="*60)
        
    elif len(sys.argv) == 3:
        # Comparer deux photos
        comparer_visages(sys.argv[1], sys.argv[2])
    
    else:
        print("\n❌ Erreur: Nombre d'arguments incorrect")
        print("\nUsage: python comparer_deux_visages.py photo1.jpg photo2.jpg")


if __name__ == "__main__":
    main()

