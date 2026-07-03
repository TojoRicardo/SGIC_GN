# 🔥 Guide API - DONNÉES RÉELLES

Ce guide utilise **VOS FICHES CRIMINELLES RÉELLES** du système existant !

---

## ✅ Avantages des Données Réelles

- ✅ Utilise directement `CriminalFicheCriminelle`
- ✅ Pas besoin de créer/importer de nouvelles données
- ✅ Analyses en temps réel sur vos données existantes
- ✅ Compatible avec votre système actuel

---

## 🔗 Base URL

```
http://localhost:8000/api/ai-analysis/real/
```

---

## 📊 Endpoints Disponibles

### 1️⃣ Évolution Mensuelle RÉELLE

**Endpoint:** `POST /api/ai-analysis/real/evolution_mensuelle/`

Analyse l'évolution mensuelle de vos **fiches criminelles réelles**.

**Body:**
```json
{
  "start_date": "2024-01-01",
  "end_date": "2024-03-31",
  "motif": "Vol",  
  "forecast_periods": 6
}
```

**Réponse:**
```json
{
  "success": true,
  "message": "✅ Analyse générée depuis les DONNÉES RÉELLES (CriminalFicheCriminelle)",
  "data": {
    "source": "DONNÉES RÉELLES - CriminalFicheCriminelle",
    "period": {
      "start": "2024-01-01",
      "end": "2024-03-31"
    },
    "statistics": {
      "total_fiches": 145,
      "moyenne_mensuelle": 48.3,
      "max_fiches": 62,
      "min_fiches": 35
    },
    "historical_data": [
      {
        "mois": "2024-01-01",
        "total_fiches": 35,
        "moyenne_mobile": 35.0
      }
    ],
    "forecasts": [
      {
        "mois": "2024-04-01",
        "prevision": 52.5,
        "intervalle_confiance": {
          "min": 42.0,
          "max": 63.0
        }
      }
    ],
    "trend": "hausse"
  }
}
```

---

### 2️⃣ Analyse par Motif d'Arrestation RÉEL

**Endpoint:** `POST /api/ai-analysis/real/par_motif/`

Analyse détaillée par **motif d'arrestation réel**.

**Body:**
```json
{
  "start_date": "2024-01-01",
  "end_date": "2024-03-31",
  "motifs": ["Vol", "Agression"]  // optionnel
}
```

**Réponse:**
```json
{
  "success": true,
  "message": "✅ Analyse générée depuis les MOTIFS D'ARRESTATION RÉELS",
  "data": {
    "source": "DONNÉES RÉELLES - Motifs d'arrestation",
    "motifs": [
      {
        "motif": "Vol à main armée",
        "statistics": {
          "total": 45,
          "moyenne_mensuelle": 15.0,
          "max_mensuel": 20,
          "min_mensuel": 10
        },
        "monthly_data": [...]
      }
    ],
    "comparison": {
      "plus_frequent": {
        "motif": "Vol à main armée",
        "total": 45
      },
      "moins_frequent": {
        "motif": "Fraude",
        "total": 8
      }
    }
  }
}
```

---

### 3️⃣ Répartition Géographique RÉELLE

**Endpoint:** `POST /api/ai-analysis/real/repartition_geo/`

Analyse la répartition géographique basée sur les **lieux d'arrestation réels**.

**Body:**
```json
{
  "start_date": "2024-01-01",
  "end_date": "2024-03-31",
  "regions": ["Alger", "Oran"],  // optionnel
  "include_heatmap": true
}
```

**Réponse:**
```json
{
  "success": true,
  "message": "✅ Analyse générée depuis les LIEUX D'ARRESTATION RÉELS",
  "data": {
    "source": "DONNÉES RÉELLES - Lieux d'arrestation",
    "total_fiches": 145,
    "nombre_lieux": 28,
    "distribution": [
      {
        "lieu": "Alger Centre",
        "total_fiches": 35,
        "latitude": 36.7538,
        "longitude": 3.0588
      }
    ],
    "heatmap_data": {
      "points": [
        {
          "lat": 36.7538,
          "lng": 3.0588,
          "intensity": 35
        }
      ],
      "bounds": {
        "north": 37.0,
        "south": 36.5,
        "east": 3.5,
        "west": 2.8,
        "center": {
          "lat": 36.7538,
          "lng": 3.0588
        }
      }
    }
  }
}
```

---

### 4️⃣ Activité Temps Réel RÉELLE

**Endpoint:** `POST /api/ai-analysis/real/activite_temps_reel/`

Analyse l'activité récente de vos **fiches criminelles**.

**Body:**
```json
{
  "time_window": 24  // heures
}
```

**Réponse:**
```json
{
  "success": true,
  "message": "✅ Analyse générée depuis l'ACTIVITÉ RÉCENTE RÉELLE",
  "data": {
    "source": "DONNÉES RÉELLES - Activité récente",
    "time_window": 24,
    "period": {
      "start": "2024-03-31 10:00:00",
      "end": "2024-04-01 10:00:00"
    },
    "statistics": {
      "total_fiches_recentes": 12,
      "nombre_motifs_distincts": 5,
      "nombre_lieux_distincts": 8
    },
    "motif_activity": [
      {
        "motif_arrestation": "Vol",
        "count": 5
      }
    ],
    "lieu_activity": [
      {
        "lieu_arrestation": "Alger Centre",
        "count": 3
      }
    ],
    "anomalies": [
      {
        "type": "pic_activite",
        "valeur_actuelle": 12,
        "valeur_attendue": 4.5,
        "deviation_pct": 166.7,
        "severity": "medium",
        "description": "Pic d'activité détecté: +166.7% par rapport à la normale"
      }
    ]
  }
}
```

