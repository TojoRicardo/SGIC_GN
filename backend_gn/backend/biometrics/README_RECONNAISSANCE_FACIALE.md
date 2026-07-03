# 📸 Système de Reconnaissance Faciale - SGIC

## 🎯 Vue d'ensemble

Le système de reconnaissance faciale du SGIC utilise **DeepFace** avec le modèle **VGG-Face** pour l'identification automatique de criminels à partir de photos.

### Fonctionnalités principales

✅ **Encodage automatique** des photos lors de l'upload  
✅ **Reconnaissance faciale** en temps réel  
✅ **Analyse faciale** (âge, genre, émotion)  
✅ **Détection de landmarks** faciaux  
✅ **Score de confiance** pour chaque correspondance  
✅ **Validation manuelle** des correspondances  

---

## 📦 Installation

### 1. Installer les dépendances

```bash
cd "D:\Gendarmerie National\backend_gn\backend"
pip install -r requirements.txt
```

Les dépendances IA incluent:
- `deepface==0.0.90` - Framework de reconnaissance faciale
- `opencv-python==4.9.0.80` - Traitement d'images
- `tensorflow==2.15.0` - Backend pour les modèles deep learning
- `numpy==1.26.2` - Calculs numériques
- `pandas==2.1.4` - Manipulation de données

### 2. Téléchargement des modèles

Au premier lancement, DeepFace téléchargera automatiquement les modèles pré-entraînés (~500MB).

Les modèles sont stockés dans: `~/.deepface/weights/`

---

## 🚀 Utilisation

### 1. Via l'interface Admin Django

#### Ajouter une photo criminelle

1. Accédez à l'admin: `http://127.0.0.1:8000/admin/`
2. Allez dans **Biometrics > Photos Criminelles**
3. Cliquez sur **Ajouter Photo Criminelle**
4. Remplissez les champs:
   - Criminel
   - Type de photo (FACE recommandé)
   - Image
5. Cliquez sur **Enregistrer**

⚡ **L'encodage facial se fait automatiquement** lors de la sauvegarde !

#### Lancer une reconnaissance faciale

1. Allez dans **Biometrics > Reconnaissances Faciales**
2. Cliquez sur **Ajouter Reconnaissance Faciale**
3. Uploadez la photo à rechercher
4. (Optionnel) Associez à une enquête
5. Cliquez sur **Enregistrer**

Les correspondances apparaissent automatiquement en bas de page !

---

### 2. Via l'API REST

#### Endpoints disponibles

```
GET    /api/biometrics/photos/                    # Liste des photos
POST   /api/biometrics/photos/                    # Créer une photo (encodage auto)
POST   /api/biometrics/photos/{id}/encoder/      # Encoder manuellement
GET    /api/biometrics/photos/{id}/analyser/     # Analyser attributs faciaux
POST   /api/biometrics/photos/encoder_batch/     # Encodage en masse

GET    /api/biometrics/reconnaissances/          # Liste des reconnaissances
POST   /api/biometrics/reconnaissances/          # Créer reconnaissance (auto)
POST   /api/biometrics/reconnaissances/{id}/rechercher/  # Relancer recherche

GET    /api/biometrics/correspondances/          # Liste des correspondances
POST   /api/biometrics/correspondances/{id}/valider/     # Valider une correspondance
```

#### Exemple: Créer une photo et l'encoder

```python
import requests

url = "http://127.0.0.1:8000/api/biometrics/photos/"
headers = {
    "Authorization": "Bearer YOUR_JWT_TOKEN"
}

files = {
    'image': open('suspect.jpg', 'rb')
}
data = {
    'criminel': 1,
    'type_photo': 'FACE'
}

response = requests.post(url, headers=headers, files=files, data=data)
print(response.json())
# L'encodage facial est fait automatiquement
```

#### Exemple: Lancer une reconnaissance faciale

