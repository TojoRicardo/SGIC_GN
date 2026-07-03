# ✅ AI Analysis - DONNÉES RÉELLES vs DEMO

## 🎯 Deux Modes Disponibles

Vous avez maintenant **2 modes d'utilisation** de l'application AI Analysis :

---

## 🔥 MODE 1 : DONNÉES RÉELLES (RECOMMANDÉ)

### ✅ Avantages
- Utilise directement `CriminalFicheCriminelle` (votre système existant)
- **Pas besoin d'importer de données**
- Analyse en temps réel
- Cohérent avec votre base de données actuelle

### 📍 Endpoints
```
POST /api/ai-analysis/real/evolution_mensuelle/
POST /api/ai-analysis/real/par_motif/
POST /api/ai-analysis/real/repartition_geo/
POST /api/ai-analysis/real/activite_temps_reel/
GET  /api/ai-analysis/real/statistiques/
```

### 📊 Exemple
```javascript
// Analyse directe sur vos fiches criminelles
fetch('http://localhost:8000/api/ai-analysis/real/evolution_mensuelle/', {
  method: 'POST',
  body: JSON.stringify({
    start_date: '2024-01-01',
    end_date: '2024-03-31'
  })
});

// Retourne : Analyse de vos fiches RÉELLES avec prévisions
```

### 📁 Fichiers
- `services/analyse_donnees_reelles.py` - Services IA
- `views_donnees_reelles.py` - API REST
- `urls_donnees_reelles.py` - Routes

---

## 🧪 MODE 2 : DONNÉES DEMO (Pour Tests)

### ✅ Avantages
- Modèle séparé `Cas` pour tests
- Isolation des données de test
- Import CSV possible

### 📍 Endpoints
```
GET/POST /api/ai-analysis/cas/
POST /api/ai-analysis/evolution_mensuelle/
POST /api/ai-analysis/evolution_detaillee/
POST /api/ai-analysis/repartition_geo/
POST /api/ai-analysis/activite_temps_reel/
```

### 📊 Exemple
```javascript
// Nécessite d'abord créer des cas de test
fetch('http://localhost:8000/api/ai-analysis/cas/', {
  method: 'POST',
  body: JSON.stringify({
    date: '2024-04-01',
    categorie: 'Vol',
    lieu: 'Alger',
    statut: 'ouvert'
  })
});

// Puis analyser
fetch('http://localhost:8000/api/ai-analysis/evolution_mensuelle/', {
  method: 'POST',
  ...
});
```

### 📁 Fichiers
- `services/evolution_mensuelle.py` - Services IA
- `views.py` - API REST
- `urls.py` - Routes (legacy)

---

## 📊 Comparaison

| Aspect | DONNÉES RÉELLES 🔥 | DONNÉES DEMO 🧪 |
|--------|-------------------|----------------|
| **Source de données** | `CriminalFicheCriminelle` | Modèle `Cas` séparé |
| **Import nécessaire** | ❌ Non | ✅ Oui (CSV) |
| **Données actuelles** | ✅ Oui | ❌ Non |
| **Isolation** | ❌ Non | ✅ Oui |
| **Use case** | Production | Tests / Développement |
| **Champs** | `motif_arrestation`, `lieu_arrestation` | `categorie`, `lieu` |
| **Analyses** | Temps réel sur données réelles | Tests sur données fictives |

---

## 🚀 Recommandation

### Pour PRODUCTION → Utilisez le MODE RÉEL

```bash
POST /api/ai-analysis/real/evolution_mensuelle/
POST /api/ai-analysis/real/par_motif/
POST /api/ai-analysis/real/repartition_geo/
POST /api/ai-analysis/real/activite_temps_reel/
```

**Pourquoi ?**
- ✅ Données actuelles de votre système
- ✅ Pas besoin d'import
- ✅ Analyses pertinentes
- ✅ Cohérence avec les fiches criminelles

### Pour TESTS → Utilisez le MODE DEMO

```bash
POST /api/ai-analysis/cas/
POST /api/ai-analysis/evolution_mensuelle/
```

**Pourquoi ?**
- ✅ Isolation des tests
- ✅ Données contrôlées
- ✅ Pas d'impact sur les données réelles

---

## 📁 Structure Complète

