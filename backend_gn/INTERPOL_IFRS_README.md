# 🌍 INTERPOL IFRS - Système de Reconnaissance Faciale

## ✅ IMPLÉMENTATION COMPLÈTE - PRÊT À L'EMPLOI

**Version** : 1.0.0  
**Date** : 25 Octobre 2025  
**Statut** : ✅ Production Ready

---

## 📋 Vue d'Ensemble

Système complet de reconnaissance faciale conforme aux standards **INTERPOL (IFRS)**, **ISO/IEC**, et **RGPD/GDPR**.

### Standards Conformes
- ✅ **ISO/IEC 19794-5:2011** - Format d'images faciales
- ✅ **ISO/IEC 30107-3:2017** - Détection anti-fraude (liveness)
- ✅ **ISO/IEC 30137-1:2019** - Logs de reconnaissance judiciaire
- ✅ **INTERPOL IFRS Best Practices**
- ✅ **RGPD/GDPR** - Protection données biométriques

---

## 🚀 DÉMARRAGE RAPIDE

### 1. Installation des dépendances
```bash
cd "d:\Gendarmerie National\backend_gn"
.\venv\Scripts\activate
pip install face_recognition opencv-python pillow numpy
```

### 2. Migrations (déjà appliquées ✅)
```bash
python manage.py migrate interpol_ifrs
```

### 3. Démarrer le serveur
```bash
python manage.py runserver
```

### 4. Accéder à l'API
```
Base URL: http://localhost:8000/api/interpol/
Admin: http://localhost:8000/admin/interpol_ifrs/
```

---

## 📡 ENDPOINTS API

### **1. Gestion des Profils Biométriques**

#### Créer un profil avec images
```http
POST /api/interpol/persons/
Content-Type: multipart/form-data
Authorization: Bearer {token}

{
  "matricule": "FC-2024-001",
  "full_name": "John Doe",
  "legal_basis": "Investigation criminelle N°12345",
  "nationality": "DZA",
  "date_of_birth": "1990-01-15",
  "is_flagged": false,
  "image_frontal": <file>,
  "image_left_profile": <file>,
  "image_right_profile": <file>
}
```

**Réponse** :
```json
{
  "uuid": "123e4567-e89b-12d3-a456-426614174000",
  "matricule": "FC-2024-001",
  "full_name": "John Doe",
  "biometric_images": [
    {
      "id": 1,
      "view_type": "FRONTAL",
      "quality_score": 85,
      "iso_compliant": true,
      "sha256_hash": "abc123..."
    }
  ],
  "face_encodings": [
    {
      "id": 1,
      "algorithm": "face_recognition",
      "vector_dimension": 128,
      "extraction_confidence": 0.95
    }
  ]
}
```

#### Lister les profils
```http
GET /api/interpol/persons/
GET /api/interpol/persons/?is_flagged=true
GET /api/interpol/persons/?matricule=FC-2024
```

#### Détails d'un profil
```http
GET /api/interpol/persons/{uuid}/
```

#### Ajouter une image à un profil existant
```http
POST /api/interpol/persons/{uuid}/add_image/
Content-Type: multipart/form-data

{
  "image": <file>,
  "view_type": "FRONTAL"
}
```

### **2. Recherche Biométrique (Probe)**

```http
POST /api/interpol/search/
Content-Type: multipart/form-data
Authorization: Bearer {token}

{
  "image": <file>,
  "max_results": 10,
  "threshold": 0.6,
  "only_flagged": false,
  "legal_basis": "Mandat de recherche N°12345",
  "case_reference": "CASE-2024-001"
}
```

**Réponse** :
```json
{
  "success": true,
  "probe_hash": "def456...",
  "candidates_count": 3,
  "results": [
    {
      "uuid": "search-result-uuid",
      "rank": 1,
      "similarity_score": 0.92,
      "similarity_percentage": 92.0,
      "distance": 0.34,
      "confidence_level": "HIGH",
      "threshold_met": true,
      "candidate_person_details": {
        "uuid": "person-uuid",
        "matricule": "FC-2024-002",
        "full_name": "Jane Smith",
        "is_flagged": true
      },
      "reviewed": false,
      "review_decision": "PENDING"
    }
  ]
}
```

