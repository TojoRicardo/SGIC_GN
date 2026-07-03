# API Biométrique - Exemples Rapides

## 🔐 1. AUTHENTIFICATION

```
POST http://127.0.0.1:8000/api/utilisateur/login/
```
**Body:**
```json
{
  "username": "admin",
  "password": "admin123"
}
```

---

## 📸 PHOTOS BIOMÉTRIQUES

### Lister toutes les photos
```
GET http://127.0.0.1:8000/api/biometrie/photos/
```

### Créer une photo
```
POST http://127.0.0.1:8000/api/biometrie/photos/
```
**Body (form-data):**
```
criminel: 1
type_photo: face
image: [Fichier JPG/PNG]
qualite: 85
notes: Photo prise lors de l'arrestation
est_principale: true
est_active: true
```

### Photos d'un criminel
```
GET http://127.0.0.1:8000/api/biometrie/photos/par_criminel/?criminel_id=1
```

### Détails d'une photo
```
GET http://127.0.0.1:8000/api/biometrie/photos/1/
```

### Définir comme principale
```
POST http://127.0.0.1:8000/api/biometrie/photos/1/definir_principale/
```

### Activer/Désactiver
```
POST http://127.0.0.1:8000/api/biometrie/photos/1/activer/
POST http://127.0.0.1:8000/api/biometrie/photos/1/desactiver/
```

### Modifier une photo
```
PUT http://127.0.0.1:8000/api/biometrie/photos/1/
```
**Body (form-data):**
```
qualite: 90
notes: Photo mise à jour
est_active: true
```

### Supprimer
```
DELETE http://127.0.0.1:8000/api/biometrie/photos/1/
```

---

## 👆 EMPREINTES DIGITALES

### Lister toutes les empreintes
```
GET http://127.0.0.1:8000/api/biometrie/empreintes/
```

### Créer une empreinte
```
POST http://127.0.0.1:8000/api/biometrie/empreintes/
```
**Body (form-data):**
```
criminel: 1
doigt: index_droit
image: [Fichier image]
type_empreinte: boucle
qualite: 90
notes: Empreinte claire
est_active: true
```

**Choix pour `doigt`:**
- Main droite: `pouce_droit`, `index_droit`, `majeur_droit`, `annulaire_droit`, `auriculaire_droit`
- Main gauche: `pouce_gauche`, `index_gauche`, `majeur_gauche`, `annulaire_gauche`, `auriculaire_gauche`

**Choix pour `type_empreinte`:**
- `arche`, `boucle`, `verticille`, `composite`

### Empreintes d'un criminel
```
GET http://127.0.0.1:8000/api/biometrie/empreintes/par_criminel/?criminel_id=1
```

### Statistiques par main
```
GET http://127.0.0.1:8000/api/biometrie/empreintes/statistiques_main/
```

### Détails d'une empreinte
```
GET http://127.0.0.1:8000/api/biometrie/empreintes/1/
```

### Modifier une empreinte
```
PUT http://127.0.0.1:8000/api/biometrie/empreintes/1/
```
**Body (form-data):**
```
qualite: 95
type_empreinte: verticille
notes: Empreinte reclassifiée
```

### Activer/Désactiver
```
POST http://127.0.0.1:8000/api/biometrie/empreintes/1/activer/
POST http://127.0.0.1:8000/api/biometrie/empreintes/1/desactiver/
```

### Supprimer
```
DELETE http://127.0.0.1:8000/api/biometrie/empreintes/1/
```

---

## 🔍 SCANS BIOMÉTRIQUES

### Lister tous les scans
```
GET http://127.0.0.1:8000/api/biometrie/scans/
```

### Créer un scan facial
```
POST http://127.0.0.1:8000/api/biometrie/scans/
```
**Body (form-data):**
```
type_scan: facial
image_source: [Fichier image]
criminel_correspondant: 1
score_correspondance: 0.92
seuil_confiance: 0.75
nombre_comparaisons: 150
temps_execution: 2.5
statut: termine
resultats_json: {"matches": [{"id": 1, "score": 0.92}]}
notes: Scan réussi
```

### Créer un scan d'empreinte
```
POST http://127.0.0.1:8000/api/biometrie/scans/
```
**Body (form-data):**
```
type_scan: empreinte
image_source: [Fichier image]
criminel_correspondant: 1
score_correspondance: 0.95
seuil_confiance: 0.75
nombre_comparaisons: 200
temps_execution: 3.2
statut: termine
resultats_json: {"matches": [{"id": 1, "score": 0.95, "minuties": 42}]}
notes: Correspondance excellente
```

**Choix pour `type_scan`:**
- `facial`, `empreinte`

**Choix pour `statut`:**
- `en_cours`, `termine`, `echec`

### Scan sans correspondance (échec)
```
POST http://127.0.0.1:8000/api/biometrie/scans/
```
**Body (form-data):**
```
type_scan: facial
image_source: [Fichier image]
score_correspondance: 0.45
seuil_confiance: 0.75
nombre_comparaisons: 148
temps_execution: 2.4
statut: echec
resultats_json: {"matches": [{"id": 3, "score": 0.45}]}
notes: Aucune correspondance valide
```

### Filtrer les scans
```
GET http://127.0.0.1:8000/api/biometrie/scans/?type=facial
GET http://127.0.0.1:8000/api/biometrie/scans/?statut=termine
GET http://127.0.0.1:8000/api/biometrie/scans/?criminel=1
GET http://127.0.0.1:8000/api/biometrie/scans/?valide=true
```

### Statistiques des scans
```
GET http://127.0.0.1:8000/api/biometrie/scans/statistiques/
```

### Scans récents
```
GET http://127.0.0.1:8000/api/biometrie/scans/recents/?limit=10
```

### Détails d'un scan
```
GET http://127.0.0.1:8000/api/biometrie/scans/1/
```

### Marquer comme terminé
```
POST http://127.0.0.1:8000/api/biometrie/scans/1/marquer_termine/
```

### Marquer comme échec
```
POST http://127.0.0.1:8000/api/biometrie/scans/1/marquer_echec/
```

### Modifier un scan
```
PUT http://127.0.0.1:8000/api/biometrie/scans/1/
```
**Body (form-data):**
```
statut: termine
notes: Scan vérifié et validé
```

---

## 📊 STATISTIQUES

### Statistiques globales
```
GET http://127.0.0.1:8000/api/biometrie/statistiques/globales/
```

---

## 📝 NOTES IMPORTANTES

### Headers requis (sauf login)
```
Authorization: Token VOTRE_TOKEN_ICI
```

### Types de photos
- `face` (face)
- `profil_gauche` (profil gauche)
- `profil_droit` (profil droit)
- `face_3_4` (face 3/4)

### Valeurs pour qualité
- 0-100 (entier)

### Valeurs pour score_correspondance et seuil_confiance
- 0.0 à 1.0 (décimal)

### Exemples de resultats_json
**Reconnaissance faciale:**
```json
{
  "matches": [
    {"id": 1, "score": 0.92, "nom": "DUPONT Jean"},
    {"id": 5, "score": 0.68, "nom": "MARTIN Paul"}
  ],
  "temps_analyse": 2.5,
  "algorithme": "FaceNet"
}
```

**Reconnaissance empreinte:**
```json
{
  "matches": [
    {
      "id": 1, 
      "score": 0.95, 
      "doigt": "index_droit",
      "minuties_correspondantes": 42,
      "minuties_totales": 45
    }
  ],
  "qualite_image": 90,
  "algorithme": "FingerNet"
}
```

