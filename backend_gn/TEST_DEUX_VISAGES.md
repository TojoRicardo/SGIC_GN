# 🔍 Test de Comparaison de Deux Visages

## 📸 Comment Tester la Comparaison de Visages

### Méthode 1 : Avec Vos Propres Photos

**Étape 1 : Préparez deux photos**
- Photo 1 : `photo1.jpg` (visage de face, bien éclairé)
- Photo 2 : `photo2.jpg` (même personne ou personne différente)

**Étape 2 : Placez les photos dans le dossier**
```bash
# Copiez vos photos dans le dossier backend_gn
# Exemple : C:\Users\...\photo1.jpg → D:\Gendarmerie National\backend_gn\photo1.jpg
```

**Étape 3 : Lancez le test**
```bash
cd "D:\Gendarmerie National\backend_gn"
.\venv\Scripts\Activate.ps1
python exemple_simple_reconnaissance.py photo1.jpg photo2.jpg
```

---

### Méthode 2 : Avec des Photos en Ligne

Téléchargez des photos de test depuis internet :

1. Cherchez "portrait photo" ou "face photo"
2. Téléchargez 2 photos
3. Sauvegardez-les comme `test_visage1.jpg` et `test_visage2.jpg`
4. Placez-les dans `D:\Gendarmerie National\backend_gn`
5. Testez :

```bash
python exemple_simple_reconnaissance.py test_visage1.jpg test_visage2.jpg
```

---

### Méthode 3 : Avec Photos de la Webcam

Si vous avez une webcam, vous pouvez prendre deux photos :

```python
import cv2

# Prenez la photo 1
cam = cv2.VideoCapture(0)
ret, frame = cam.read()
cv2.imwrite("ma_photo1.jpg", frame)
print("Photo 1 capturée ! Changez de personne...")
input("Appuyez sur Entrée pour la photo 2...")

# Prenez la photo 2
ret, frame = cam.read()
cv2.imwrite("ma_photo2.jpg", frame)
cam.release()
print("Photo 2 capturée !")

# Testez
import face_recognition
image1 = face_recognition.load_image_file("ma_photo1.jpg")
image2 = face_recognition.load_image_file("ma_photo2.jpg")
encodings1 = face_recognition.face_encodings(image1)
encodings2 = face_recognition.face_encodings(image2)

if encodings1 and encodings2:
    distance = face_recognition.face_distance([encodings1[0]], encodings2[0])[0]
    confiance = (1 - distance) * 100
    print(f"Score de confiance : {confiance:.2f}%")
    print(f"Même personne : {'OUI' if confiance > 60 else 'NON'}")
```

---

## 🧪 Exemple de Test Complet

### Script de Test Interactif

```python
"""
test_comparaison_interactive.py
"""
import face_recognition
import sys

def comparer(photo1, photo2):
    print("\n" + "="*60)
    print("🔍 COMPARAISON DE DEUX VISAGES")
    print("="*60)
    
    # Charger les images
    print(f"\n📸 Photo 1: {photo1}")
    print(f"📸 Photo 2: {photo2}")
    
    image1 = face_recognition.load_image_file(photo1)
    image2 = face_recognition.load_image_file(photo2)
    
    # Détecter les visages
    print("\n🔍 Détection des visages...")
    visages1 = face_recognition.face_locations(image1)
    visages2 = face_recognition.face_locations(image2)
    
    print(f"   Photo 1: {len(visages1)} visage(s) détecté(s)")
    print(f"   Photo 2: {len(visages2)} visage(s) détecté(s)")
    
    if not visages1 or not visages2:
        print("\n❌ Aucun visage détecté dans une ou les deux images")
        print("\n💡 Conseils:")
        print("   - Utilisez des photos avec des visages bien visibles")
        print("   - Assurez-vous que le visage est de face")
        print("   - Vérifiez l'éclairage de la photo")
        return
    
    # Encoder
    print("\n🧬 Encodage des caractéristiques faciales...")
    encoding1 = face_recognition.face_encodings(image1, visages1)[0]
    encoding2 = face_recognition.face_encodings(image2, visages2)[0]
    
    # Comparer
    print("\n⚖️  Comparaison en cours...")
    distance = face_recognition.face_distance([encoding1], encoding2)[0]
    confiance = (1 - distance) * 100
    
    # Résultats
    print("\n" + "="*60)
    print("📊 RÉSULTATS DE LA COMPARAISON")
    print("="*60)
    print(f"\n🎯 Distance faciale: {distance:.4f}")
    print(f"🎯 Score de confiance: {confiance:.2f}%")
    print(f"🎯 Seuil standard: 0.6 (60%)")
    
    if confiance >= 70:
        print(f"\n✅ CORRESPONDANCE FORTE")
        print(f"   → Très probablement la même personne")
    elif confiance >= 50:
        print(f"\n⚠️  CORRESPONDANCE POSSIBLE")
        print(f"   → Ressemblance, mais incertaine")
    else:
        print(f"\n❌ PAS DE CORRESPONDANCE")
        print(f"   → Probablement deux personnes différentes")
    
    print("\n" + "="*60)

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python test_comparaison_interactive.py photo1.jpg photo2.jpg")
    else:
        comparer(sys.argv[1], sys.argv[2])
```

