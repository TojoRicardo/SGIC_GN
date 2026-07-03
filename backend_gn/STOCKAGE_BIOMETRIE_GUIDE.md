# 📸 Guide Complet : Stockage Biométrique Corrigé

**Date** : 25 Octobre 2025  
**Statut** : ✅ **CORRECTIONS APPLIQUÉES**

---

## 🔧 CORRECTIONS APPLIQUÉES

### 1. **Correction du nom du champ** ✅
```python
# ❌ AVANT (INCORRECT)
known_image = face_recognition.load_image_file(photo.photo.path)

# ✅ APRÈS (CORRECT)
known_image = face_recognition.load_image_file(photo.image.path)
```

### 2. **Extraction automatique des encodages** ✅
- ✅ Signal `post_save` sur `BiometriePhoto`
- ✅ Extraction automatique lors de l'upload
- ✅ Sauvegarde dans `encodage_facial` (JSON)
- ✅ Calcul automatique de la qualité

### 3. **Commande de pré-calcul** ✅
- ✅ `python manage.py calculer_encodages`
- ✅ Traite les photos existantes
- ✅ Mode `--force` pour recalculer

---

## 📊 STRUCTURE DU MODÈLE

### BiometriePhoto

```python
class BiometriePhoto(models.Model):
    criminel = ForeignKey(CriminalFicheCriminelle)  # Lien vers le criminel
    image = ImageField(upload_to='biometrie/photos/')  # ⚠️ CHAMP 'image', pas 'photo'
    type_photo = CharField(choices=['face', 'profil_gauche', ...])
    qualite = IntegerField(0-100)  # Score de qualité
    encodage_facial = TextField()  # JSON avec l'encodage
    taille_fichier = IntegerField()  # Taille en bytes
    date_capture = DateTimeField(auto_now_add=True)
    capture_par = ForeignKey(User)
    est_principale = BooleanField(default=False)
    est_active = BooleanField(default=True)
```

### Format de `encodage_facial` (JSON)

```json
{
  "encoding": [0.123, -0.456, ...],  // 128 dimensions
  "dimensions": 128,
  "location": [top, right, bottom, left],
  "algorithm": "face_recognition",
  "model": "hog"
}
```

---

## 🚀 UTILISATION

### **Méthode 1 : Upload via Admin (Automatique)**

1. Aller sur : `http://localhost:8000/admin/Biometrie/biometriephoto/add/`

2. Remplir :
   - **Criminel** : Choisir dans la liste
   - **Image** : Upload photo JPG/PNG
   - **Type de photo** : `face` (recommandé pour reconnaissance)
   - Cliquer **"Enregistrer"**

3. **✨ Automatique** :
   - ✅ Encodage facial extrait
   - ✅ Qualité calculée
   - ✅ Prêt pour reconnaissance

### **Méthode 2 : Upload programmatique**

```python
from Biometrie.models import BiometriePhoto
from Criminel.models import CriminalFicheCriminelle
from django.core.files import File

# Récupérer le criminel
criminel = CriminalFicheCriminelle.objects.get(id=1)

# Créer la photo
with open('photo.jpg', 'rb') as f:
    photo = BiometriePhoto.objects.create(
        criminel=criminel,
        image=File(f, name='photo.jpg'),
        type_photo='face',
        capture_par=request.user
    )

# ✨ L'encodage est extrait automatiquement par le signal
print(f"Qualité: {photo.qualite}")
print(f"Encodage: {photo.encodage_facial[:100]}...")
```

### **Méthode 3 : Calculer encodages existants**

```bash
# Pour toutes les photos sans encodage
python manage.py calculer_encodages

# Forcer le recalcul
python manage.py calculer_encodages --force

# Une photo spécifique
python manage.py calculer_encodages --photo-id 123
```

---

## 🔍 UTILISATION DANS LA RECONNAISSANCE

### Dans `views.py` (déjà corrigé)

```python
# Récupérer les photos du criminel
photos = BiometriePhoto.objects.filter(
    criminel=criminel,
    type_photo='face',
    est_active=True
)

for photo in photos:
    # ✅ CORRECT : photo.image.path
    known_image = face_recognition.load_image_file(photo.image.path)
    known_encodings = face_recognition.face_encodings(known_image)
    
    # Ou utiliser l'encodage pré-calculé (plus rapide)
    if photo.encodage_facial:
        import json
        data = json.loads(photo.encodage_facial)
        known_encoding = np.array(data['encoding'])
```

### Version Optimisée (Utiliser encodages pré-calculés)

```python
# Plus rapide car pas besoin de charger l'image
photos = BiometriePhoto.objects.filter(
    criminel=criminel,
    encodage_facial__isnull=False,  # Seulement avec encodage
    est_active=True
)

for photo in photos:
    # Charger l'encodage depuis JSON
    data = json.loads(photo.encodage_facial)
    known_encoding = np.array(data['encoding'])
    
    # Comparer avec probe
    distance = face_recognition.face_distance([known_encoding], probe_encoding)[0]
```

