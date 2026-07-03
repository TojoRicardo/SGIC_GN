"""
Exemple Simple d'Utilisation de la Reconnaissance Faciale
"""

import face_recognition
import sys

def detecter_visages(chemin_image):
    """
    Fonction simple pour détecter des visages dans une image
    """
    print(f"\n📸 Analyse de: {chemin_image}")
    print("-" * 60)
    
    try:
        # 1. Charger l'image
        print("1️⃣  Chargement de l'image...")
        image = face_recognition.load_image_file(chemin_image)
        print(f"   ✅ Image chargée: {image.shape[1]}x{image.shape[0]} pixels")
        
        # 2. Détecter les visages
        print("\n2️⃣  Détection des visages...")
        visages = face_recognition.face_locations(image)
        print(f"   ✅ {len(visages)} visage(s) détecté(s)")
        
        # 3. Afficher les positions
        if visages:
            print("\n3️⃣  Positions des visages:")
            for i, (top, right, bottom, left) in enumerate(visages, 1):
                largeur = right - left
                hauteur = bottom - top
                print(f"   Visage {i}:")
                print(f"      - Position: (x:{left}, y:{top})")
                print(f"      - Dimensions: {largeur}x{hauteur} pixels")
        
        # 4. Extraire les caractéristiques
        if visages:
            print("\n4️⃣  Extraction des caractéristiques faciales...")
            encodages = face_recognition.face_encodings(image, visages)
            print(f"   ✅ {len(encodages)} encodage(s) facial(ux) généré(s)")
            print(f"   ℹ️  Chaque encodage = vecteur de 128 dimensions")
        
        print("\n" + "=" * 60)
        print("✅ ANALYSE TERMINÉE")
        print("=" * 60)
        
        return visages, encodages if visages else []
        
    except FileNotFoundError:
        print(f"   ❌ Erreur: Fichier non trouvé")
        return [], []
    except Exception as e:
        print(f"   ❌ Erreur: {str(e)}")
        return [], []


def comparer_visages(image1, image2):
    """
    Compare deux images de visages
    """
    print(f"\n🔍 Comparaison de deux visages")
    print("-" * 60)
    
    try:
        # Charger les images
        print("1️⃣  Chargement des images...")
        img1 = face_recognition.load_image_file(image1)
        img2 = face_recognition.load_image_file(image2)
        print("   ✅ Images chargées")
        
        # Encoder les visages
        print("\n2️⃣  Encodage des visages...")
        encoding1 = face_recognition.face_encodings(img1)
        encoding2 = face_recognition.face_encodings(img2)
        
        if not encoding1 or not encoding2:
            print("   ❌ Aucun visage détecté dans une ou les deux images")
            return
        
        print("   ✅ Visages encodés")
        
        # Comparer
        print("\n3️⃣  Comparaison...")
        distance = face_recognition.face_distance([encoding1[0]], encoding2[0])[0]
        correspondance = distance < 0.6  # Seuil par défaut
        confiance = (1 - distance) * 100
        
        print(f"\n   📊 RÉSULTATS:")
        print(f"   - Distance faciale: {distance:.4f}")
        print(f"   - Score de confiance: {confiance:.2f}%")
        print(f"   - Correspondance: {'✅ OUI' if correspondance else '❌ NON'}")
        
        if confiance >= 70:
            print(f"\n   💡 Interprétation: Forte probabilité que ce soit la même personne")
        elif confiance >= 50:
            print(f"\n   💡 Interprétation: Ressemblance possible, mais incertaine")
        else:
            print(f"\n   💡 Interprétation: Probablement deux personnes différentes")
        
        print("\n" + "=" * 60)
        
    except Exception as e:
        print(f"   ❌ Erreur: {str(e)}")


# ============ PROGRAMME PRINCIPAL ============

if __name__ == "__main__":
    print("\n" + "🎯" * 30)
    print("EXEMPLE SIMPLE - RECONNAISSANCE FACIALE")
    print("🎯" * 30)
    
    if len(sys.argv) == 1:
        # Mode démo
        print("\n📚 MODE DÉMO - Utilisation:")
        print("-" * 60)
        print("\n1️⃣  Détecter des visages dans une image:")
        print("   python exemple_simple_reconnaissance.py photo.jpg")
        print("\n2️⃣  Comparer deux images:")
        print("   python exemple_simple_reconnaissance.py photo1.jpg photo2.jpg")
        print("\n3️⃣  Exemples avec photos du projet:")
        print("   python exemple_simple_reconnaissance.py backend_gn/media/biometrie/photos/photo.jpg")
        print("\n" + "=" * 60)
        
    elif len(sys.argv) == 2:
        # Détection simple
        detecter_visages(sys.argv[1])
        
    elif len(sys.argv) == 3:
        # Comparaison
        comparer_visages(sys.argv[1], sys.argv[2])
    
    else:
        print("\n❌ Trop d'arguments")
        print("Usage: python exemple_simple_reconnaissance.py [image1] [image2]")