```python
import requests

url = "http://127.0.0.1:8000/api/biometrics/reconnaissances/"
headers = {
    "Authorization": "Bearer YOUR_JWT_TOKEN"
}

files = {
    'photo_recherchee': open('inconnu.jpg', 'rb')
}
data = {
    'confidence_threshold': 0.6,  # 60% de confiance minimum
    'max_results': 10,
    'notes': 'Suspect du vol du 15/10/2025'
}

response = requests.post(url, headers=headers, files=files, data=data)
result = response.json()

print(f"Correspondances trouvées: {result['correspondances_count']}")
for corr in result['correspondances']:
    print(f"- {corr['criminel']['nom']}: {corr['score_confiance']:.2%}")
```

---

### 3. Via les commandes Django

#### Encoder en masse les photos

```bash
cd "D:\Gendarmerie National\backend_gn\backend"

# Encoder uniquement les photos sans encodage
python manage.py encode_photos

# Réencoder toutes les photos
python manage.py encode_photos --all

# Encoder seulement les photos de type FACE
python manage.py encode_photos --type FACE

# Limiter à 50 photos
python manage.py encode_photos --limit 50
```

#### Tester la reconnaissance

```bash
# Test basique
python manage.py test_facial_recognition "C:\path\to\suspect.jpg"

# Avec paramètres personnalisés
python manage.py test_facial_recognition "C:\path\to\suspect.jpg" --confidence 0.7 --max-results 5

# Associer à une enquête
python manage.py test_facial_recognition "C:\path\to\suspect.jpg" --enquete-id 42
```

---

## 🔧 Configuration avancée

### Changer le modèle de reconnaissance

Dans `biometrics/services.py`, ligne 19:

```python
self.face_ai = FaceRecognitionAI(
    model_name="VGG-Face",  # Options: VGG-Face, Facenet, OpenFace, DeepFace, DeepID, ArcFace
    detector_backend="opencv"  # Options: opencv, ssd, dlib, mtcnn, retinaface
)
```

### Modèles disponibles

| Modèle | Précision | Vitesse | Taille |
|--------|-----------|---------|--------|
| **VGG-Face** (défaut) | ⭐⭐⭐⭐ | ⭐⭐⭐ | ~500 MB |
| **Facenet** | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐ | ~100 MB |
| **ArcFace** | ⭐⭐⭐⭐⭐ | ⭐⭐⭐⭐ | ~150 MB |
| **OpenFace** | ⭐⭐⭐ | ⭐⭐⭐⭐⭐ | ~30 MB |
| **DeepID** | ⭐⭐⭐⭐ | ⭐⭐⭐ | ~200 MB |

### Détecteurs disponibles

| Détecteur | Précision | Vitesse |
|-----------|-----------|---------|
| **opencv** (défaut) | ⭐⭐⭐ | ⭐⭐⭐⭐⭐ |
| **mtcnn** | ⭐⭐⭐⭐⭐ | ⭐⭐⭐ |
| **retinaface** | ⭐⭐⭐⭐⭐ | ⭐⭐ |
| **ssd** | ⭐⭐⭐⭐ | ⭐⭐⭐⭐ |
| **dlib** | ⭐⭐⭐⭐ | ⭐⭐⭐ |

---

## 📊 Comprendre les scores

### Score de confiance

Le **score de confiance** varie de 0 à 1 (0% à 100%):

- **0.9 - 1.0** (90-100%) : Correspondance excellente ✅
- **0.7 - 0.9** (70-90%) : Correspondance très probable ✅
- **0.6 - 0.7** (60-70%) : Correspondance possible ⚠️
- **0.4 - 0.6** (40-60%) : Correspondance douteuse ⚠️
- **0.0 - 0.4** (0-40%) : Pas de correspondance ❌

### Distance euclidienne

La **distance euclidienne** mesure la différence entre deux encodages:

- **0.0 - 0.4** : Même personne (haute confiance)
- **0.4 - 0.6** : Probablement la même personne
- **0.6 - 1.0** : Probablement pas la même personne
- **> 1.0** : Personnes différentes