---

## 📋 Critères pour de Bonnes Photos

### ✅ Photos Idéales
- 👤 Visage de face (pas de profil)
- 💡 Bonne luminosité
- 📐 Résolution minimum 200x200 pixels
- 🎯 Visage bien centré
- 👁️ Yeux visibles et ouverts
- 😐 Visage sans obstruction (pas de lunettes de soleil, masque, etc.)

### ❌ Photos à Éviter
- 📸 Photos floues
- 🌑 Photos trop sombres
- 👤 Profil ou angle extrême
- 🎭 Visage partiellement caché
- 👥 Plusieurs visages (pour comparaison 1-à-1)
- 📏 Résolution trop basse

---

## 🎯 Interprétation des Résultats

### Score de Confiance

| Score | Signification | Action |
|-------|---------------|--------|
| **90-100%** | Quasi-certitude | Même personne ✅ |
| **70-90%** | Forte probabilité | Très probablement la même personne ✅ |
| **50-70%** | Ressemblance | Vérification manuelle recommandée ⚠️ |
| **30-50%** | Faible ressemblance | Probablement personnes différentes ❌ |
| **0-30%** | Aucune ressemblance | Personnes différentes ❌ |

### Distance Faciale

| Distance | Interprétation |
|----------|----------------|
| **0.0 - 0.4** | Très forte ressemblance |
| **0.4 - 0.6** | Ressemblance possible (seuil par défaut) |
| **0.6 - 1.0** | Personnes différentes |

---

## 💻 Commandes Rapides

### Test Simple
```bash
python exemple_simple_reconnaissance.py photo1.jpg photo2.jpg
```

### Test Complet
```bash
python backend_gn\test_reconnaissance_faciale.py photo1.jpg photo2.jpg
```

### Test Interactif Python
```python
python
>>> import face_recognition
>>> img1 = face_recognition.load_image_file("photo1.jpg")
>>> img2 = face_recognition.load_image_file("photo2.jpg")
>>> enc1 = face_recognition.face_encodings(img1)[0]
>>> enc2 = face_recognition.face_encodings(img2)[0]
>>> distance = face_recognition.face_distance([enc1], enc2)[0]
>>> print(f"Confiance: {(1-distance)*100:.2f}%")
```

---

## 🔧 Dépannage

### Problème : "Aucun visage détecté"
**Solutions :**
1. Vérifiez que les photos contiennent bien des visages
2. Essayez avec le modèle CNN (plus précis) :
   ```python
   face_locations = face_recognition.face_locations(image, model="cnn")
   ```
3. Redimensionnez la photo si elle est trop grande ou trop petite

### Problème : Score de confiance étrange
**Causes possibles :**
- Photos de qualité différente
- Angles différents
- Éclairage très différent
- Expression faciale extrême

---

## 📚 Exemples Réels

### Exemple 1 : Même Personne
```
Photo 1: portrait_jean.jpg
Photo 2: selfie_jean.jpg
Résultat: 85% de confiance → ✅ Même personne
```

### Exemple 2 : Personnes Différentes
```
Photo 1: marie.jpg
Photo 2: sophie.jpg
Résultat: 25% de confiance → ❌ Personnes différentes
```

### Exemple 3 : Jumeaux
```
Photo 1: jumeau1.jpg
Photo 2: jumeau2.jpg
Résultat: 65% de confiance → ⚠️ Vérification manuelle
```

---

## ✅ Checklist de Test

Avant de tester, vérifiez :
- [ ] Environnement virtuel activé
- [ ] Packages installés (`python backend_gn\verifier_packages_ia.py`)
- [ ] Deux photos avec visages disponibles
- [ ] Photos de bonne qualité
- [ ] Photos au format JPG, PNG ou WEBP

---

**Prêt à tester ? Utilisez vos propres photos pour de meilleurs résultats !** 📸

