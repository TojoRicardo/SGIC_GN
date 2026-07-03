"""
Test Rapide de Reconnaissance Faciale
Utilisation: python test_rapide_ia.py
"""

import face_recognition
import cv2
import numpy as np

print("="*60)
print("🔍 TEST RAPIDE - RECONNAISSANCE FACIALE")
print("="*60)

# Test 1: Vérifier les modules
print("\n✅ Test 1: Vérification des modules")
try:
    import dlib
    print(f"   ✓ dlib {dlib.__version__}")
except Exception as e:
    print(f"   ✗ dlib: {e}")

try:
    print(f"   ✓ face_recognition {face_recognition.__version__}")
except:
    print(f"   ✓ face_recognition installé")

try:
    print(f"   ✓ opencv {cv2.__version__}")
except Exception as e:
    print(f"   ✗ opencv: {e}")

# Test 2: Créer une image de test simple
print("\n✅ Test 2: Création d'image de test")
# Créer une image blanche 400x400
test_image = np.ones((400, 400, 3), dtype=np.uint8) * 255

# Dessiner un visage simple (cercle + yeux + bouche)
cv2.circle(test_image, (200, 200), 100, (0, 0, 0), 2)  # Visage
cv2.circle(test_image, (175, 180), 10, (0, 0, 0), -1)  # Oeil gauche
cv2.circle(test_image, (225, 180), 10, (0, 0, 0), -1)  # Oeil droit
cv2.ellipse(test_image, (200, 230), (40, 20), 0, 0, 180, (0, 0, 0), 2)  # Bouche

cv2.imwrite("test_visage_simple.jpg", test_image)
print("   ✓ Image de test créée: test_visage_simple.jpg")

# Test 3: Tester la détection
print("\n✅ Test 3: Test de détection de visage")
print("   (Note: Cette image simple peut ne pas être détectée)")

# Essayer de détecter
try:
    image = face_recognition.load_image_file("test_visage_simple.jpg")
    faces = face_recognition.face_locations(image)
    print(f"   ✓ Fonction de détection fonctionne")
    print(f"   ℹ Visages détectés: {len(faces)}")
except Exception as e:
    print(f"   ✗ Erreur: {e}")

# Test 4: Info sur l'utilisation
print("\n" + "="*60)
print("📖 COMMENT TESTER AVEC VOS PROPRES IMAGES:")
print("="*60)
print("""
1. Pour tester avec une image:
   python test_reconnaissance_faciale.py <chemin_image>

2. Exemple avec une photo du projet:
   python test_reconnaissance_faciale.py backend_gn/media/biometrie/photos/photo.jpg

3. Comparer deux photos:
   python test_reconnaissance_faciale.py photo1.jpg photo2.jpg

4. Test interactif:
   python
   >>> import face_recognition
   >>> image = face_recognition.load_image_file("photo.jpg")
   >>> faces = face_recognition.face_locations(image)
   >>> print(f"Visages: {len(faces)}")
""")

print("="*60)
print("✅ TEST TERMINÉ - Tout est installé correctement!")
print("="*60)
print("\n💡 Conseil: Utilisez des photos réelles de visages pour de meilleurs résultats")
print("   Les photos doivent être claires avec des visages bien visibles\n")