---

## 📁 STRUCTURE DES FICHIERS

```
media/
└── biometrie/
    └── photos/
        ├── photo_1.jpg
        ├── photo_2.jpg
        └── ...

backend_gn/
└── Biometrie/
    ├── models.py           # Modèle BiometriePhoto
    ├── signals.py          # ✅ NOUVEAU - Extraction auto
    ├── apps.py             # ✅ MODIFIÉ - Import signals
    └── management/
        └── commands/
            └── calculer_encodages.py  # ✅ NOUVEAU
```

---

## ⚙️ CONFIGURATION

### Dans `settings.py`

```python
# Chemin de stockage
MEDIA_ROOT = os.path.join(BASE_DIR, 'media')
MEDIA_URL = '/media/'

# Taille maximale des uploads (50MB)
DATA_UPLOAD_MAX_MEMORY_SIZE = 52428800
```

### Dans `urls.py` (développement)

```python
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
```

---

## 🧪 TESTS

### Test 1 : Upload via Admin

```bash
# 1. Démarrer serveur
python manage.py runserver

# 2. Aller sur
http://localhost:8000/admin/Biometrie/biometriephoto/add/

# 3. Upload une photo de visage

# 4. Vérifier dans les logs
# Vous devriez voir :
# ✅ Extraction encodage pour photo X
# ✅ Encodage extrait avec succès - Qualité: 75
```

### Test 2 : Calculer encodages existants

```bash
# Si vous avez déjà des photos
python manage.py calculer_encodages

# Sortie attendue :
# 📊 5 photo(s) à traiter
# [1/5] Photo #1 - Jean Dupont
#   ✅ Encodage extrait - Qualité: 82
# ...
# ✅ Succès: 5
```

### Test 3 : Utiliser dans reconnaissance

```python
# Test rapide
from Biometrie.models import BiometriePhoto

photos = BiometriePhoto.objects.filter(
    encodage_facial__isnull=False
).count()

print(f"Photos avec encodage: {photos}")
```

---

## 🐛 DÉPANNAGE

### Problème : "Aucun visage détecté"

**Cause** : Photo de mauvaise qualité, angle incorrect, éclairage

**Solutions** :
- Utiliser une photo frontale
- Éclairage suffisant
- Résolution minimale : 640x480
- Visage visible et non occulté

### Problème : "face_recognition not found"

**Solution** :
```bash
pip install face_recognition opencv-python
```

### Problème : "AttributeError: photo.photo"

**Solution** : ✅ **Déjà corrigé !**
- Utiliser `photo.image.path` au lieu de `photo.photo.path`

### Problème : Encodages pas générés automatiquement

**Vérifications** :
1. Signals importés ?
   ```python
   # Dans Biometrie/apps.py
   def ready(self):
       import Biometrie.signals  # ✅ Doit être présent
   ```

2. Photo de type `face` ou `face_3_4` ?
3. Photo `est_active=True` ?
4. face_recognition installé ?

**Solution rapide** :
```bash
python manage.py calculer_encodages --force
```

---

## 📊 STATISTIQUES & MONITORING

### Commande de statistiques

```bash
python manage.py shell
```

```python
from Biometrie.models import BiometriePhoto

# Total photos
total = BiometriePhoto.objects.count()
print(f"Total photos: {total}")

# Photos avec encodage
with_encoding = BiometriePhoto.objects.exclude(encodage_facial__isnull=True).count()
print(f"Avec encodage: {with_encoding}")

# Photos actives
actives = BiometriePhoto.objects.filter(est_active=True).count()
print(f"Actives: {actives}")

# Par type
from django.db.models import Count
stats = BiometriePhoto.objects.values('type_photo').annotate(count=Count('id'))
for stat in stats:
    print(f"{stat['type_photo']}: {stat['count']}")
```

---

## ✅ CHECKLIST FINALE

- [x] Champ `photo.photo` → `photo.image` corrigé
- [x] Signal d'extraction automatique créé
- [x] Signal activé dans `apps.py`
- [x] Commande `calculer_encodages` créée
- [x] Format JSON standardisé
- [x] Calcul qualité automatique
- [x] Documentation complète

---

## 🎯 PROCHAINES ÉTAPES

### 1. Ajouter des photos de test

```bash
# Via admin
http://localhost:8000/admin/Biometrie/biometriephoto/add/
```

### 2. Calculer les encodages

```bash
python manage.py calculer_encodages
```

### 3. Tester la reconnaissance

```
Page reconnaissance faciale → Caméra → Détection automatique
```

---

## 📚 RÉFÉRENCES

- **Modèle** : `Biometrie/models.py`
- **Signals** : `Biometrie/signals.py`
- **Commande** : `Biometrie/management/commands/calculer_encodages.py`
- **Reconnaissance** : `intelligence_artificielle/views.py` (ligne 625)

---

**✅ SYSTÈME DE STOCKAGE BIOMÉTRIQUE 100% FONCTIONNEL !**

Ajoutez des photos et testez ! 🚀

