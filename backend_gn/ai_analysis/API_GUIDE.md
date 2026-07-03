# 📡 Guide API ai_analysis - CRUD + IA

Ce guide décrit toutes les fonctionnalités CRUD et IA disponibles dans l'application `ai_analysis`.

---

## 🔗 Base URL

```
http://localhost:8000/api/ai-analysis/
```

---

## 1️⃣ CAS - CRUD Complet

### 📋 Lister / Créer des Cas

#### `GET /api/ai-analysis/cas/`
Liste tous les cas avec filtres optionnels.

**Paramètres de requête (optionnels):**
- `categorie` - Filtrer par catégorie
- `statut` - Filtrer par statut (ouvert/fermé)
- `start_date` - Date de début (YYYY-MM-DD)
- `end_date` - Date de fin (YYYY-MM-DD)
- `lieu` - Recherche partielle dans le lieu

**Exemple:**
```bash
curl -X GET "http://localhost:8000/api/ai-analysis/cas/?categorie=Vol&statut=ouvert"
```

**Réponse:**
```json
[
  {
    "id": 1,
    "date": "2024-01-15",
    "categorie": "Vol",
    "lieu": "Alger Centre",
    "description": "Vol de véhicule",
    "statut": "ouvert"
  }
]
```

#### `POST /api/ai-analysis/cas/`
Créer un nouveau cas.

**Body:**
```json
{
  "date": "2024-04-01",
  "categorie": "Vol",
  "lieu": "Oran Ville",
  "description": "Vol à la tire",
  "statut": "ouvert"
}
```

---

### 🔍 Détails / Modifier / Supprimer un Cas

#### `GET /api/ai-analysis/cas/{id}/`
Récupérer un cas spécifique.

```bash
curl -X GET "http://localhost:8000/api/ai-analysis/cas/1/"
```

#### `PUT /api/ai-analysis/cas/{id}/`
Modifier un cas complet.

```bash
curl -X PUT "http://localhost:8000/api/ai-analysis/cas/1/" \
  -H "Content-Type: application/json" \
  -d '{
    "date": "2024-01-15",
    "categorie": "Vol",
    "lieu": "Alger Centre",
    "description": "Vol de véhicule - Résolu",
    "statut": "fermé"
  }'
```

#### `PATCH /api/ai-analysis/cas/{id}/`
Modifier partiellement un cas.

```bash
curl -X PATCH "http://localhost:8000/api/ai-analysis/cas/1/" \
  -H "Content-Type: application/json" \
  -d '{"statut": "fermé"}'
```

#### `DELETE /api/ai-analysis/cas/{id}/`
Supprimer un cas.

```bash
curl -X DELETE "http://localhost:8000/api/ai-analysis/cas/1/"
```

---

## 2️⃣ ÉVOLUTION MENSUELLE - CRUD + IA

### `GET /api/ai-analysis/evolution_mensuelle/`
Voir l'évolution mensuelle stockée.

**Paramètres:**
- `start_month` - Mois de début (YYYY-MM-DD)
- `end_month` - Mois de fin (YYYY-MM-DD)

**Exemple:**
```bash
curl -X GET "http://localhost:8000/api/ai-analysis/evolution_mensuelle/?start_month=2024-01-01&end_month=2024-03-01"
```

**Réponse:**
```json
[
  {
    "id": 1,
    "mois": "2024-01-01",
    "total_cas": 45,
    "moyenne_cas": 45.0
  },
  {
    "id": 2,
    "mois": "2024-02-01",
    "total_cas": 52,
    "moyenne_cas": 48.5
  }
]
```

### `POST /api/ai-analysis/evolution_mensuelle/`
Générer l'évolution mensuelle avec prévisions IA.

**Body:**
```json
{
  "start_date": "2024-01-01",
  "end_date": "2024-03-31",
  "category": "Vol",
  "forecast_periods": 6
}
```

**Réponse:**
```json
{
  "success": true,
  "message": "Évolution mensuelle calculée avec succès",
  "data": {
    "period": {
      "start": "2024-01-01",
      "end": "2024-03-31"
    },
    "statistics": {
      "total_cas": 45,
      "moyenne_mensuelle": 15.0,
      "max_cas": 18,
      "min_cas": 12
    },
    "historical_data": [...],
    "forecasts": [
      {
        "mois": "2024-04-01",
        "prevision": 19.2,
        "intervalle_confiance": {
          "min": 15.4,
          "max": 23.0
        }
      }
    ],
    "trend": "hausse"
  }
}
```

