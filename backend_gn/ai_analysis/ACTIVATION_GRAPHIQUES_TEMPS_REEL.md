# 📊 Activation des Graphiques IA en Temps Réel

## ✅ Configuration Actuelle

Tous les endpoints IA sont **déjà configurés** et génèrent automatiquement des graphiques PNG basés sur vos **données réelles**.

---

## 🔥 Endpoints Disponibles

### 1. **Évolution Mensuelle** (Courbe avec prévisions IA)
```
POST /api/ai-analysis/real/evolution_mensuelle/
```
**Body:**
```json
{
  "start_date": "2024-01-01",
  "end_date": "2024-12-31",
  "forecast_periods": 6
}
```
**Retourne:**
- `historical_data`: Données réelles par mois
- `forecasts`: Prévisions IA (régression linéaire)
- `graph_path`: Chemin vers PNG généré (`media/graphs/evolution_mensuelle_line_*.png`)

---

### 2. **Analyse par Motif** (Multi-séries)
```
POST /api/ai-analysis/real/par_motif/
```
**Body:**
```json
{
  "start_date": "2024-01-01",
  "end_date": "2024-12-31",
  "motifs": ["Vol", "Agression"]  // optionnel
}
```
**Retourne:**
- `motifs`: Analyse par motif d'arrestation
- `graph_path`: PNG multi-lignes (`media/graphs/evolution_detaillee_multi_line_*.png`)

---

### 3. **Répartition Géographique** (Par provinces)
```
POST /api/ai-analysis/real/repartition_geo/
```
**Body:**
```json
{
  "start_date": "2024-01-01",
  "end_date": "2024-12-31",
  "include_heatmap": false
}
```
**Retourne:**
- `provinces`: Distribution par province (TOLIARA, ANTANANARIVO, etc.)
- `graph_path`: PNG heatmap si coordonnées existent

---

### 4. **Activité Temps Réel** (Détection d'anomalies IA)
```
POST /api/ai-analysis/real/activite_temps_reel/
```
**Body:**
```json
{
  "time_window": 24  // heures
}
```
**Retourne:**
- `motif_activity`: Activité par motif (24h)
- `anomalies`: Détections IA (pic d'activité)
- `graph_path`: PNG barres (`media/graphs/activite_temps_reel_bar_*.png`)

---

### 5. **Statistiques Globales** (Tuiles Dashboard)
```
GET /api/ai-analysis/real/statistiques/
```
**Retourne:**
- `total_fiches`: Total
- `total_fiches_ce_mois`: Ce mois
- `evolution_pct_mois`: % évolution vs mois précédent
- `fiches_recentes_7j`: 7 derniers jours

---

## 🎯 Utilisation Frontend React

### Exemple: Activité Temps Réel (Auto-refresh 60s)

```jsx
import { useEffect, useState } from 'react';
import { ResponsiveContainer, LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, Legend } from 'recharts';

export default function ActiviteTempsReel() {
  const [data, setData] = useState([]);
  const [anomalies, setAnomalies] = useState([]);

  const fetchData = async () => {
    const token = localStorage.getItem('token'); // JWT token
    
    const res = await fetch('/api/ai-analysis/real/activite_temps_reel/', {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        'Authorization': `Bearer ${token}`
      },
      body: JSON.stringify({ time_window: 24 })
    });
    
    const json = await res.json();
    if (json.success) {
      const rows = json.data.motif_activity.map(m => ({
        name: m.motif_arrestation || 'N/A',
        value: m.count || 0
      }));
      setData(rows);
      setAnomalies(json.data.anomalies || []);
    }
  };

  useEffect(() => {
    fetchData();
    const interval = setInterval(fetchData, 60000); // 60s
    return () => clearInterval(interval);
  }, []);

  return (
    <div style={{ height: 320 }}>
      <h3>Activité Temps Réel (24h)</h3>
      {anomalies.length > 0 && (
        <div style={{ background: '#fee', padding: '10px', marginBottom: '10px' }}>
          <strong>⚠️ Anomalies détectées:</strong>
          {anomalies.map((a, i) => (
            <div key={i}>{a.description}</div>
          ))}
        </div>
      )}
      <ResponsiveContainer width="100%" height="100%">
        <LineChart data={data}>
          <CartesianGrid strokeDasharray="3 3" />
          <XAxis dataKey="name" />
          <YAxis allowDecimals={false} />
          <Tooltip />
          <Legend />
          <Line type="monotone" dataKey="value" stroke="#2563eb" strokeWidth={2} dot />
        </LineChart>
      </ResponsiveContainer>
      <p style={{ fontSize: '12px', color: '#666' }}>
        Dernière mise à jour: {new Date().toLocaleTimeString()}
      </p>
    </div>
  );
}
```

---

## 📁 Où Sont les Graphiques PNG ?

Les PNG sont automatiquement générés dans:
```
backend_gn/media/graphs/
```

**Exemples:**
- `evolution_mensuelle_line_20241030_210530.png`
- `evolution_detaillee_multi_line_20241030_210545.png`
- `activite_temps_reel_bar_20241030_210600.png`

**Accès via URL:**
```
http://localhost:8000/media/graphs/evolution_mensuelle_line_20241030_210530.png
```

---

## ✅ Checklist Activation

- [x] Endpoints API configurés
- [x] Services IA fonctionnels (Pandas, NumPy)
- [x] Génération PNG automatique
- [x] Détection d'anomalies (PyOD)
- [x] Prévisions (régression linéaire)
- [x] Routes `/api/ai-analysis/real/*`
- [x] Authentification JWT requise (`IsAuthenticated`)

---

## 🧪 Tester Rapidement

### 1. Obtenir un token JWT:
```bash
curl -X POST http://localhost:8000/api/utilisateur/login/ \
  -H "Content-Type: application/json" \
  -d '{"username":"Ricardo","password":"Ricardo13"}'
```

### 2. Appeler l'endpoint temps réel:
```bash
curl -X POST http://localhost:8000/api/ai-analysis/real/activite_temps_reel/ \
  -H "Content-Type: application/json" \
  -H "Authorization: Bearer <TOKEN>" \
  -d '{"time_window":24}'
```

### 3. Vérifier le graphique généré:
```bash
# Vérifier que le dossier existe
dir "D:\Gendarmerie National\backend_gn\media\graphs"
```

---

## 🚀 Prochaines Étapes

1. **Intégrer dans le Dashboard React**
   - Utiliser les composants Recharts fournis
   - Configurer auto-refresh (60s pour temps réel)

2. **Optimiser les requêtes**
   - Ajouter un cache Redis si nécessaire
   - Limiter les périodes de données volumineuses

3. **Notifications temps réel**
   - Alerter sur détection d'anomalies
   - WebSocket pour push automatique

---

**🎉 Tout est prêt ! Les graphiques IA fonctionnent en temps réel sur vos données réelles !**

