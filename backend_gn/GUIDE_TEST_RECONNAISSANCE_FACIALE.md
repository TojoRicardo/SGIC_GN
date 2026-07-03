# 🔍 Guide de Test - Reconnaissance Faciale

## ✅ Installation Complète

### Environnement Backend (`backend_gn\venv`)
```bash
cd "D:\Gendarmerie National\backend_gn"
.\venv\Scripts\Activate.ps1
pip install dlib-bin face_recognition face-recognition-models opencv-python
```

### Vérification de l'installation
```bash
python -c "import dlib; import face_recognition; import cv2; print('✅ OK')"
```

---

## 🧪 Tests Disponibles

### 1. Test Simple avec Script de Test

Le script `test_reconnaissance_faciale.py` permet de tester rapidement la reconnaissance faciale.

#### Test avec une image :
```bash
cd "D:\Gendarmerie National\backend_gn"
.\venv\Scripts\Activate.ps1
python backend_gn\test_reconnaissance_faciale.py chemin\vers\photo.jpg
```

#### Comparaison de deux images :
```bash
python backend_gn\test_reconnaissance_faciale.py photo1.jpg photo2.jpg
```

---

### 2. Test avec des Photos du Projet

```bash
# Lister les photos disponibles
Get-ChildItem -Path "backend_gn\media\biometrie\photos" -Filter "*.jpg"

# Tester avec une photo
python backend_gn\test_reconnaissance_faciale.py backend_gn\media\biometrie\photos\<nom_photo>.jpg
```

---

### 3. Test Interactif Python

Lancez Python en mode interactif :

```bash
python
```

Puis testez :

```python
import face_recognition
import cv2

# Charger une image
image = face_recognition.load_image_file("backend_gn/media/biometrie/photos/4k.jpg")

# Détecter les visages
face_locations = face_recognition.face_locations(image)
print(f"Visages détectés: {len(face_locations)}")

# Si des visages sont détectés
if face_locations:
    print("Positions:", face_locations)
    
    # Encoder les visages
    encodings = face_recognition.face_encodings(image, face_locations)
    print(f"Encodages générés: {len(encodings)}")
```

---

### 4. Test avec le Service Django

Si vous voulez tester avec la base de données Django :

```python
# Dans manage.py shell
python manage.py shell

# Puis :
from intelligence_artificielle.services.reconnaissance_faciale import ReconnaissanceFacialeService
from Criminel.models import CriminalFicheCriminelle

# Créer le service
service = ReconnaissanceFacialeService()

# Obtenir tous les criminels
criminels = CriminalFicheCriminelle.objects.all()

# Analyser une image
resultat = service.analyser_visage(
    image_path="backend_gn/media/biometrie/photos/photo.jpg",
    criminels_db=criminels
)

print(resultat)
```

---

## 📝 Exemples de Code

### Détection Simple
```python
import face_recognition

# Charger image
image = face_recognition.load_image_file("photo.jpg")

# Détecter visages
faces = face_recognition.face_locations(image)
print(f"{len(faces)} visage(s) détecté(s)")
```

### Comparaison de Deux Visages
```python
import face_recognition

# Charger les images
image1 = face_recognition.load_image_file("personne1.jpg")
image2 = face_recognition.load_image_file("personne2.jpg")

# Encoder
encoding1 = face_recognition.face_encodings(image1)[0]
encoding2 = face_recognition.face_encodings(image2)[0]

# Comparer
results = face_recognition.compare_faces([encoding1], encoding2)
distance = face_recognition.face_distance([encoding1], encoding2)

print(f"Correspondance: {results[0]}")
print(f"Distance: {distance[0]:.4f}")
print(f"Confiance: {(1-distance[0])*100:.2f}%")
```

### Dessiner des Rectangles
```python
import face_recognition
import cv2

# Charger et détecter
image = face_recognition.load_image_file("photo.jpg")
faces = face_recognition.face_locations(image)

# Convertir pour OpenCV
image_cv = cv2.cvtColor(image, cv2.COLOR_RGB2BGR)

# Dessiner rectangles
for (top, right, bottom, left) in faces:
    cv2.rectangle(image_cv, (left, top), (right, bottom), (0, 255, 0), 2)

# Sauvegarder
cv2.imwrite("resultat.jpg", image_cv)
```

---

## 🎯 Test avec des Vraies Photos

Pour tester avec de vraies photos de visages :

1. **Téléchargez des photos de test** :
   - Photos d'identité
   - Photos de personnes distinctes
   - Format : JPG, PNG, WEBP

2. **Placez-les dans un dossier** :
   ```
   backend_gn/test_images/
   ```

3. **Testez** :
   ```bash
   python backend_gn\test_reconnaissance_faciale.py backend_gn\test_images\photo1.jpg
   ```

---

## 🔧 Résolution de Problèmes

### Erreur : "No module named 'face_recognition'"
```bash
pip install face_recognition --no-deps
pip install face-recognition-models Click Pillow
```

### Erreur : "No module named 'dlib'"
```bash
pip install dlib-bin
```

### Erreur : "No module named 'cv2'"
```bash
pip install opencv-python
```

### Aucun visage détecté
- Vérifiez que l'image contient bien un visage
- Essayez avec `model="cnn"` au lieu de `model="hog"`
- Assurez-vous que le visage est clairement visible

---

## 📊 Comprendre les Résultats

### Distance Faciale
- **0.0 - 0.4** : Très forte ressemblance (même personne)
- **0.4 - 0.6** : Ressemblance possible (seuil par défaut : 0.6)
- **0.6 - 1.0** : Personnes différentes

### Score de Confiance
- **90-100%** : Quasi certitude
- **70-90%** : Forte probabilité
- **50-70%** : Ressemblance possible
- **< 50%** : Personnes différentes

---

## 🚀 API Django - Endpoints de Test

### Test via API REST

```bash
# 1. Démarrer le serveur Django
python manage.py runserver

# 2. Tester avec curl ou Postman
curl -X POST http://localhost:8000/api/ia/reconnaissance/ \
  -H "Authorization: Bearer <votre_token>" \
  -F "image=@photo.jpg"
```

### Avec Python requests
```python
import requests

url = "http://localhost:8000/api/ia/reconnaissance/"
headers = {"Authorization": "Bearer <votre_token>"}
files = {"image": open("photo.jpg", "rb")}

response = requests.post(url, headers=headers, files=files)
print(response.json())
```

---

## ✅ Checklist de Test

- [ ] dlib installé et fonctionnel
- [ ] face_recognition installé
- [ ] OpenCV installé
- [ ] Test de détection simple réussi
- [ ] Test de comparaison réussi
- [ ] Test de dessin de rectangles réussi
- [ ] Test avec photos du projet
- [ ] Test via API Django

---

## 📞 Support

Si vous rencontrez des problèmes :
1. Vérifiez les versions des packages
2. Assurez-vous que l'environnement virtuel est activé
3. Testez avec des photos simples et claires
4. Consultez les logs d'erreur détaillés

---

## 🎓 Pour Aller Plus Loin

- Documentation face_recognition : https://github.com/ageitgey/face_recognition
- Documentation dlib : http://dlib.net/
- Tutoriel OpenCV : https://opencv.org/