### `DELETE /api/ai-analysis/evolution_mensuelle/?mois=YYYY-MM-DD`
Supprimer une évolution mensuelle.

---

## 3️⃣ ÉVOLUTION DÉTAILLÉE - CRUD + IA

### `GET /api/ai-analysis/evolution_detaillee/`
Voir l'évolution détaillée par catégorie.

**Paramètres:**
- `categorie` - Filtrer par catégorie
- `mois` - Filtrer par mois (YYYY-MM-DD)

**Exemple:**
```bash
curl -X GET "http://localhost:8000/api/ai-analysis/evolution_detaillee/?categorie=Vol"
```

### `POST /api/ai-analysis/evolution_detaillee/`
Générer l'analyse détaillée par catégorie.

**Body:**
```json
{
  "start_date": "2024-01-01",
  "end_date": "2024-03-31",
  "categories": ["Vol", "Agression", "Cambriolage"]
}
```

**Réponse:**
```json
{
  "success": true,
  "message": "Analyse détaillée calculée avec succès",
  "data": {
    "categories": [
      {
        "categorie": "Vol",
        "statistics": {
          "total": 45,
          "moyenne_mensuelle": 15.0
        },
        "monthly_data": [...],
        "trend": {
          "direction": "hausse",
          "slope": 1.2
        }
      }
    ],
    "comparison": {
      "plus_frequente": {
        "categorie": "Vol",
        "total": 45
      },
      "categories_en_hausse": ["Vol", "Agression"],
      "categories_en_baisse": ["Fraude"]
    }
  }
}
```

---

## 4️⃣ RÉPARTITION GÉOGRAPHIQUE - CRUD + IA

### `GET /api/ai-analysis/repartition_geo/`
Voir la répartition géographique.

**Paramètres:**
- `lieu` - Recherche partielle dans le lieu
- `top_n` - Limiter aux N premiers lieux

**Exemple:**
```bash
curl -X GET "http://localhost:8000/api/ai-analysis/repartition_geo/?top_n=10"
```

### `POST /api/ai-analysis/repartition_geo/`
Générer l'analyse géospatiale avec heatmap.

**Body:**
```json
{
  "date": "2024-03-01",
  "regions": ["Alger", "Oran"],
  "include_heatmap": true
}
```

**Réponse:**
```json
{
  "success": true,
  "message": "Analyse géospatiale calculée avec succès",
  "data": {
    "date": "2024-03-01",
    "total_cas": 18,
    "nombre_lieux": 12,
    "distribution": [
      {
        "lieu": "Alger Centre",
        "total_cas": 5,
        "latitude": 36.7538,
        "longitude": 3.0588
      }
    ],
    "heatmap_data": {
      "points": [
        {
          "lat": 36.7538,
          "lng": 3.0588,
          "intensity": 5
        }
      ],
      "bounds": {...}
    },
    "zones_risque": [...]
  }
}
```

### `DELETE /api/ai-analysis/repartition_geo/?lieu=NomLieu`
Supprimer une répartition géographique.

---

## 5️⃣ ACTIVITÉ TEMPS RÉEL - CRUD + IA

### `GET /api/ai-analysis/activite_temps_reel/`
Voir toutes les activités temps réel.

**Paramètres:**
- `anomalie` - Filtrer les anomalies (true/false)
- `categorie` - Filtrer par catégorie
- `last_hours` - Dernières N heures

**Exemple:**
```bash
curl -X GET "http://localhost:8000/api/ai-analysis/activite_temps_reel/?anomalie=true&last_hours=24"
```

### `POST /api/ai-analysis/activite_temps_reel/`
Analyser et détecter les anomalies en temps réel.

**Body:**
```json
{
  "time_window": 24,
  "min_severity": "medium"
}
```

**Réponse:**
```json
{
  "success": true,
  "message": "Analyse temps réel effectuée avec succès",
  "data": {
    "time_window": 24,
    "statistics": {
      "total_cas_recents": 25,
      "nombre_anomalies": 3
    },
    "anomalies": [
      {
        "type": "category",
        "categorie": "Vol",
        "valeur_actuelle": 12,
        "valeur_attendue": 5.0,
        "deviation_pct": 140.0,
        "severity": "high",
        "description": "Activité anormale détectée"
      }
    ],
    "alert_level": "high"
  }
}
```

### `DELETE /api/ai-analysis/activite_temps_reel/?id={id}`
Supprimer un événement temps réel.

---

