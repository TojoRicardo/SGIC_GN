# 🤖 Installation du Module Intelligence Artificielle

## 📋 Prérequis

Le module IA nécessite l'installation de packages Python spécifiques pour la reconnaissance faciale, l'analyse prédictive et la détection de patterns.

## 🔧 Installation des dépendances

### 1. Activer l'environnement virtuel

```powershell
cd backend_gn
.\venv\Scripts\Activate.ps1
```

### 2. Installer les packages IA

```bash
pip install numpy>=1.24.0
pip install pandas>=2.0.0
pip install scikit-learn>=1.3.0
pip install opencv-python>=4.8.0
pip install face-recognition>=1.3.0
pip install dlib>=19.24.0
pip install seaborn>=0.12.0
pip install matplotlib>=3.7.0
pip install joblib>=1.3.0
```

**OU** en une seule commande :

```bash
pip install -r requirements.txt
```

## ⚠️ Installation de dlib (peut nécessiter des étapes supplémentaires)

### Windows :
Si l'installation de `dlib` échoue, installez d'abord CMake et Visual Studio Build Tools :

1. **CMake** : https://cmake.org/download/
2. **Visual Studio Build Tools** : https://visualstudio.microsoft.com/downloads/

Puis :
```bash
pip install cmake
pip install dlib
```

**Alternative** : Télécharger dlib pré-compilé
```bash
pip install https://github.com/jloh02/dlib/releases/download/v19.24.1/dlib-19.24.1-cp311-cp311-win_amd64.whl
```

### Linux/Mac :
```bash
sudo apt-get install cmake
pip install dlib
```

## 🧪 Vérification de l'installation

Lancez Django et vérifiez qu'il n'y a pas d'erreurs :

```bash
python manage.py check
```

Si tout est OK, vous devriez voir :
```
System check identified no issues (0 silenced).
```

## 📡 Endpoints IA disponibles

Une fois installé, les endpoints suivants seront actifs :

### 1. **Reconnaissance Faciale**
```
POST /api/ia/reconnaissance/
```
- Upload une photo pour identification
- Retourne les correspondances avec la base de données

### 2. **Analyse Prédictive**
```
POST /api/ia/prediction/
GET  /api/ia/prediction/
```
- Prédit les risques de récidive
- Analyse les zones à risque
- Évalue la dangerosité
- Détecte les associations criminelles

### 3. **Patterns et Corrélations**
```
GET  /api/ia/patterns/
POST /api/ia/patterns/
```
- Analyse les patterns temporels
- Détecte les corrélations géographiques
- Identifie les modus operandi communs
- Génère des statistiques globales

### 4. **Statistiques IA**
```
GET /api/ia/statistiques/
```
- Statistiques globales du module IA
- Compteurs par type d'analyse

## 📊 Exemples d'utilisation

### Reconnaissance Faciale

```javascript
const formData = new FormData();
formData.append('image', photoFile);
formData.append('criminel_id', 123); // optionnel

const response = await fetch('/api/ia/reconnaissance/', {
  method: 'POST',
  headers: {
    'Authorization': `Bearer ${token}`
  },
  body: formData
});

const resultat = await response.json();
// resultat.correspondances : liste des criminels identifiés
// resultat.score_confiance : niveau de confiance
```

### Analyse Prédictive

```javascript
const response = await fetch('/api/ia/prediction/', {
  method: 'POST',
  headers: {
    'Authorization': `Bearer ${token}`,
    'Content-Type': 'application/json'
  },
  body: JSON.stringify({
    criminel_id: 123,
    type: 'recidive' // ou 'zone_risque', 'dangerosite', 'association'
  })
});

const resultat = await response.json();
// resultat.risque_recidive : score 0-100
// resultat.facteurs : liste des facteurs de risque
// resultat.recommandations : actions suggérées
```

### Patterns et Corrélations

```javascript
const response = await fetch('/api/ia/patterns/?type=global&periode=365', {
  method: 'GET',
  headers: {
    'Authorization': `Bearer ${token}`
  }
});

const resultat = await response.json();
// resultat.correlations : corrélations détectées
// resultat.graphiques : données pour visualisations
```

## 🎨 Intégration Frontend

### Composants React suggérés :

1. **ReconnaissanceFaciale.jsx**
   - Upload photo
   - Affichage résultats avec scores
   - Photos des correspondances

2. **AnalysePredictive.jsx**
   - Sélection criminel
   - Choix type de prédiction
   - Graphiques de risque
   - Liste des facteurs

3. **PatternsCorrelations.jsx**
   - Tableaux de corrélations
   - Graphiques temporels
   - Carte de chaleur géographique
   - Statistiques globales

## 🔐 Sécurité

- Tous les endpoints sont protégés par authentification JWT
- Les permissions peuvent être configurées dans `permissions.py`
- Les images sont stockées de manière sécurisée dans `MEDIA_ROOT`

## 📝 Notes

- Les analyses sont enregistrées dans la base de données pour historique
- Les modèles ML peuvent être entraînés avec plus de données
- Les seuils de confiance sont configurables dans les services

## 🐛 Dépannage

### "No module named 'face_recognition'"
```bash
pip install face-recognition
```

### "No module named 'cv2'"
```bash
pip install opencv-python
```

### Erreur CMake/dlib
Installez CMake et Visual Studio Build Tools comme indiqué ci-dessus.

## 📚 Documentation

Pour plus de détails sur chaque service :
- `services/reconnaissance_faciale.py` - Reconnaissance faciale
- `services/analyse_predictive.py` - Analyse prédictive
- `services/pattern_correlation.py` - Patterns et corrélations
- `services.py` - Fonctions centralisées

---

✅ **Le module IA est maintenant prêt à être utilisé comme dans Interpol !**