```
backend_gn/ai_analysis/
│
├── 🔥 DONNÉES RÉELLES
│   ├── services/analyse_donnees_reelles.py
│   ├── views_donnees_reelles.py
│   ├── urls_donnees_reelles.py
│   └── GUIDE_DONNEES_REELLES.md
│
├── 🧪 DONNÉES DEMO
│   ├── services/evolution_mensuelle.py
│   ├── services/evolution_detaillee.py
│   ├── services/repartition_geo.py
│   ├── services/activite_temps_reel.py
│   ├── views.py
│   ├── models.py (Cas, EvolutionMensuelle, etc.)
│   └── API_GUIDE.md
│
└── 📚 COMMUN
    ├── serializers.py
    ├── urls.py (combine les deux modes)
    ├── admin.py
    ├── utils.py
    └── tests.py
```

---

## 🔧 Configuration

### Dans `backend_gn/settings.py`:

```python
INSTALLED_APPS = [
    # ... vos apps existantes ...
    'criminel',        # Déjà présent
    'ai_analysis',     # Ajouter
]
```

### Dans `backend_gn/urls.py`:

```python
urlpatterns = [
    # ... vos routes existantes ...
    path('api/ai-analysis/', include('ai_analysis.urls')),
]
```

### Migrations:

```bash
cd backend_gn
python manage.py migrate
```

---

## 💻 Exemples Frontend

### Utiliser les DONNÉES RÉELLES (Recommandé)

```javascript
// Component React pour afficher l'évolution
import { useState, useEffect } from 'react';

const EvolutionReelle = () => {
  const [data, setData] = useState(null);
  
  useEffect(() => {
    const fetchEvolution = async () => {
      const response = await fetch(
        'http://localhost:8000/api/ai-analysis/real/evolution_mensuelle/',
        {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({
            start_date: '2024-01-01',
            end_date: '2024-03-31',
            forecast_periods: 6
          })
        }
      );
      
      const result = await response.json();
      if (result.success) {
        setData(result.data);
      }
    };
    
    fetchEvolution();
  }, []);
  
  if (!data) return <div>Chargement...</div>;
  
  return (
    <div>
      <h2>Évolution des Fiches Criminelles</h2>
      <p>Total: {data.statistics.total_fiches}</p>
      <p>Tendance: {data.trend}</p>
      
      {/* Afficher les graphiques avec data.historical_data */}
      {/* Afficher les prévisions avec data.forecasts */}
    </div>
  );
};
```

### Afficher les Statistiques Globales

```javascript
const StatistiquesReelles = () => {
  const [stats, setStats] = useState(null);
  
  useEffect(() => {
    const fetchStats = async () => {
      const response = await fetch(
        'http://localhost:8000/api/ai-analysis/real/statistiques/'
      );
      
      const result = await response.json();
      if (result.success) {
        setStats(result.data);
      }
    };
    
    fetchStats();
  }, []);
  
  if (!stats) return <div>Chargement...</div>;
  
  return (
    <div>
      <h2>Statistiques Globales</h2>
      <div>Total fiches: {stats.total_fiches}</div>
      <div>Fiches récentes (7j): {stats.fiches_recentes_7j}</div>
      <div>Avec motif: {stats.avec_motif_arrestation}</div>
      <div>Avec lieu: {stats.avec_lieu_arrestation}</div>
    </div>
  );
};
```

---

## 🎯 Résumé

### ✅ Ce qui a été créé :

1. **Mode DONNÉES RÉELLES** (Recommandé pour production)
   - ✅ Analyse directe de `CriminalFicheCriminelle`
   - ✅ 5 endpoints prêts à l'emploi
   - ✅ Pas besoin d'import de données

2. **Mode DONNÉES DEMO** (Pour tests)
   - ✅ Modèles séparés pour tests
   - ✅ CRUD complet
   - ✅ Import CSV possible

### 📚 Documentation :

- `GUIDE_DONNEES_REELLES.md` - Guide complet du mode RÉEL
- `API_GUIDE.md` - Guide complet du mode DEMO
- `README_CRUD.md` - Documentation CRUD

---

## 🚀 Pour Commencer

### 1. Mode RÉEL (Recommandé)

```bash
# Pas besoin d'importer de données !
# Vos fiches criminelles sont déjà là

# Tester l'API
curl -X GET http://localhost:8000/api/ai-analysis/real/statistiques/
```

### 2. Mode DEMO (Optionnel)

```bash
# Importer des données de test
python manage.py import_cas data/raw/exemple_cas.csv

# Tester l'API
curl -X GET http://localhost:8000/api/ai-analysis/cas/
```

---

**🎉 Votre système d'analyse IA est prêt avec VOS DONNÉES RÉELLES ! 🚀**

Consultez `GUIDE_DONNEES_REELLES.md` pour des exemples détaillés d'utilisation.