---

## 🎨 Architecture du système

```
┌─────────────────────┐
│   Photo uploadée    │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│  Signal post_save   │ (auto_encode_photo)
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│ FaceRecognitionAI   │ (DeepFace)
│  - extract_encoding │
│  - detect_faces     │
│  - get_landmarks    │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│ Encodage stocké en  │
│  base de données    │ (JSON)
└─────────────────────┘
```

### Workflow de reconnaissance

```
┌─────────────────────┐
│ Photo recherchée    │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│ Extraction features │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│ Comparaison avec    │
│ toutes les photos   │ (distance euclidienne)
│ de la base          │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│ Filtrage par seuil  │ (confidence_threshold)
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│ Tri par score       │
│ Top N résultats     │
└──────────┬──────────┘
           │
           ▼
┌─────────────────────┐
│ Correspondances     │
│ enregistrées        │
└─────────────────────┘
```

---

## 🐛 Dépannage

### Problème: "DeepFace n'est pas installé"

**Solution:**
```bash
pip install deepface opencv-python tensorflow
```

### Problème: "Aucun visage détecté"

**Causes possibles:**
- Photo de mauvaise qualité
- Visage trop petit
- Angle inhabituel
- Mauvais éclairage

**Solutions:**
- Utilisez des photos de face (type FACE)
- Résolution minimum: 224x224 pixels
- Éclairage uniforme
- Essayez un autre détecteur (mtcnn au lieu de opencv)

### Problème: Reconnaissance trop lente

**Solutions:**
- Utilisez le modèle `OpenFace` (plus rapide)
- Utilisez le détecteur `opencv` (le plus rapide)
- Réduisez le nombre de photos dans la base
- Utilisez Celery pour traiter en arrière-plan

### Problème: Trop de faux positifs

**Solutions:**
- Augmentez le `confidence_threshold` (par ex: 0.7 ou 0.8)
- Utilisez un modèle plus précis (`ArcFace`, `Facenet`)
- Assurez-vous que les photos de référence sont de bonne qualité

---

## 📈 Performances

### Temps moyens (sur CPU standard)

- **Encodage d'une photo**: 2-5 secondes
- **Comparaison avec 100 photos**: 0.5-1 seconde
- **Comparaison avec 1000 photos**: 3-8 secondes
- **Encodage en masse (100 photos)**: 5-10 minutes

### Optimisations possibles

1. **Utiliser un GPU** (TensorFlow avec CUDA)
2. **Traitement asynchrone** avec Celery
3. **Indexation vectorielle** (FAISS, Annoy)
4. **Cache des encodages** en mémoire (Redis)

---

## 🔒 Sécurité et confidentialité

⚠️ **Important:**

- Les encodages faciaux sont des **données biométriques sensibles**
- Respectez la réglementation RGPD/CNIL
- Limitez l'accès aux API avec des permissions appropriées
- Journalisez toutes les recherches (audit trail)
- Chiffrez les encodages en base de données si nécessaire

---

## 📚 Ressources

- **DeepFace**: https://github.com/serengil/deepface
- **TensorFlow**: https://www.tensorflow.org/
- **OpenCV**: https://opencv.org/

---

## 🎓 Prochaines étapes

### Améliorations possibles

1. **Traitement vidéo** - Reconnaissance faciale sur flux vidéo
2. **Détection de vivacité** - Anti-spoofing
3. **Reconnaissance multi-visages** - Plusieurs personnes par image
4. **API de matching 1:1** - Vérification d'identité
5. **Dashboard de statistiques** - Taux de succès, temps de réponse
6. **Intégration avec caméras** - Surveillance en temps réel

---

## 📞 Support

Pour toute question ou problème:
- Consultez les logs: `logs/biometrics.log`
- Activez le mode DEBUG dans Django
- Consultez la documentation DeepFace

---

**Version:** 1.0.0  
**Date:** Octobre 2025  
**Auteur:** Système SGIC - Gendarmerie Nationale