## 🔐 Authentification

Toutes les routes nécessitent une authentification.

**Headers requis:**
```
Authorization: Token <votre_token>
```

Ou utilisez l'authentification par session Django.

---

## 📊 Exemples d'Utilisation Frontend (JavaScript)

### Créer un nouveau cas

```javascript
const createCas = async (casData) => {
  const response = await fetch('http://localhost:8000/api/ai-analysis/cas/', {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
      'Authorization': 'Token YOUR_TOKEN'
    },
    body: JSON.stringify(casData)
  });
  
  return await response.json();
};

// Utilisation
await createCas({
  date: '2024-04-01',
  categorie: 'Vol',
  lieu: 'Alger',
  description: 'Nouveau cas',
  statut: 'ouvert'
});
```

### Générer l'évolution mensuelle

```javascript
const getMonthlyEvolution = async () => {
  const response = await fetch('http://localhost:8000/api/ai-analysis/evolution_mensuelle/', {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
      'Authorization': 'Token YOUR_TOKEN'
    },
    body: JSON.stringify({
      start_date: '2024-01-01',
      end_date: '2024-03-31',
      forecast_periods: 6
    })
  });
  
  const data = await response.json();
  
  if (data.success) {
    console.log('Évolution:', data.data);
    // Utiliser data.data.forecasts pour afficher les graphiques
  }
};
```

### Détecter les anomalies temps réel

```javascript
const detectAnomalies = async () => {
  const response = await fetch('http://localhost:8000/api/ai-analysis/activite_temps_reel/', {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
      'Authorization': 'Token YOUR_TOKEN'
    },
    body: JSON.stringify({
      time_window: 24,
      min_severity: 'medium'
    })
  });
  
  const data = await response.json();
  
  if (data.data.anomalies.length > 0) {
    console.log('Anomalies détectées:', data.data.anomalies);
    // Afficher des alertes
  }
};
```

---

## ✅ Codes de Statut HTTP

| Code | Signification |
|------|---------------|
| 200 | Succès (GET, PUT, DELETE) |
| 201 | Créé avec succès (POST) |
| 400 | Requête invalide |
| 401 | Non authentifié |
| 403 | Non autorisé |
| 404 | Ressource non trouvée |
| 500 | Erreur serveur |

---

## 🧪 Tests avec cURL

```bash
# 1. Créer un cas
curl -X POST http://localhost:8000/api/ai-analysis/cas/ \
  -H "Content-Type: application/json" \
  -d '{"date":"2024-04-01","categorie":"Vol","lieu":"Alger","statut":"ouvert"}'

# 2. Lister les cas
curl -X GET http://localhost:8000/api/ai-analysis/cas/

# 3. Générer l'évolution mensuelle
curl -X POST http://localhost:8000/api/ai-analysis/evolution_mensuelle/ \
  -H "Content-Type: application/json" \
  -d '{"start_date":"2024-01-01","end_date":"2024-03-31","forecast_periods":6}'

# 4. Analyser la répartition géographique
curl -X POST http://localhost:8000/api/ai-analysis/repartition_geo/ \
  -H "Content-Type: application/json" \
  -d '{"date":"2024-03-01","include_heatmap":true}'

# 5. Détecter les anomalies
curl -X POST http://localhost:8000/api/ai-analysis/activite_temps_reel/ \
  -H "Content-Type: application/json" \
  -d '{"time_window":24,"min_severity":"medium"}'
```

---

## 🎯 Résumé des Endpoints

| Endpoint | Méthode | Description |
|----------|---------|-------------|
| `/cas/` | GET | Liste tous les cas |
| `/cas/` | POST | Créer un cas |
| `/cas/{id}/` | GET | Détails d'un cas |
| `/cas/{id}/` | PUT/PATCH | Modifier un cas |
| `/cas/{id}/` | DELETE | Supprimer un cas |
| `/evolution_mensuelle/` | GET | Voir l'évolution |
| `/evolution_mensuelle/` | POST | Générer l'évolution + prévisions |
| `/evolution_detaillee/` | GET | Voir les détails |
| `/evolution_detaillee/` | POST | Analyser par catégorie |
| `/repartition_geo/` | GET | Voir la répartition |
| `/repartition_geo/` | POST | Générer heatmap |
| `/activite_temps_reel/` | GET | Voir les activités |
| `/activite_temps_reel/` | POST | Détecter anomalies |

---

**🎉 Toutes les fonctionnalités CRUD + IA sont disponibles !**

