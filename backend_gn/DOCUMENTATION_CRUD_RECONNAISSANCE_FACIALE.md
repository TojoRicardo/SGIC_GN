# 📋 DOCUMENTATION COMPLÈTE - FLUX CRUD RECONNAISSANCE FACIALE

## 📑 Table des Matières
1. [Vue d'ensemble](#vue-densemble)
2. [Architecture](#architecture)
3. [CREATE - Créer Profil](#create---créer-profil)
4. [READ - Consulter Profil](#read---consulter-profil)
5. [UPDATE - Modifier Profil](#update---modifier-profil)
6. [DELETE - Supprimer Profil](#delete---supprimer-profil)
7. [Reconnaissance Faciale](#reconnaissance-faciale)
8. [Historique et Audit](#historique-et-audit)
9. [Permissions et Sécurité](#permissions-et-sécurité)
10. [Exemples d'Utilisation](#exemples-dutilisation)

---

## 🎯 Vue d'ensemble

Ce système implémente un **CRUD complet** pour la gestion de profils biométriques avec reconnaissance faciale, conformément au diagramme de flux suivant :

```
┌───────────────┐
│   CREATE      │
│ Créer profil  │
└──────┬────────┘
       │
       ▼
┌─────────────────────────────┐
│ Capture photo / Upload      │
│ Génération encodage facial │
│ Enregistrement dans BD     │
└────────────┬──────────────┘
             │
             ▼
         ┌─────────┐
         │   READ  │
         │ Consulter profil     │
         └────┬───────────────┘
              │
              ▼
┌─────────────────────────────┐
│ Recherche faciale           │
│ Comparaison avec BD         │
│ Score de confiance          │
└────────────┬───────────────┘
            │
            ▼
         ┌─────────┐
         │  UPDATE │
         │ Modifier profil       │
         └────┬───────────────┘
              │
              ▼
┌─────────────────────────────┐
│ Ajouter nouvelle photo       │
│ Recalculer encodages         │
│ Historique des modifications │
└────────────┬───────────────┘
            │
            ▼
         ┌─────────┐
         │  DELETE │
         │ Supprimer profil       │
         └────┬───────────────┘
              │
              ▼
┌─────────────────────────────┐
│ Vérification autorisation    │
│ Suppression sécurisée        │
│ Audit et traçabilité         │
└─────────────────────────────┘
```

---

## 🏗️ Architecture

### Modèles de Données

#### 1. **BiometriePhoto**
Stocke les photos biométriques avec encodages faciaux.

**Champs principaux :**
- `criminel` : ForeignKey vers CriminalFicheCriminelle
- `image` : ImageField (photo)
- `type_photo` : face, profil_gauche, profil_droit, face_3_4
- `encodage_facial` : TextField (JSON) - 128 nombres
- `qualite` : IntegerField (0-100)
- `est_principale` : BooleanField
- `est_active` : BooleanField
- `capture_par` : ForeignKey vers User
- `date_capture` : DateTimeField

#### 2. **BiometrieHistorique**
Trace toutes les modifications pour audit complet.

**Champs principaux :**
- `type_objet` : photo, empreinte, paume, scan
- `objet_id` : ID de l'objet modifié
- `criminel` : ForeignKey vers CriminalFicheCriminelle
- `action` : creation, modification, suppression, activation, etc.
- `donnees_avant` : JSONField
- `donnees_apres` : JSONField
- `effectue_par` : ForeignKey vers User
- `adresse_ip` : GenericIPAddressField
- `user_agent` : TextField
- `date_action` : DateTimeField

#### 3. **BiometrieScanResultat**
Stocke les résultats de scans de reconnaissance faciale.

**Champs principaux :**
- `type_scan` : facial, empreinte
- `image_source` : ImageField
- `criminel_correspondant` : ForeignKey (nullable)
- `score_correspondance` : FloatField (0.0-1.0)
- `seuil_confiance` : FloatField
- `resultats_json` : TextField
- `nombre_comparaisons` : IntegerField
- `temps_execution` : FloatField
- `statut` : en_cours, termine, echec

### Services

#### **ReconnaissanceFacialeService**
Service principal pour la reconnaissance faciale.

**Méthodes :**
- `generer_encodage_facial(image)` : Génère l'encodage d'un visage
- `comparer_visages(encodage1, encodage2)` : Compare deux encodages
- `rechercher_dans_bd(image_source)` : Recherche dans toute la BD
- `comparer_avec_criminel(image_source, criminel_id)` : Compare avec un criminel spécifique
- `mettre_a_jour_encodages(criminel_id)` : Recalcule les encodages

#### **BiometrieAuditService**
Service pour la gestion de l'audit.

**Méthodes :**
- `enregistrer_action()` : Enregistre une action dans l'historique
- `obtenir_historique()` : Récupère l'historique filtré

---

## ✏️ CREATE - Créer Profil

### Endpoint
```http
POST /api/biometrie/photos/
```

### Request
```javascript
// FormData (multipart/form-data)
{
  "criminel": 123,
  "type_photo": "face",
  "image": <FILE>,
  "qualite": 85,
  "est_principale": true,
  "est_active": true,
  "notes": "Photo d'identité principale"
}
```

### Processus Automatique

1. **Upload de la photo**
   - Validation du format (JPEG, PNG)
   - Sauvegarde dans `media/biometrie/photos/`

2. **Génération automatique de l'encodage**
   ```python
   service = ReconnaissanceFacialeService()
   encodage = service.generer_encodage_facial(photo.image.path)
   photo.encodage_facial = json.dumps(encodage)
   ```

3. **Enregistrement dans l'historique**
   ```python
   BiometrieAuditService.enregistrer_action(
       type_objet='photo',
       objet_id=photo.id,
       action='creation',
       criminel=photo.criminel,
       utilisateur=request.user,
       description=f'Ajout d\'une photo biométrique de type {photo.type_photo}',
       donnees_apres={...},
       request=request
   )
   ```

### Response
```json
{
  "id": 45,
  "criminel": 123,
  "criminel_nom": "DUPONT",
  "criminel_prenom": "Jean",
  "criminel_numero_fiche": "2024-001234",
  "image": "http://localhost:8000/media/biometrie/photos/photo_45.jpg",
  "type_photo": "face",
  "qualite": 85,
  "encodage_facial": "[0.123, -0.456, ...]",
  "taille_fichier": 245678,
  "taille_fichier_kb": 239.92,
  "file_extension": ".jpg",
  "notes": "Photo d'identité principale",
  "date_capture": "2024-01-15T14:30:00Z",
  "capture_par": 12,
  "capture_par_nom": "Agent MARTIN Pierre",
  "est_principale": true,
  "est_active": true
}
```

### Gestion des Erreurs
- **400 Bad Request** : Données invalides
- **401 Unauthorized** : Non authentifié
- **403 Forbidden** : Pas de permission
- **413 Payload Too Large** : Image trop volumineuse

---

## 👁️ READ - Consulter Profil

### 1. Lister les photos d'un criminel

#### Endpoint
```http
GET /api/biometrie/photos/par_criminel/?criminel_id=123
```

#### Response
```json
[
  {
    "id": 45,
    "type_photo": "face",
    "qualite": 85,
    "est_principale": true,
    "date_capture": "2024-01-15T14:30:00Z",
    ...
  },
  {
    "id": 46,
    "type_photo": "profil_gauche",
    "qualite": 78,
    "est_principale": false,
    "date_capture": "2024-01-15T14:35:00Z",
    ...
  }
]
```

### 2. Détails d'une photo spécifique

#### Endpoint
```http
GET /api/biometrie/photos/45/
```

#### Response
```json
{
  "id": 45,
  "criminel": 123,
  "criminel_nom": "DUPONT",
  "criminel_prenom": "Jean",
  "image": "http://localhost:8000/media/biometrie/photos/photo_45.jpg",
  "type_photo": "face",
  "encodage_facial": "[...]",
  ...
}
```

### 3. Recherche faciale dans la BD

#### Endpoint
```http
POST /api/biometrie/reconnaissance-faciale/rechercher/
```

#### Request
```javascript
// FormData
{
  "image": <FILE>,
  "seuil_confiance": 0.6,
  "limite_resultats": 10,
  "sauvegarder_resultat": true
}
```

#### Response
```json
{
  "succes": true,
  "nombre_comparaisons": 1547,
  "temps_execution": 2.34,
  "seuil_confiance": 0.6,
  "meilleure_correspondance": {
    "photo_id": 45,
    "criminel_id": 123,
    "criminel_nom": "DUPONT",
    "criminel_prenom": "Jean",
    "criminel_numero_fiche": "2024-001234",
    "score_correspondance": 0.89,
    "type_photo": "face",
    "qualite_photo": 85,
    "date_capture": "2024-01-15T14:30:00Z",
    "photo_url": "http://localhost:8000/media/biometrie/photos/photo_45.jpg"
  },
  "correspondances_valides": [
    {
      "photo_id": 45,
      "score_correspondance": 0.89,
      ...
    },
    {
      "photo_id": 52,
      "score_correspondance": 0.72,
      ...
    }
  ],
  "tous_resultats": [...]
}
```

#### Interprétation des Scores
- **0.90 - 1.00** : Correspondance excellente (quasi-certaine)
- **0.75 - 0.89** : Correspondance très probable
- **0.60 - 0.74** : Correspondance possible (nécessite vérification)
- **< 0.60** : Correspondance peu probable

### 4. Comparer avec un criminel spécifique

#### Endpoint
```http
POST /api/biometrie/reconnaissance-faciale/comparer_avec_criminel/
```

#### Request
```javascript
{
  "image": <FILE>,
  "criminel_id": 123,
  "seuil_confiance": 0.6
}
```

#### Response
```json
{
  "succes": true,
  "criminel_id": 123,
  "nombre_photos_comparees": 4,
  "score_moyen": 0.85,
  "score_maximum": 0.92,
  "correspondance_valide": true,
  "seuil_confiance": 0.6,
  "temps_execution": 0.08,
  "resultats_par_photo": [
    {
      "photo_id": 45,
      "type_photo": "face",
      "score_correspondance": 0.92,
      "qualite_photo": 85
    },
    ...
  ]
}
```

---

## ✏️ UPDATE - Modifier Profil

### 1. Ajouter une nouvelle photo

**Même processus que CREATE** - L'encodage est automatiquement généré.

### 2. Définir comme photo principale

#### Endpoint
```http
POST /api/biometrie/photos/45/definir_principale/
```

#### Response
```json
{
  "status": "Photo définie comme principale",
  "data": {
    "id": 45,
    "est_principale": true,
    ...
  }
}
```

### 3. Activer/Désactiver une photo

#### Endpoints
```http
POST /api/biometrie/photos/45/activer/
POST /api/biometrie/photos/45/desactiver/
```

#### Response
```json
{
  "status": "Photo activée",
  "data": {
    "id": 45,
    "est_active": true,
    ...
  }
}
```

**Note :** Ces actions sont enregistrées dans l'historique.

### 4. Recalculer les encodages

#### Endpoint
```http
POST /api/biometrie/reconnaissance-faciale/mettre_a_jour_encodages/
```

#### Request
```json
{
  "criminel_id": 123  // Optionnel, si null = tous les criminels
}
```

#### Response
```json
{
  "succes": true,
  "total_photos": 4,
  "encodages_generes": 4,
  "echecs": 0,
  "temps_execution": 1.23,
  "details": [
    {
      "photo_id": 45,
      "criminel_id": 123,
      "statut": "succes"
    },
    ...
  ]
}
```

### 5. Modifier une photo existante

#### Endpoint
```http
PUT /api/biometrie/photos/45/
PATCH /api/biometrie/photos/45/  // Modification partielle
```

#### Request
```json
{
  "qualite": 90,
  "notes": "Photo mise à jour avec meilleure résolution"
}
```

---

## 🗑️ DELETE - Supprimer Profil

### 1. Suppression Simple (Dépréciée)

#### Endpoint
```http
DELETE /api/biometrie/photos/45/
```

**⚠️ Attention :** Cette méthode est dépréciée. Utiliser la suppression sécurisée.

### 2. Suppression Sécurisée (Recommandée)

#### Endpoint
```http
POST /api/biometrie/photos/45/supprimer_securise/
```

#### Request
```json
{
  "confirmation": "CONFIRMER",
  "raison": "Photo obsolète - Nouvelle photo de meilleure qualité disponible"
}
```

#### Validation
- **confirmation** : Doit être exactement "CONFIRMER"
- **raison** : Minimum 10 caractères

#### Response
```json
{
  "status": "Photo supprimée avec succès",
  "message": "La suppression a été enregistrée dans l'historique d'audit",
  "photo_id": 45,
  "raison": "Photo obsolète - Nouvelle photo de meilleure qualité disponible"
}
```

#### Processus de Suppression

1. **Vérification des permissions**
   - Permission Django : `Biometrie.delete_biometriephoto`
   - Rôle requis : ADMIN ou SUPERVISEUR

2. **Validation de la confirmation**
   - Le mot "CONFIRMER" doit être tapé exactement
   - La raison doit être fournie

3. **Sauvegarde dans l'historique**
   ```python
   BiometrieAuditService.enregistrer_action(
       type_objet='photo',
       objet_id=photo.id,
       action='suppression',
       criminel=criminel,
       utilisateur=request.user,
       description=f'Suppression sécurisée - Raison: {raison}',
       donnees_avant={
           'type_photo': photo.type_photo,
           'qualite': photo.qualite,
           'encodage_existe': bool(photo.encodage_facial),
           'date_capture': photo.date_capture.isoformat(),
           'image_url': photo.image.url
       },
       request=request
   )
   ```

4. **Suppression définitive**
   - Suppression de l'entrée BD
   - Le fichier image reste pour traçabilité

### Gestion des Erreurs
- **400 Bad Request** : Confirmation ou raison invalide
- **403 Forbidden** : Permissions insuffisantes
- **404 Not Found** : Photo inexistante

---

## 🔍 Reconnaissance Faciale

### 1. Générer un Encodage

#### Endpoint
```http
POST /api/biometrie/reconnaissance-faciale/generer_encodage/
```

#### Request
```javascript
{
  "image": <FILE>
}
```

#### Response
```json
{
  "succes": true,
  "encodage": [0.123, -0.456, 0.789, ...],  // 128 nombres
  "longueur": 128
}
```

**Cas d'échec :**
```json
{
  "succes": false,
  "erreur": "Aucun visage détecté dans l'image"
}
```

### 2. Algorithme de Comparaison

```python
def comparer_visages(encodage1, encodage2):
    """
    Compare deux encodages faciaux
    
    Retourne:
        Score de 0.0 (différent) à 1.0 (identique)
    """
    # Calcul de la distance euclidienne
    distance = face_recognition.face_distance([encodage1], encodage2)[0]
    
    # Conversion en score de similarité
    similarite = 1.0 - distance
    
    return max(0.0, min(1.0, similarite))
```

### 3. Optimisations de Performance

- **Indexation BD** : Index sur `est_active` et `encodage_facial NOT NULL`
- **Sélection optimisée** : `select_related('criminel')`
- **Filtrage préalable** : Seules les photos actives sont comparées
- **Limite de résultats** : Par défaut 10 résultats maximum

---

## 📊 Historique et Audit

### 1. Consulter l'Historique

#### Endpoint
```http
GET /api/biometrie/historique/
```

#### Filtres Disponibles
```http
GET /api/biometrie/historique/?type_objet=photo
GET /api/biometrie/historique/?objet_id=45
GET /api/biometrie/historique/?criminel_id=123
GET /api/biometrie/historique/?action=suppression
GET /api/biometrie/historique/?utilisateur_id=12
```

#### Response
```json
[
  {
    "id": 1234,
    "type_objet": "photo",
    "type_objet_display": "Photo biométrique",
    "objet_id": 45,
    "criminel": 123,
    "criminel_nom": "DUPONT",
    "criminel_prenom": "Jean",
    "criminel_numero_fiche": "2024-001234",
    "action": "suppression",
    "action_display": "Suppression",
    "description": "Suppression sécurisée - Raison: Photo obsolète",
    "donnees_avant": {
      "type_photo": "face",
      "qualite": 85,
      "est_principale": true,
      "encodage_existe": true,
      "date_capture": "2024-01-15T14:30:00Z",
      "image_url": "http://..."
    },
    "donnees_apres": null,
    "date_action": "2024-01-20T09:15:30Z",
    "effectue_par": 12,
    "effectue_par_nom": "Agent MARTIN Pierre",
    "adresse_ip": "192.168.1.100",
    "user_agent": "Mozilla/5.0..."
  }
]
```

### 2. Historique par Criminel

#### Endpoint
```http
GET /api/biometrie/historique/par_criminel/?criminel_id=123&limite=50
```

### 3. Historique par Utilisateur

#### Endpoint
```http
GET /api/biometrie/historique/par_utilisateur/?utilisateur_id=12&limite=50
```

### 4. Statistiques de l'Historique

#### Endpoint
```http
GET /api/biometrie/historique/statistiques/
```

#### Response
```json
{
  "total_actions": 5432,
  "par_action": [
    { "action": "creation", "count": 2345 },
    { "action": "modification", "count": 1876 },
    { "action": "suppression", "count": 234 },
    { "action": "activation", "count": 567 },
    { "action": "desactivation", "count": 410 }
  ],
  "par_type_objet": [
    { "type_objet": "photo", "count": 4321 },
    { "type_objet": "empreinte", "count": 987 },
    { "type_objet": "scan", "count": 124 }
  ]
}
```

### 5. Données Enregistrées

Pour chaque action, l'historique enregistre :
- ✅ Type d'objet et ID
- ✅ Criminel concerné
- ✅ Type d'action effectuée
- ✅ Description détaillée
- ✅ État avant modification (JSON)
- ✅ État après modification (JSON)
- ✅ Date et heure précise
- ✅ Utilisateur ayant effectué l'action
- ✅ Adresse IP
- ✅ User Agent (navigateur)

---

## 🔒 Permissions et Sécurité

### Matrice des Permissions

| Action | Permission Django | Rôles Autorisés |
|--------|------------------|-----------------|
| **Consulter** | `view_biometriephoto` | Tous (authentifiés) |
| **Créer** | `add_biometriephoto` | AGENT, ENQUETEUR, ADMIN, SUPERVISEUR |
| **Modifier** | `change_biometriephoto` | ENQUETEUR, ADMIN, SUPERVISEUR |
| **Supprimer** | `delete_biometriephoto` | ADMIN, SUPERVISEUR uniquement |
| **Reconnaissance Faciale** | `can_use_facial_recognition` | ENQUETEUR, ANALYSTE, ADMIN, SUPERVISEUR |
| **Gérer Encodages** | Superuser | ADMIN, TECHNICIEN |
| **Consulter Historique** | `view_biometriehistorique` | ADMIN, SUPERVISEUR, AUDITEUR |

### Classes de Permission

#### 1. **BiometrieBasePermission**
Permission de base : utilisateur authentifié et actif.

#### 2. **CanViewBiometrie**
Pour consulter les données biométriques (GET).

#### 3. **CanAddBiometrie**
Pour créer des données biométriques (POST).

#### 4. **CanChangeBiometrie**
Pour modifier des données (PUT, PATCH).

#### 5. **CanDeleteBiometrie**
Pour supprimer (DELETE) - Permissions renforcées.

#### 6. **CanUseReconnaissanceFaciale**
Pour utiliser la reconnaissance faciale.

#### 7. **CanViewHistorique**
Pour consulter l'historique d'audit.

#### 8. **CanManageEncodages**
Pour recalculer les encodages (opération technique).

### Application des Permissions

Dans les ViewSets :
```python
class BiometriePhotoViewSet(viewsets.ModelViewSet):
    permission_classes = [BiometriePermissions]
    
    # Les permissions sont automatiquement vérifiées selon l'action
```

### Sécurité Renforcée

1. **Authentification obligatoire**
   - Tous les endpoints nécessitent une authentification

2. **Validation des données**
   - Serializers avec validation stricte
   - Vérification des formats d'image
   - Limite de taille des fichiers

3. **Audit complet**
   - Traçage de toutes les actions
   - Enregistrement IP et User Agent
   - Conservation des états avant/après

4. **Suppression sécurisée**
   - Confirmation obligatoire
   - Raison documentée
   - Permissions vérifiées

5. **Protection des données sensibles**
   - Encodages stockés de manière sécurisée
   - Accès restreint par rôle

---

## 💡 Exemples d'Utilisation

### JavaScript (Fetch API)

#### 1. Créer un Profil Biométrique

```javascript
// Créer une photo avec upload
const formData = new FormData();
formData.append('criminel', 123);
formData.append('type_photo', 'face');
formData.append('image', fileInput.files[0]);
formData.append('qualite', 85);
formData.append('est_principale', true);

const response = await fetch('http://localhost:8000/api/biometrie/photos/', {
  method: 'POST',
  headers: {
    'Authorization': `Bearer ${token}`
  },
  body: formData
});

const photo = await response.json();
console.log('Photo créée:', photo);
console.log('Encodage généré automatiquement:', photo.encodage_facial);
```

#### 2. Rechercher un Visage

```javascript
// Rechercher un visage dans toute la base
const formData = new FormData();
formData.append('image', unknownFaceFile);
formData.append('seuil_confiance', 0.6);
formData.append('limite_resultats', 10);
formData.append('sauvegarder_resultat', true);

const response = await fetch(
  'http://localhost:8000/api/biometrie/reconnaissance-faciale/rechercher/',
  {
    method: 'POST',
    headers: {
      'Authorization': `Bearer ${token}`
    },
    body: formData
  }
);

const resultats = await response.json();

if (resultats.succes && resultats.meilleure_correspondance) {
  console.log('Correspondance trouvée!');
  console.log('Criminel:', resultats.meilleure_correspondance.criminel_nom);
  console.log('Score:', resultats.meilleure_correspondance.score_correspondance);
} else {
  console.log('Aucune correspondance trouvée');
}
```

#### 3. Comparer avec un Criminel Spécifique

```javascript
const formData = new FormData();
formData.append('image', photoFile);
formData.append('criminel_id', 123);
formData.append('seuil_confiance', 0.6);

const response = await fetch(
  'http://localhost:8000/api/biometrie/reconnaissance-faciale/comparer_avec_criminel/',
  {
    method: 'POST',
    headers: {
      'Authorization': `Bearer ${token}`
    },
    body: formData
  }
);

const resultat = await response.json();

if (resultat.correspondance_valide) {
  console.log(`Correspondance confirmée avec score moyen: ${resultat.score_moyen}`);
} else {
  console.log('Pas de correspondance');
}
```

#### 4. Suppression Sécurisée

```javascript
const response = await fetch(
  'http://localhost:8000/api/biometrie/photos/45/supprimer_securise/',
  {
    method: 'POST',
    headers: {
      'Authorization': `Bearer ${token}`,
      'Content-Type': 'application/json'
    },
    body: JSON.stringify({
      confirmation: 'CONFIRMER',
      raison: 'Photo de mauvaise qualité - Remplacée par une meilleure photo'
    })
  }
);

if (response.ok) {
  console.log('Photo supprimée avec succès');
  console.log('Action enregistrée dans l\'historique d\'audit');
}
```

#### 5. Consulter l'Historique

```javascript
// Historique d'un criminel
const response = await fetch(
  'http://localhost:8000/api/biometrie/historique/par_criminel/?criminel_id=123&limite=50',
  {
    headers: {
      'Authorization': `Bearer ${token}`
    }
  }
);

const historique = await response.json();

historique.forEach(entree => {
  console.log(`${entree.date_action}: ${entree.action_display} par ${entree.effectue_par_nom}`);
  console.log(`Description: ${entree.description}`);
});
```

### Python (Requests)

#### 1. Créer un Profil

```python
import requests

url = 'http://localhost:8000/api/biometrie/photos/'
headers = {'Authorization': f'Bearer {token}'}

files = {'image': open('photo.jpg', 'rb')}
data = {
    'criminel': 123,
    'type_photo': 'face',
    'qualite': 85,
    'est_principale': True
}

response = requests.post(url, headers=headers, files=files, data=data)
photo = response.json()

print(f"Photo créée avec ID: {photo['id']}")
print(f"Encodage généré: {len(json.loads(photo['encodage_facial']))} nombres")
```

#### 2. Recherche Faciale

```python
url = 'http://localhost:8000/api/biometrie/reconnaissance-faciale/rechercher/'
headers = {'Authorization': f'Bearer {token}'}

files = {'image': open('suspect.jpg', 'rb')}
data = {
    'seuil_confiance': 0.6,
    'limite_resultats': 10
}

response = requests.post(url, headers=headers, files=files, data=data)
resultats = response.json()

if resultats['succes']:
    meilleure = resultats['meilleure_correspondance']
    if meilleure:
        print(f"Correspondance trouvée: {meilleure['criminel_nom']}")
        print(f"Score: {meilleure['score_correspondance']:.2%}")
    else:
        print("Aucune correspondance")
```

### cURL

#### 1. Créer une Photo

```bash
curl -X POST http://localhost:8000/api/biometrie/photos/ \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -F "criminel=123" \
  -F "type_photo=face" \
  -F "image=@photo.jpg" \
  -F "qualite=85" \
  -F "est_principale=true"
```

#### 2. Recherche Faciale

```bash
curl -X POST http://localhost:8000/api/biometrie/reconnaissance-faciale/rechercher/ \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -F "image=@suspect.jpg" \
  -F "seuil_confiance=0.6" \
  -F "limite_resultats=10"
```

#### 3. Suppression Sécurisée

```bash
curl -X POST http://localhost:8000/api/biometrie/photos/45/supprimer_securise/ \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "confirmation": "CONFIRMER",
    "raison": "Photo obsolète"
  }'
```

---

## 📈 Monitoring et Performance

### Métriques Disponibles

#### Endpoint Statistiques Globales
```http
GET /api/biometrie/statistiques/
```

```json
{
  "total_photos": 15234,
  "total_empreintes": 8765,
  "total_scans": 2345,
  "scans_reussis": 2123,
  "scans_echoues": 222,
  "taux_reussite": 90.53,
  "temps_moyen_scan": 2.34
}
```

### Performance de la Reconnaissance Faciale

**Temps moyens observés :**
- Génération encodage : ~0.1s par photo
- Comparaison : ~0.001s par paire
- Recherche BD (1000 photos) : ~1-2s
- Recherche BD (10000 photos) : ~10-15s

**Optimisations recommandées :**
- Indexation sur `encodage_facial NOT NULL`
- Filtrage par `est_active=True`
- Utilisation de `select_related`
- Cache Redis pour encodages fréquents

---

## 🔧 Dépannage

### Problèmes Courants

#### 1. Aucun visage détecté
**Cause :** Photo de mauvaise qualité ou angle incorrect
**Solution :** 
- Utiliser une photo face caméra
- Éclairage suffisant
- Résolution minimum 640x480px

#### 2. Score de correspondance faible
**Cause :** Changement d'apparence, angle différent
**Solution :**
- Ajouter plusieurs photos (face, profils)
- Utiliser des photos récentes
- Améliorer la qualité des photos

#### 3. Erreur permission denied
**Cause :** Rôle ou permission insuffisant
**Solution :**
- Vérifier les permissions Django
- Vérifier le rôle de l'utilisateur
- Contacter l'administrateur

#### 4. Temps de recherche trop long
**Cause :** Trop de photos dans la BD
**Solution :**
- Désactiver les photos obsolètes
- Utiliser des filtres de pré-sélection
- Optimiser les index BD

---

## 📚 Références

- **face_recognition** : https://github.com/ageitgey/face_recognition
- **Django REST Framework** : https://www.django-rest-framework.org/
- **Documentation API complète** : http://localhost:8000/api/docs/

---

## ✅ Checklist de Mise en Production

- [ ] Migrations BD appliquées
- [ ] Permissions configurées par rôle
- [ ] Tests unitaires passés
- [ ] Tests d'intégration validés
- [ ] Monitoring activé
- [ ] Logs configurés
- [ ] Backup automatique activé
- [ ] Documentation à jour
- [ ] Formation utilisateurs effectuée
- [ ] Plan de reprise après incident défini

---

**Version:** 1.0.0  
**Date:** 2025-01-25  
**Auteur:** Équipe Technique Gendarmerie Nationale