---

### 5️⃣ Statistiques Globales RÉELLES

**Endpoint:** `GET /api/ai-analysis/real/statistiques/`

Statistiques globales sur vos fiches criminelles.

**Réponse:**
```json
{
  "success": true,
  "message": "✅ Statistiques depuis les DONNÉES RÉELLES",
  "data": {
    "total_fiches": 1247,
    "fiches_recentes_7j": 28,
    "avec_motif_arrestation": 1156,
    "avec_lieu_arrestation": 1098,
    "par_statut": [
      {
        "statut_fiche__libelle": "Actif",
        "count": 856
      },
      {
        "statut_fiche__libelle": "Archivé",
        "count": 391
      }
    ],
    "par_niveau_danger": [
      {
        "niveau_danger": 2,
        "count": 520
      },
      {
        "niveau_danger": 3,
        "count": 385
      }
    ]
  }
}
```

---

## 💻 Exemples d'Utilisation

### JavaScript / React

```javascript
// 1. Évolution mensuelle
const analyseEvolution = async () => {
  const response = await fetch('http://localhost:8000/api/ai-analysis/real/evolution_mensuelle/', {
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
  console.log('Prévisions:', data.data.forecasts);
  // Afficher les graphiques avec data.data.historical_data
};

// 2. Statistiques globales
const getStatistiques = async () => {
  const response = await fetch('http://localhost:8000/api/ai-analysis/real/statistiques/', {
    headers: {
      'Authorization': 'Token YOUR_TOKEN'
    }
  });
  
  const data = await response.json();
  console.log('Total fiches:', data.data.total_fiches);
};

// 3. Heatmap géographique
const getHeatmap = async () => {
  const response = await fetch('http://localhost:8000/api/ai-analysis/real/repartition_geo/', {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
      'Authorization': 'Token YOUR_TOKEN'
    },
    body: JSON.stringify({
      start_date: '2024-01-01',
      end_date: '2024-03-31',
      include_heatmap: true
    })
  });
  
  const data = await response.json();
  const heatmapPoints = data.data.heatmap_data.points;
  // Afficher sur une carte (Leaflet, Google Maps, etc.)
};
```

---

### cURL

```bash
# 1. Évolution mensuelle
curl -X POST http://localhost:8000/api/ai-analysis/real/evolution_mensuelle/ \
  -H "Content-Type: application/json" \
  -d '{
    "start_date": "2024-01-01",
    "end_date": "2024-03-31",
    "forecast_periods": 6
  }'

# 2. Analyse par motif
curl -X POST http://localhost:8000/api/ai-analysis/real/par_motif/ \
  -H "Content-Type: application/json" \
  -d '{
    "start_date": "2024-01-01",
    "end_date": "2024-03-31",
    "motifs": ["Vol", "Agression"]
  }'

# 3. Répartition géographique
curl -X POST http://localhost:8000/api/ai-analysis/real/repartition_geo/ \
  -H "Content-Type: application/json" \
  -d '{
    "start_date": "2024-01-01",
    "end_date": "2024-03-31",
    "include_heatmap": true
  }'

# 4. Activité temps réel
curl -X POST http://localhost:8000/api/ai-analysis/real/activite_temps_reel/ \
  -H "Content-Type: application/json" \
  -d '{"time_window": 24}'

# 5. Statistiques globales
curl -X GET http://localhost:8000/api/ai-analysis/real/statistiques/
```

---

## 🔧 Configuration

### Ajouter dans `backend_gn/settings.py`:

```python
INSTALLED_APPS = [
    # ... vos apps existantes ...
    'criminel',  # Déjà présent
    'ai_analysis',  # Ajouter cette ligne
]
```

### Ajouter dans `backend_gn/urls.py`:

```python
urlpatterns = [
    # ... vos routes existantes ...
    path('api/ai-analysis/', include('ai_analysis.urls')),
]
```

---

## 🎯 Différences avec les Routes Legacy

| Aspect | DONNÉES RÉELLES | Legacy (Demo) |
|--------|----------------|---------------|
| Source | `CriminalFicheCriminelle` | Modèle `Cas` séparé |
| Import | Pas besoin | Nécessite import CSV |
| Stockage | Calcul à la volée | Stocke dans DB |
| Champs | Motif, lieu_arrestation | Catégorie, lieu |
| Avantages | Données réelles, temps réel | Données de test isolées |

---

## ✅ Résumé des Endpoints RÉELS

```
POST   /api/ai-analysis/real/evolution_mensuelle/    - Évolution + Prévisions
POST   /api/ai-analysis/real/par_motif/              - Analyse par motif
POST   /api/ai-analysis/real/repartition_geo/        - Heatmap géographique
POST   /api/ai-analysis/real/activite_temps_reel/    - Détection d'anomalies
GET    /api/ai-analysis/real/statistiques/           - Stats globales
```

---

## 🚀 Pour Démarrer

1. **Pas besoin d'importer de données** - Utilise vos fiches existantes !
2. **Appliquer les migrations** (si pas déjà fait) :
   ```bash
   cd backend_gn
   python manage.py migrate
   ```
3. **Lancer le serveur** :
   ```bash
   python manage.py runserver
   ```
4. **Tester l'API** :
   ```bash
   curl -X GET http://localhost:8000/api/ai-analysis/real/statistiques/
   ```

---

**🎉 Vos données criminelles réelles sont maintenant analysées avec l'IA ! 🚀**