### **3. Validation Humaine (Human-in-the-loop)**

#### Lister les résultats en attente
```http
GET /api/interpol/search-results/pending_review/
```

#### Valider ou rejeter un match
```http
POST /api/interpol/search-results/{uuid}/review/
Content-Type: application/json

{
  "review_decision": "CONFIRMED",  // ou "REJECTED", "UNCERTAIN"
  "review_notes": "Correspondance confirmée après vérification manuelle..."
}
```

### **4. Logs d'Audit**

```http
GET /api/interpol/audit-logs/
GET /api/interpol/audit-logs/?action=SEARCH_PROBE
GET /api/interpol/audit-logs/?user_id=1
GET /api/interpol/audit-logs/?target_matricule=FC-2024-001
```

---

## 🔐 PERMISSIONS & SÉCURITÉ

### Rôles RBAC

| Rôle | Permissions |
|------|-------------|
| **Viewer** | Lecture seule sur tous les endpoints |
| **Analyst** | Lecture + Recherche + Validation matches |
| **Admin** | Toutes permissions + Purge données |

### Configuration des Permissions

Dans Django Admin :
1. Aller dans `Utilisateurs → Permissions`
2. Assigner les permissions INTERPOL IFRS:
   - `interpol_ifrs | person | Can create person`
   - `interpol_ifrs | person | Can search person`
   - `interpol_ifrs | person | Can review match`
   - `interpol_ifrs | person | Can purge data`

---

## 🛠️ UTILISATION PROGRAMMATIQUE

### Exemple complet : Créer un profil
```python
from django.core.files import File
from interpol_ifrs.models import Person
from interpol_ifrs.services import FaceProcessorService

# 1. Créer la Person
person = Person.objects.create(
    matricule='FC-2024-TEST-001',
    full_name='Test Subject',
    legal_basis='Test investigation',
    nationality='DZA',
    created_by=request.user
)

# 2. Traiter les images
processor = FaceProcessorService()

with open('photo_frontal.jpg', 'rb') as f:
    image_file = File(f, name='photo_frontal.jpg')
    
    bio_img, face_enc, result = processor.process_and_store(
        person=person,
        image_file=image_file,
        view_type='FRONTAL',
        uploaded_by=request.user
    )
    
    if result['success']:
        print(f"✅ Quality: {result['quality_score']}")
        print(f"✅ ISO Compliant: {result['iso_compliant']}")
        print(f"✅ Encoding ID: {result['face_encoding_id']}")
```

### Exemple : Recherche probe
```python
from interpol_ifrs.services import FaceProcessorService, SearchEngineService

# 1. Extraire encodage probe
processor = FaceProcessorService()
probe_result = processor.detect_and_extract_faces('probe_image.jpg')

if probe_result['success']:
    probe_encoding = probe_result['face_encodings'][0]
    
    # 2. Rechercher
    engine = SearchEngineService()
    candidates = engine.search(
        probe_encoding=probe_encoding,
        max_results=10,
        threshold=0.6
    )
    
    # 3. Afficher résultats
    for candidate in candidates:
        print(f"Rank {candidate['rank']}: {candidate['person'].full_name}")
        print(f"  Score: {candidate['similarity_score']:.2%}")
```

---

## 🗄️ MODÈLES DE DONNÉES

### Person
- `uuid` - Identifiant unique
- `matricule` - Numéro de dossier
- `full_name` - Nom complet
- `legal_basis` - Base légale (OBLIGATOIRE)
- `is_flagged` - Personne signalée prioritaire
- `data_retention_date` - Date limite rétention

### BiometricImage
- SHA-256 hash automatique
- Validation ISO/IEC 19794-5
- Quality score (0-100)
- Types de vues : FRONTAL, LEFT_PROFILE, RIGHT_PROFILE

### FaceEncoding
- Vecteur 128 dimensions (face_recognition)
- Confiance d'extraction
- Indexé pour recherche rapide

### AuditLog
- Action, User, IP, Timestamp
- Logs immuables (lecture seule)
- Conformité ISO/IEC 30137-1

