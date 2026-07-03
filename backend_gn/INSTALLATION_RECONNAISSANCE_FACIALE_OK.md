# ✅ Installation Reconnaissance Faciale - COMPLÉTÉE

## 📦 Packages Installés

### Environnement: `backend_gn\venv`
✅ **dlib-bin** version 20.0.0  
✅ **face_recognition** version 1.2.3  
✅ **face-recognition-models** version 0.3.0  
✅ **opencv-python** version 4.12.0  
✅ **Pillow** version 12.0.0  
✅ **Click** version 8.3.0  
✅ **numpy** version 2.2.6  

### Environnement: `D:\venv`
✅ **dlib-bin** version 20.0.0  
✅ **face_recognition** version 1.2.3  
✅ **face-recognition-models** version 0.3.0  
✅ **Pillow** version 12.0.0  
✅ **Click** version 8.3.0  
✅ **numpy** version 2.2.6  

---

## 🎯 Fichiers de Test Créés

### 1. `test_reconnaissance_faciale.py`
Script complet de test avec 5 tests différents :
- Test 1: Détection de visage
- Test 2: Encodage des caractéristiques faciales
- Test 3: Points de repère faciaux (landmarks)
- Test 4: Comparaison de deux visages
- Test 5: Dessiner des rectangles sur les visages

**Utilisation:**
```bash
python backend_gn\test_reconnaissance_faciale.py photo.jpg
python backend_gn\test_reconnaissance_faciale.py photo1.jpg photo2.jpg
```

### 2. `test_rapide_ia.py`
Test rapide pour vérifier que tout est installé correctement

**Utilisation:**
```bash
python test_rapide_ia.py
```

### 3. `exemple_simple_reconnaissance.py`
Exemple simple et didactique d'utilisation

**Utilisation:**
```bash
python exemple_simple_reconnaissance.py photo.jpg
python exemple_simple_reconnaissance.py photo1.jpg photo2.jpg
```

### 4. `GUIDE_TEST_RECONNAISSANCE_FACIALE.md`
Guide complet avec exemples et documentation

---

## 🚀 Comment Tester Maintenant

### Option 1: Test Rapide (Recommandé pour débuter)
```bash
cd "D:\Gendarmerie National\backend_gn"
.\venv\Scripts\Activate.ps1
python test_rapide_ia.py
```

### Option 2: Test avec Vos Photos
```bash
# 1. Activez l'environnement virtuel
.\venv\Scripts\Activate.ps1

# 2. Placez une photo avec un visage dans le dossier
# Par exemple: ma_photo.jpg

# 3. Testez
python exemple_simple_reconnaissance.py ma_photo.jpg
```

### Option 3: Test Complet
```bash
python backend_gn\test_reconnaissance_faciale.py ma_photo.jpg
```

### Option 4: Test Interactif Python
```python
# Lancez Python
python

# Dans Python:
import face_recognition

# Charger une image
image = face_recognition.load_image_file("ma_photo.jpg")

# Détecter les visages
visages = face_recognition.face_locations(image)
print(f"Visages détectés: {len(visages)}")

# Afficher les positions
for i, (top, right, bottom, left) in enumerate(visages, 1):
    print(f"Visage {i}: top={top}, right={right}, bottom={bottom}, left={left}")
```

---

## 📝 Exemple de Code Minimal

```python
import face_recognition

# Charger et analyser
image = face_recognition.load_image_file("photo.jpg")
visages = face_recognition.face_locations(image)
encodages = face_recognition.face_encodings(image, visages)

print(f"Trouvé {len(visages)} visage(s)")
```

---

## 🔗 Intégration avec Django

Votre projet contient déjà un service complet de reconnaissance faciale :

**Fichier:** `backend_gn/intelligence_artificielle/services/reconnaissance_faciale.py`

**Classe:** `ReconnaissanceFacialeService`

**Méthodes disponibles:**
- `analyser_visage(image_path, criminels_db)` - Analyse complète avec base de données
- `comparer_deux_visages(image1_path, image2_path)` - Comparaison directe
- `extraire_caracteristiques(image_path)` - Extraction de features

**Test avec Django:**
```python
python manage.py shell

from intelligence_artificielle.services.reconnaissance_faciale import ReconnaissanceFacialeService
from Criminel.models import CriminalFicheCriminelle

service = ReconnaissanceFacialeService()
criminels = CriminalFicheCriminelle.objects.all()

resultat = service.analyser_visage("photo.jpg", criminels)
print(resultat)
```

---

## 📊 API Endpoints Disponibles

### POST `/api/ia/reconnaissance/`
Analyser une photo pour identifier un criminel

**Paramètres:**
- `image`: Fichier image (multipart/form-data)
- `criminel_id`: (optionnel) ID du criminel pour comparaison ciblée

**Exemple avec curl:**
```bash
curl -X POST http://localhost:8000/api/ia/reconnaissance/ \
  -H "Authorization: Bearer <token>" \
  -F "image=@photo.jpg"
```

**Exemple avec Python:**
```python
import requests

url = "http://localhost:8000/api/ia/reconnaissance/"
headers = {"Authorization": "Bearer <token>"}
files = {"image": open("photo.jpg", "rb")}

response = requests.post(url, headers=headers, files=files)
print(response.json())
```

---

## 💡 Conseils pour de Bons Résultats

### Qualité des Photos
✅ Photos claires et bien éclairées  
✅ Visages de face (pas de profil)  
✅ Résolution minimale: 200x200 pixels  
✅ Format: JPG, PNG, WEBP  

### À Éviter
❌ Photos floues ou sombres  
❌ Visages partiellement cachés  
❌ Angles extrêmes  
❌ Résolution trop basse  

---

## 🔧 Commandes Utiles

### Vérifier l'installation
```bash
python -c "import dlib; import face_recognition; import cv2; print('✅ OK')"
```

### Vérifier les versions
```bash
python -c "import dlib; print('dlib:', dlib.__version__)"
python -c "import face_recognition; print('face_recognition:', face_recognition.__version__)"
python -c "import cv2; print('opencv:', cv2.__version__)"
```

### Réinstaller si problème
```bash
pip uninstall dlib dlib-bin face_recognition -y
pip install dlib-bin
pip install face_recognition --no-deps
pip install face-recognition-models Click Pillow opencv-python
```

---

## 📚 Documentation

- **face_recognition**: https://github.com/ageitgey/face_recognition
- **dlib**: http://dlib.net/
- **OpenCV**: https://opencv.org/

---

## ✅ Statut Final

🎉 **INSTALLATION COMPLÈTE ET FONCTIONNELLE**

Tous les packages nécessaires sont installés et testés. Vous pouvez maintenant :
1. ✅ Détecter des visages dans des images
2. ✅ Comparer des visages entre eux
3. ✅ Extraire des caractéristiques faciales
4. ✅ Utiliser le service Django de reconnaissance faciale
5. ✅ Tester via l'API REST

**Date d'installation:** 25 Octobre 2025  
**Environnements configurés:** `backend_gn\venv` + `D:\venv`  
**Version dlib:** 20.0.0 (précompilé pour Windows)  

