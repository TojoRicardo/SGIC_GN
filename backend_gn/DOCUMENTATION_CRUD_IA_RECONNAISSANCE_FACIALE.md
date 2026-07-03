# 📋 DOCUMENTATION CRUD - MODULE IA RECONNAISSANCE FACIALE

## 📑 Table des Matières
1. [Vue d'ensemble](#vue-densemble)
2. [Architecture](#architecture)
3. [CREATE - Créer Analyse](#create---créer-analyse)
4. [READ - Consulter Analyses](#read---consulter-analyses)
5. [UPDATE - Modifier Analyses](#update---modifier-analyses)
6. [DELETE - Supprimer Analyses](#delete---supprimer-analyses)
7. [Reconnaissance Faciale IA](#reconnaissance-faciale-ia)
8. [Prédictions et Patterns](#prédictions-et-patterns)
9. [Endpoints Disponibles](#endpoints-disponibles)
10. [Exemples d'Utilisation](#exemples-dutilisation)

---

## 🎯 Vue d'ensemble

Le module IA fournit des fonctionnalités avancées d'intelligence artificielle pour :
- 🔍 **Reconnaissance faciale** automatique avec OpenCV et face_recognition
- 📊 **Analyses prédictives** (risque de récidive, zones à risque, etc.)
- 🔗 **Détection de patterns** et corrélations criminelles
- 📈 **Statistiques et visualisations** basées sur l'IA

---

## 🏗️ Architecture

### Modèles de Données

#### 1. **IAReconnaissanceFaciale**
Stocke les résultats des analyses de reconnaissance faciale.

```python
{
    "id": 1,
    "image_analysee": "ia/reconnaissance/photo.jpg",
    "criminel_identifie": 123,
    "score_confiance": 85.5,
    "date_analyse": "2024-01-15T14:30:00Z",
    "analyse_par": 12,
    "statut": "correspondance_trouvee" | "aucune_correspondance" | "en_attente"
}
```

#### 2. **IAMatchBiometrique**
Correspondances biométriques détectées automatiquement.

```python
{
    "id": 1,
    "type_match": "visage" | "empreinte",
    "criminel_source": 123,
    "criminel_correspondant": 456,
    "pourcentage_similarite": 92.5,
    "date_detection": "2024-01-15T14:30:00Z",
    "valide_par": 12,
    "statut_validation": "en_attente" | "valide" | "rejete"
}
```

#### 3. **IAPrediction**
Prédictions basées sur l'IA.

```python
{
    "id": 1,
    "uuid": "550e8400-e29b-41d4-a716-446655440000",
    "fiche_criminelle": 123,
    "type_prediction": "recidive" | "zone_risque" | "profil_dangerosite" | "association_criminelle",
    "resultat_prediction": {...},
    "score_confiance": 78.5,
    "date_generation": "2024-01-15T14:30:00Z",
    "genere_par": 12,
    "observations": "..."
}
```

#### 4. **IAPattern**
Schémas criminels détectés.

```python
{
    "id": 1,
    "uuid": "550e8400-e29b-41d4-a716-446655440000",
    "nom_pattern": "Cambriolages nocturnes Zone Nord",
    "description": "...",
    "type_pattern": "modus_operandi" | "zone_criminelle" | "periode" | "profil",
    "frequence": 15,
    "niveau_risque": 85.0,
    "donnees_sources": {...},
    "date_detection": "2024-01-15T14:30:00Z",
    "detecte_par": 12
}
```

#### 5. **IACorrelation**
Corrélations entre entités criminelles.

```python
{
    "id": 1,
    "uuid": "550e8400-e29b-41d4-a716-446655440000",
    "criminels": [123, 456, 789],
    "infractions": [1, 2, 3],
    "pattern_associe": 1,
    "type_correlation": "lieu" | "temps" | "modus_operandi" | "complice" | "profil",
    "degre_correlation": 88.0,
    "resume": "...",
    "date_detection": "2024-01-15T14:30:00Z",
    "analyse_par": 12
}
```

---

## ✏️ CREATE - Créer Analyse

### 1. Reconnaissance Faciale

#### Endpoint
```http
POST /api/ia/reconnaissance/
```

#### Request
```javascript
// FormData (multipart/form-data)
const formData = new FormData();
formData.append('image', fileInput.files[0]);
formData.append('criminel_id', '123'); // Optionnel - pour comparaison ciblée
```

#### Processus Automatique

1. **Upload de l'image**
2. **Détection des visages** (face_recognition)
3. **Génération des encodages** (128 nombres par visage)
4. **Comparaison avec la BD** (tous les criminels ou un seul)
5. **Calcul des scores de confiance**
6. **Dessin des rectangles** sur l'image
7. **Enregistrement dans IAReconnaissanceFaciale**

#### Response
```json
{
  "success": true,
  "visages_detectes": 1,
  "correspondances": [
    {
      "criminel_id": 123,
      "numero_fiche": "2024-001234",
      "nom_complet": "DUPONT Jean",
      "score_confiance": 87.5,
      "distance": 0.125,
      "photo_reference": "http://localhost:8000/media/biometrie/photos/photo_45.jpg"
    }
  ],
  "image_traitee": "<base64_encoded_image_with_rectangles>"
}
```

### 2. Créer une Prédiction

#### Endpoint
```http
POST /api/ia/prediction/
```

#### Request
```json
{
  "criminel_id": 123,
  "type": "recidive"
}
```

#### Types de Prédiction
- **recidive** : Risque de récidive
- **zone_risque** : Zones géographiques à risque
- **dangerosite** : Profil de dangerosité
- **association** : Probabilité d'association criminelle

#### Response
```json
{
  "success": true,
  "criminel_id": 123,
  "type_prediction": "recidive",
  "risque_recidive": 78.5,
  "facteurs_risque": [
    "Antécédents multiples",
    "Jeune âge",
    "Absence de réinsertion"
  ],
  "recommandations": [
    "Surveillance renforcée",
    "Programme de réinsertion"
  ],
  "date_analyse": "2024-01-15T14:30:00Z"
}
```

### 3. Créer un Pattern

#### Endpoint
```http
POST /api/ia/patterns-db/
```

#### Request
```json
{
  "nom_pattern": "Cambriolages nocturnes Zone Nord",
  "description": "Série de cambriolages entre 22h et 4h",
  "type_pattern": "modus_operandi",
  "frequence": 15,
  "niveau_risque": 85.0,
  "donnees_sources": {
    "zone": "Nord",
    "horaires": "22h-4h",
    "nb_cas": 15
  },
  "detecte_par": 12
}
```

---

## 👁️ READ - Consulter Analyses

### 1. Lister les Reconnaissances Faciales

#### Endpoint
```http
GET /api/ia/reconnaissance-faciale/
```

#### Filtres Disponibles
```http
GET /api/ia/reconnaissance-faciale/?statut=correspondance_trouvee
GET /api/ia/reconnaissance-faciale/par_criminel/?criminel_id=123
GET /api/ia/reconnaissance-faciale/par_statut/?statut=en_attente
```

#### Response
```json
[
  {
    "id": 1,
    "image_analysee": "http://localhost:8000/media/ia/reconnaissance/photo.jpg",
    "criminel_identifie": 123,
    "criminel_identifie_details": {
      "id": 123,
      "numero_fiche": "2024-001234",
      "nom": "DUPONT",
      "prenom": "Jean"
    },
    "score_confiance": 87.5,
    "date_analyse": "2024-01-15T14:30:00Z",
    "analyse_par": 12,
    "analyse_par_details": {
      "username": "agent.martin",
      "nom": "MARTIN",
      "prenom": "Pierre"
    },
    "statut": "correspondance_trouvee"
  }
]
```

### 2. Lister les Prédictions

#### Endpoint
```http
GET /api/ia/prediction/
GET /api/ia/prediction/?criminel_id=123
GET /api/ia/prediction/?type=recidive
```

#### Response
```json
{
  "success": true,
  "predictions": [
    {
      "id": 1,
      "uuid": "550e8400-e29b-41d4-a716-446655440000",
      "criminel_id": 123,
      "numero_fiche": "2024-001234",
      "type_prediction": "recidive",
      "score_confiance": 78.5,
      "date_generation": "2024-01-15T14:30:00Z",
      "resultat": {
        "risque_recidive": 78.5,
        "facteurs_risque": [...]
      }
    }
  ],
  "count": 1
}
```

### 3. Lister les Matches Biométriques

#### Endpoint
```http
GET /api/ia/matches-biometriques/
GET /api/ia/matches-biometriques/par_type/?type=visage
GET /api/ia/matches-biometriques/en_attente/
GET /api/ia/matches-biometriques/par_criminel/?criminel_id=123
```

#### Response
```json
[
  {
    "id": 1,
    "type_match": "visage",
    "criminel_source": 123,
    "criminel_source_details": {...},
    "criminel_correspondant": 456,
    "criminel_correspondant_details": {...},
    "pourcentage_similarite": 92.5,
    "date_detection": "2024-01-15T14:30:00Z",
    "valide_par": null,
    "statut_validation": "en_attente"
  }
]
```

### 4. Lister les Patterns

#### Endpoint
```http
GET /api/ia/patterns-db/
GET /api/ia/patterns-db/par_type/?type=modus_operandi
GET /api/ia/patterns-db/risques_eleves/?seuil=70
GET /api/ia/patterns-db/plus_frequents/?limite=10
```

### 5. Lister les Corrélations

#### Endpoint
```http
GET /api/ia/correlations-db/
GET /api/ia/correlations-db/par_type/?type=complice
GET /api/ia/correlations-db/par_criminel/?criminel_id=123
GET /api/ia/correlations-db/degre_eleve/?seuil=75
```

### 6. Analyses en Temps Réel

#### Endpoint - Patterns Analysis
```http
GET /api/ia/patterns/?type=global&periode=365
GET /api/ia/patterns/?type=temporel
GET /api/ia/patterns/?type=geographique
GET /api/ia/patterns/?type=statistiques
```

#### Response
```json
{
  "success": true,
  "type_analyse": "global",
  "periode_jours": 365,
  "correlations": {
    "lieu": [
      {
        "lieu": "Paris 18ème",
        "nb_criminels": 15,
        "degre_correlation": 85.0
      }
    ],
    "temps": [...],
    "modus": [...]
  },
  "statistiques": {
    "total_criminels_analyses": 150,
    "total_infractions_analysees": 456
  }
}
```

---

## ✏️ UPDATE - Modifier Analyses

### 1. Valider une Reconnaissance Faciale

#### Endpoint
```http
PATCH /api/ia/reconnaissance-faciale/{id}/valider/
```

#### Response
```json
{
  "id": 1,
  "statut": "correspondance_trouvee",
  "date_analyse": "2024-01-15T14:30:00Z"
}
```

### 2. Rejeter une Reconnaissance Faciale

#### Endpoint
```http
PATCH /api/ia/reconnaissance-faciale/{id}/rejeter/
```

### 3. Valider un Match Biométrique

#### Endpoint
```http
PATCH /api/ia/matches-biometriques/{id}/valider/
```

#### Response
```json
{
  "id": 1,
  "statut_validation": "valide",
  "valide_par": 12,
  "valide_par_details": {
    "username": "agent.martin",
    "nom": "MARTIN"
  }
}
```

### 4. Rejeter un Match Biométrique

#### Endpoint
```http
PATCH /api/ia/matches-biometriques/{id}/rejeter/
```

### 5. Mettre à jour une Prédiction

#### Endpoint
```http
PUT /api/ia/predictions-db/{id}/
PATCH /api/ia/predictions-db/{id}/
```

#### Request
```json
{
  "observations": "Observation mise à jour après analyse approfondie",
  "score_confiance": 82.0
}
```

---

## 🗑️ DELETE - Supprimer Analyses

### 1. Supprimer une Reconnaissance Faciale

#### Endpoint
```http
DELETE /api/ia/reconnaissance-faciale/{id}/
```

#### Response
```http
204 No Content
```

### 2. Supprimer un Match Biométrique

#### Endpoint
```http
DELETE /api/ia/matches-biometriques/{id}/
```

### 3. Supprimer une Prédiction

#### Endpoint
```http
DELETE /api/ia/predictions-db/{id}/
```

### 4. Supprimer un Pattern

#### Endpoint
```http
DELETE /api/ia/patterns-db/{id}/
```

### 5. Supprimer une Corrélation

#### Endpoint
```http
DELETE /api/ia/correlations-db/{id}/
```

---

## 🔍 Reconnaissance Faciale IA

### Algorithme Utilisé

**Bibliothèques :**
- **face_recognition** : Encodage facial (128 dimensions)
- **OpenCV** : Traitement d'image et visualisation
- **NumPy** : Calculs matriciels

**Processus :**

1. **Détection des visages** (HOG ou CNN)
   ```python
   face_locations = face_recognition.face_locations(image, model='hog')
   ```

2. **Génération des encodages** (128 nombres)
   ```python
   face_encodings = face_recognition.face_encodings(image, face_locations)
   ```

3. **Comparaison** (distance euclidienne)
   ```python
   distance = face_recognition.face_distance([known_encoding], unknown_encoding)[0]
   score_confiance = (1 - distance) * 100
   ```

4. **Seuil de tolérance** : 0.6 (configurable)
   - Distance < 0.6 = Correspondance probable
   - Score > 40% = Match accepté

### Workflow Complet

```
┌─────────────────────────────────────────────┐
│  1. Upload Image                            │
│     POST /api/ia/reconnaissance/            │
└──────────────────┬──────────────────────────┘
                   │
                   ▼
┌─────────────────────────────────────────────┐
│  2. Détection des Visages                   │
│     - face_recognition.face_locations()     │
│     - Retourne positions (top,right,...)    │
└──────────────────┬──────────────────────────┘
                   │
                   ▼
┌─────────────────────────────────────────────┐
│  3. Génération Encodages                    │
│     - face_recognition.face_encodings()     │
│     - Vecteur de 128 nombres par visage    │
└──────────────────┬──────────────────────────┘
                   │
                   ▼
┌─────────────────────────────────────────────┐
│  4. Comparaison avec BD                     │
│     - Parcours de tous les criminels        │
│     - Calcul distance euclidienne           │
│     - Score = (1 - distance) * 100          │
└──────────────────┬──────────────────────────┘
                   │
                   ▼
┌─────────────────────────────────────────────┐
│  5. Tri par Score                           │
│     - Meilleure correspondance en premier   │
│     - Filtrage par seuil (60%)              │
└──────────────────┬──────────────────────────┘
                   │
                   ▼
┌─────────────────────────────────────────────┐
│  6. Visualisation                           │
│     - Dessin rectangles (OpenCV)            │
│     - Vert = Match, Rouge = Non             │
│     - Ajout texte (nom + score)             │
└──────────────────┬──────────────────────────┘
                   │
                   ▼
┌─────────────────────────────────────────────┐
│  7. Enregistrement Résultats                │
│     - IAReconnaissanceFaciale.create()      │
│     - Statut : correspondance_trouvee       │
└─────────────────────────────────────────────┘
```

### Performance

**Temps moyen (estimé) :**
- Détection : ~0.1s par image
- Encodage : ~0.1s par visage
- Comparaison : ~0.001s par criminel
- Total pour 1000 criminels : ~1-2s

**Précision :**
- **Score > 90%** : Correspondance très probable
- **Score 70-90%** : Correspondance probable (vérification manuelle)
- **Score < 70%** : Correspondance douteuse

---

## 📊 Prédictions et Patterns

### Types d'Analyses Prédictives

#### 1. **Risque de Récidive**

**Paramètres analysés :**
- Nombre d'antécédents
- Âge du criminel
- Type d'infractions
- Délai entre infractions
- Taux de récidive historique

**Score :**
- **0-30%** : Risque faible
- **30-70%** : Risque modéré
- **70-100%** : Risque élevé

#### 2. **Zone à Risque**

**Paramètres analysés :**
- Historique géographique
- Concentration d'infractions
- Déplacements du criminel
- Zones d'habitation/travail

#### 3. **Profil de Dangerosité**

**Paramètres analysés :**
- Violence des infractions
- Escalade criminelle
- Comportements agressifs
- Antécédents de violence

#### 4. **Association Criminelle**

**Paramètres analysés :**
- Infractions communes
- Localisations communes
- Périodes temporelles
- Réseaux sociaux

### Détection de Patterns

**Types de Patterns :**

1. **Modus Operandi**
   - Mode d'action similaire
   - Outils utilisés
   - Techniques d'effraction

2. **Zone Criminelle**
   - Concentration géographique
   - Quartiers ciblés
   - Trajets répétitifs

3. **Période Temporelle**
   - Horaires récurrents
   - Jours de la semaine
   - Saisons

4. **Profil Comportemental**
   - Type de victimes
   - Type de biens ciblés
   - Profil psychologique

---

## 🔌 Endpoints Disponibles

### Reconnaissance Faciale

| Méthode | Endpoint | Description |
|---------|----------|-------------|
| POST | `/api/ia/reconnaissance/` | Analyser un visage |
| GET | `/api/ia/reconnaissance-faciale/` | Lister analyses |
| GET | `/api/ia/reconnaissance-faciale/{id}/` | Détails analyse |
| PATCH | `/api/ia/reconnaissance-faciale/{id}/valider/` | Valider |
| PATCH | `/api/ia/reconnaissance-faciale/{id}/rejeter/` | Rejeter |
| GET | `/api/ia/reconnaissance-faciale/par_statut/` | Filtrer par statut |
| GET | `/api/ia/reconnaissance-faciale/par_criminel/` | Par criminel |
| PUT | `/api/ia/reconnaissance-faciale/{id}/` | Modifier |
| DELETE | `/api/ia/reconnaissance-faciale/{id}/` | Supprimer |

### Matches Biométriques

| Méthode | Endpoint | Description |
|---------|----------|-------------|
| GET | `/api/ia/matches-biometriques/` | Lister matches |
| POST | `/api/ia/matches-biometriques/` | Créer match |
| GET | `/api/ia/matches-biometriques/{id}/` | Détails match |
| GET | `/api/ia/matches-biometriques/en_attente/` | En attente |
| PATCH | `/api/ia/matches-biometriques/{id}/valider/` | Valider |
| PATCH | `/api/ia/matches-biometriques/{id}/rejeter/` | Rejeter |
| GET | `/api/ia/matches-biometriques/par_type/` | Par type |
| GET | `/api/ia/matches-biometriques/par_criminel/` | Par criminel |
| PUT | `/api/ia/matches-biometriques/{id}/` | Modifier |
| DELETE | `/api/ia/matches-biometriques/{id}/` | Supprimer |

### Prédictions

| Méthode | Endpoint | Description |
|---------|----------|-------------|
| POST | `/api/ia/prediction/` | Générer prédiction |
| GET | `/api/ia/prediction/` | Lister prédictions |
| GET | `/api/ia/predictions-db/` | CRUD prédictions |
| GET | `/api/ia/predictions-db/{id}/` | Détails |
| GET | `/api/ia/predictions-db/par_type/` | Par type |
| GET | `/api/ia/predictions-db/par_fiche/` | Par fiche |
| GET | `/api/ia/predictions-db/risques_eleves/` | Risques élevés |
| PUT | `/api/ia/predictions-db/{id}/` | Modifier |
| DELETE | `/api/ia/predictions-db/{id}/` | Supprimer |

### Patterns et Corrélations

| Méthode | Endpoint | Description |
|---------|----------|-------------|
| GET | `/api/ia/patterns/` | Analyser patterns |
| POST | `/api/ia/patterns/` | Lancer analyse |
| GET | `/api/ia/patterns-db/` | CRUD patterns |
| GET | `/api/ia/patterns-db/par_type/` | Par type |
| GET | `/api/ia/patterns-db/risques_eleves/` | Risques élevés |
| GET | `/api/ia/correlations-db/` | CRUD corrélations |
| GET | `/api/ia/correlations-db/par_type/` | Par type |
| GET | `/api/ia/correlations-db/statistiques/` | Statistiques |

### Statistiques

| Méthode | Endpoint | Description |
|---------|----------|-------------|
| GET | `/api/ia/statistiques/` | Stats globales IA |

---

## 💡 Exemples d'Utilisation

### JavaScript (Fetch API)

#### 1. Reconnaissance Faciale

```javascript
// Upload et analyse d'une photo
const analyserVisage = async (photoFile) => {
  const formData = new FormData();
  formData.append('image', photoFile);
  
  const response = await fetch('http://localhost:8000/api/ia/reconnaissance/', {
    method: 'POST',
    headers: {
      'Authorization': `Bearer ${token}`
    },
    body: formData
  });
  
  const resultat = await response.json();
  
  if (resultat.success && resultat.correspondances.length > 0) {
    console.log('Correspondance trouvée!');
    console.log('Criminel:', resultat.correspondances[0].nom_complet);
    console.log('Score:', resultat.correspondances[0].score_confiance + '%');
    
    // Afficher l'image avec rectangles
    document.getElementById('resultat').src = `data:image/jpeg;base64,${resultat.image_traitee}`;
  } else {
    console.log('Aucune correspondance');
  }
};
```

#### 2. Prédiction de Risque

```javascript
// Générer une prédiction de récidive
const predireRecidive = async (criminelId) => {
  const response = await fetch('http://localhost:8000/api/ia/prediction/', {
    method: 'POST',
    headers: {
      'Authorization': `Bearer ${token}`,
      'Content-Type': 'application/json'
    },
    body: JSON.stringify({
      criminel_id: criminelId,
      type: 'recidive'
    })
  });
  
  const resultat = await response.json();
  
  if (resultat.success) {
    console.log('Risque de récidive:', resultat.risque_recidive + '%');
    console.log('Facteurs de risque:', resultat.facteurs_risque);
    console.log('Recommandations:', resultat.recommandations);
  }
};
```

#### 3. Lister les Analyses en Attente

```javascript
// Récupérer les matches biométriques en attente de validation
const getMatchesEnAttente = async () => {
  const response = await fetch(
    'http://localhost:8000/api/ia/matches-biometriques/en_attente/',
    {
      headers: {
        'Authorization': `Bearer ${token}`
      }
    }
  );
  
  const matches = await response.json();
  
  matches.forEach(match => {
    console.log(`Match ${match.type_match}:`);
    console.log(`  Similarité: ${match.pourcentage_similarite}%`);
    console.log(`  Criminels: ${match.criminel_source} ↔ ${match.criminel_correspondant}`);
  });
};
```

#### 4. Valider un Match

```javascript
// Valider une correspondance biométrique
const validerMatch = async (matchId) => {
  const response = await fetch(
    `http://localhost:8000/api/ia/matches-biometriques/${matchId}/valider/`,
    {
      method: 'PATCH',
      headers: {
        'Authorization': `Bearer ${token}`
      }
    }
  );
  
  const resultat = await response.json();
  console.log('Match validé:', resultat);
};
```

#### 5. Analyser les Patterns

```javascript
// Obtenir une analyse globale des patterns
const analyserPatterns = async () => {
  const response = await fetch(
    'http://localhost:8000/api/ia/patterns/?type=global&periode=365',
    {
      headers: {
        'Authorization': `Bearer ${token}`
      }
    }
  );
  
  const analyse = await response.json();
  
  if (analyse.success) {
    console.log('Analyse des patterns:');
    console.log('Corrélations par lieu:', analyse.correlations.lieu);
    console.log('Corrélations temporelles:', analyse.correlations.temps);
    console.log('Modus operandi:', analyse.correlations.modus);
  }
};
```

### Python (Requests)

#### 1. Reconnaissance Faciale

```python
import requests

def analyser_visage(photo_path, token):
    url = 'http://localhost:8000/api/ia/reconnaissance/'
    headers = {'Authorization': f'Bearer {token}'}
    
    with open(photo_path, 'rb') as photo:
        files = {'image': photo}
        response = requests.post(url, headers=headers, files=files)
    
    resultat = response.json()
    
    if resultat.get('success') and resultat.get('correspondances'):
        for corr in resultat['correspondances']:
            print(f"Match trouvé: {corr['nom_complet']}")
            print(f"Score: {corr['score_confiance']}%")
            print(f"Numéro fiche: {corr['numero_fiche']}")
    else:
        print("Aucune correspondance")
    
    return resultat
```

#### 2. Prédiction

```python
def predire_risque(criminel_id, type_prediction, token):
    url = 'http://localhost:8000/api/ia/prediction/'
    headers = {
        'Authorization': f'Bearer {token}',
        'Content-Type': 'application/json'
    }
    data = {
        'criminel_id': criminel_id,
        'type': type_prediction
    }
    
    response = requests.post(url, headers=headers, json=data)
    resultat = response.json()
    
    if resultat.get('success'):
        print(f"Prédiction: {type_prediction}")
        print(f"Score: {resultat.get('risque_recidive', 'N/A')}")
    
    return resultat
```

### cURL

#### 1. Reconnaissance Faciale

```bash
curl -X POST http://localhost:8000/api/ia/reconnaissance/ \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -F "image=@photo.jpg"
```

#### 2. Prédiction

```bash
curl -X POST http://localhost:8000/api/ia/prediction/ \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "criminel_id": 123,
    "type": "recidive"
  }'
```

#### 3. Lister Analyses

```bash
curl http://localhost:8000/api/ia/reconnaissance-faciale/ \
  -H "Authorization: Bearer YOUR_TOKEN"
```

#### 4. Valider Match

```bash
curl -X PATCH http://localhost:8000/api/ia/matches-biometriques/1/valider/ \
  -H "Authorization: Bearer YOUR_TOKEN"
```

---

## 📈 Statistiques et Monitoring

### Endpoint Statistiques Globales

```http
GET /api/ia/statistiques/
```

### Response

```json
{
  "success": true,
  "statistiques": {
    "reconnaissance_faciale": {
      "total_analyses": 1543,
      "correspondances_trouvees": 987,
      "en_attente": 123
    },
    "predictions": {
      "total_predictions": 456,
      "par_type": {
        "recidive": 234,
        "zone_risque": 123,
        "profil_dangerosite": 67,
        "association_criminelle": 32
      }
    },
    "patterns": {
      "total_patterns": 78,
      "par_type": {
        "modus_operandi": 34,
        "zone_criminelle": 23,
        "periode": 12,
        "profil": 9
      }
    },
    "correlations": {
      "total_correlations": 234,
      "par_type": {
        "lieu": 89,
        "temps": 67,
        "modus_operandi": 45,
        "complice": 23,
        "profil": 10
      }
    }
  }
}
```

---

## 🔧 Configuration

### Paramètres IA

```python
# intelligence_artificielle/services/reconnaissance_faciale.py

class ReconnaissanceFacialeService:
    def __init__(self):
        self.tolerance = 0.6  # Seuil (plus bas = plus strict)
        self.model = "hog"    # 'hog' ou 'cnn'
```

**Modèles disponibles :**
- **HOG** (Histogram of Oriented Gradients) : Rapide, précision correcte
- **CNN** (Convolutional Neural Network) : Plus lent, meilleure précision

---

## ✅ Checklist d'Utilisation

### Pour une Reconnaissance Faciale

- [ ] Préparer une image de bonne qualité (face visible, bien éclairée)
- [ ] Upload via `/api/ia/reconnaissance/`
- [ ] Vérifier le nombre de visages détectés
- [ ] Analyser les correspondances et scores
- [ ] Valider ou rejeter les résultats
- [ ] Consulter l'image avec rectangles

### Pour une Prédiction

- [ ] Identifier le type de prédiction nécessaire
- [ ] Appeler `/api/ia/prediction/` avec le criminel_id
- [ ] Analyser les facteurs de risque
- [ ] Lire les recommandations
- [ ] Enregistrer/exporter les résultats

### Pour l'Analyse de Patterns

- [ ] Définir le type d'analyse (global, temporel, géographique)
- [ ] Spécifier la période (en jours)
- [ ] Appeler `/api/ia/patterns/`
- [ ] Examiner les corrélations détectées
- [ ] Identifier les patterns à risque élevé

---

## 🎯 Cas d'Usage Courants

### 1. Identifier un Suspect sur une Photo

```javascript
const identifierSuspect = async (photo) => {
  // 1. Upload et reconnaissance
  const resultat = await analyserVisage(photo);
  
  // 2. Si correspondance trouvée
  if (resultat.correspondances.length > 0) {
    const suspect = resultat.correspondances[0];
    
    // 3. Obtenir plus d'infos sur le criminel
    const fiche = await fetch(`/api/criminels/${suspect.criminel_id}/`);
    
    // 4. Enregistrer l'identification
    console.log('Suspect identifié:', suspect.nom_complet);
    console.log('Confiance:', suspect.score_confiance + '%');
    
    return suspect;
  }
  
  return null;
};
```

### 2. Workflow de Validation des Matches

```javascript
const workflowValidation = async () => {
  // 1. Récupérer matches en attente
  const matches = await getMatchesEnAttente();
  
  // 2. Pour chaque match
  for (const match of matches) {
    // Afficher à l'utilisateur
    const decision = await afficherPourValidation(match);
    
    // 3. Valider ou rejeter
    if (decision === 'valider') {
      await validerMatch(match.id);
    } else {
      await rejeterMatch(match.id);
    }
  }
};
```

### 3. Rapport d'Analyse Prédictive

```javascript
const genererRapportPredictif = async (criminelId) => {
  // 1. Générer toutes les prédictions
  const recidive = await predireRecidive(criminelId);
  const zoneRisque = await predireZoneRisque(criminelId);
  const dangerosite = await predireDangerosite(criminelId);
  
  // 2. Compiler le rapport
  const rapport = {
    criminel_id: criminelId,
    date_analyse: new Date().toISOString(),
    recidive: recidive,
    zone_risque: zoneRisque,
    dangerosite: dangerosite,
    score_global: (recidive.score + dangerosite.score) / 2
  };
  
  // 3. Exporter en PDF
  await exporterRapportPDF(rapport);
  
  return rapport;
};
```

---

**Version:** 1.0.0  
**Date:** 2025-01-25  
**Module:** Intelligence Artificielle - Reconnaissance Faciale  
**Auteur:** Équipe Technique Gendarmerie Nationale