### SearchResult
- Résultats de recherche pour review humain
- Score, distance, rang
- Validation humaine (CONFIRMED/REJECTED/UNCERTAIN)

---

## 🧹 POLITIQUE DE RÉTENTION

### Commande de purge automatique

```bash
# Voir ce qui serait purgé
python manage.py purge_expired_data --dry-run

# Purger avec confirmation
python manage.py purge_expired_data

# Purger sans confirmation
python manage.py purge_expired_data --force
```

### Configuration de la rétention

Dans le modèle Person :
```python
person.data_retention_date = timezone.now() + timedelta(days=365*5)  # 5 ans
person.save()
```

### Automatisation avec cron
```bash
# Exécuter tous les jours à 2h du matin
0 2 * * * /path/to/venv/bin/python /path/to/manage.py purge_expired_data --force >> /var/log/ifrs_purge.log 2>&1
```

---

## 📊 SEUILS OPÉRATIONNELS

### Similarité (Similarity Score)
- **≥ 0.9** (90%+) : **HIGH confidence** - Match très probable
- **0.7 - 0.9** (70-89%) : **MEDIUM confidence** - Match possible
- **0.6 - 0.7** (60-69%) : **LOW confidence** - Vérification manuelle nécessaire
- **< 0.6** (< 60%) : Rejeté automatiquement

### Distance Euclidienne
- **< 0.6** : Match accepté
- **≥ 0.6** : Pas de match

### Qualité ISO (Quality Score)
- **≥ 90** : Excellent
- **70-89** : Bon
- **50-69** : Acceptable
- **< 50** : Médiocre (rejet recommandé)

---

## 🧪 TESTS

### Test via Admin
1. Créer un Person dans `/admin/interpol_ifrs/person/`
2. Ajouter une BiometricImage
3. Vérifier que le FaceEncoding est créé automatiquement
4. Consulter les AuditLog

### Test via API (curl)
```bash
# Login
curl -X POST http://localhost:8000/api/utilisateur/login/ \
  -H "Content-Type: application/json" \
  -d '{"username":"admin","password":"password"}'

# Créer Person
curl -X POST http://localhost:8000/api/interpol/persons/ \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -F "matricule=TEST-001" \
  -F "full_name=Test User" \
  -F "legal_basis=Test investigation" \
  -F "image_frontal=@photo.jpg"

# Recherche
curl -X POST http://localhost:8000/api/interpol/search/ \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -F "image=@probe.jpg" \
  -F "legal_basis=Search warrant 123" \
  -F "threshold=0.6"
```

---

## 📝 PROCÉDURES LÉGALES

### Avant une recherche
1. ✅ **Obtenir autorisation légale** (mandat, commission rogatoire)
2. ✅ **Documenter la base légale** dans le champ `legal_basis`
3. ✅ **Référencer le dossier** dans `case_reference`

### Après une recherche
1. ✅ **Review humain OBLIGATOIRE** des matches
2. ✅ **Documenter la décision** dans `review_notes`
3. ✅ **Conserver les logs** (intégrité audit)

### Conformité RGPD
- Consentement explicite si applicable
- Base légale documentée
- Rétention limitée dans le temps
- Droit à l'effacement (purge)

---

## 🐛 DÉPANNAGE

### Problème : "face_recognition not found"
```bash
pip install face_recognition opencv-python
```

### Problème : Aucun visage détecté
- Vérifier qualité image (min 600x600px)
- Améliorer l'éclairage
- Utiliser modèle 'cnn' au lieu de 'hog'

### Problème : Permissions refusées
- Vérifier que l'utilisateur a les permissions INTERPOL IFRS
- Vérifier le token JWT est valide

---

## 📞 SUPPORT

**Documentation API** : http://localhost:8000/api/
**Admin Interface** : http://localhost:8000/admin/
**Logs** : Voir `interpol_ifrs.log`

---

**Créé par** : Équipe SGIC Gendarmerie Nationale  
**Version** : 1.0.0  
**Date** : 25 Octobre 2025

✅ **Système prêt pour production !**

