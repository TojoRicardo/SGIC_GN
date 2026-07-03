# 📋 Plan de Réorganisation du Projet Django

## ⚠️ ATTENTION - Opération Majeure

Cette réorganisation va déplacer de nombreux fichiers. **Créez une sauvegarde complète avant de procéder !**

---

## 🎯 Objectif

Passer de la structure actuelle (imbriquée) à une structure Django standard.

### Structure ACTUELLE
```
D:\Gendarmerie National\backend_gn\           <- Workspace
  venv/
  backend_gn/                                  <- Projet Django (à aplatir)
    manage.py
    requirements.txt
    backend_gn/                                <- Configuration Django
      __init__.py
      settings.py
      urls.py
      wsgi.py
      asgi.py
    Biometrie/                                 <- Applications
    Criminel/
    intelligence_artificielle/
    Notification/
    Reports/
    Utilisateur/
    media/
    arcface_env/
```

### Structure CIBLE
```
D:\Gendarmerie National\backend_gn\           <- Workspace = Projet
  manage.py                                    <- ✅ Remonté
  requirements.txt                             <- ✅ Remonté
  .gitignore                                   <- ✅ Déjà à la racine
  backend_gn/                                  <- ✅ Configuration Django uniquement
    __init__.py
    settings.py
    urls.py
    wsgi.py
    asgi.py
  apps/                                        <- ✅ NOUVEAU dossier
    __init__.py
    biometrie/                                 <- ✅ Renommé (lowercase)
    criminel/
    intelligence_artificielle/
    notification/
    reports/
    utilisateur/
  media/                                       <- ✅ Remonté
  venv/                                        <- ✅ Reste en place
  arcface_env/                                 <- ✅ Reste en place (ou à supprimer)
```

---

## 📝 Étapes de Migration

### ⚠️ AVANT DE COMMENCER

```powershell
# 1. Créer une sauvegarde complète
Copy-Item -Path "backend_gn" -Destination "backend_gn_BACKUP_$(Get-Date -Format 'yyyyMMdd_HHmmss')" -Recurse

# 2. Commit Git (si utilisé)
git add .
git commit -m "Backup avant réorganisation structure"

# 3. Vérifier qu'aucune migration n'est en attente
cd "D:\Gendarmerie National\backend_gn\backend_gn"
python manage.py showmigrations
```

---

### Étape 1️⃣ : Remonter les fichiers de base

**Fichiers à déplacer de `backend_gn/backend_gn/` vers `backend_gn/` :**
- ✅ `manage.py`
- ✅ `requirements.txt`
- ✅ `media/` (dossier entier)
- ✅ `env_example.txt`

**Commandes :**
```powershell
cd "D:\Gendarmerie National\backend_gn"

# Déplacer manage.py
Move-Item -Path "backend_gn\manage.py" -Destination "manage.py"

# Déplacer requirements.txt
Move-Item -Path "backend_gn\requirements.txt" -Destination "requirements.txt"

# Déplacer media/
Move-Item -Path "backend_gn\media" -Destination "media"

# Déplacer env_example.txt
Move-Item -Path "backend_gn\env_example.txt" -Destination "env_example.txt"
```

---

### Étape 2️⃣ : Créer le dossier `apps/`

```powershell
cd "D:\Gendarmerie National\backend_gn"

# Créer le dossier apps avec __init__.py
New-Item -ItemType Directory -Path "apps"
New-Item -ItemType File -Path "apps\__init__.py"
```

---

### Étape 3️⃣ : Déplacer et renommer les applications

**Applications à déplacer :**
- `Biometrie` → `apps/biometrie`
- `Criminel` → `apps/criminel`
- `intelligence_artificielle` → `apps/intelligence_artificielle`
- `Notification` → `apps/notification`
- `Reports` → `apps/reports`
- `Utilisateur` → `apps/utilisateur`

```powershell
cd "D:\Gendarmerie National\backend_gn"

# Déplacer chaque application
Move-Item -Path "backend_gn\Biometrie" -Destination "apps\biometrie"
Move-Item -Path "backend_gn\Criminel" -Destination "apps\criminel"
Move-Item -Path "backend_gn\intelligence_artificielle" -Destination "apps\intelligence_artificielle"
Move-Item -Path "backend_gn\Notification" -Destination "apps\notification"
Move-Item -Path "backend_gn\Reports" -Destination "apps\reports"
Move-Item -Path "backend_gn\Utilisateur" -Destination "apps\utilisateur"
```

---

### Étape 4️⃣ : Remonter la configuration Django

**Déplacer `backend_gn/backend_gn/backend_gn/` vers `backend_gn/backend_gn/` :**

```powershell
cd "D:\Gendarmerie National\backend_gn"

# Sauvegarder l'ancien chemin
$oldConfig = "backend_gn\backend_gn"
$newConfig = "config_temp"

# Déplacer temporairement
Move-Item -Path $oldConfig -Destination $newConfig

# Supprimer l'ancien dossier backend_gn vide
Remove-Item -Path "backend_gn" -Recurse -Force

# Renommer config_temp en backend_gn
Move-Item -Path $newConfig -Destination "backend_gn"
```

---

### Étape 5️⃣ : Mettre à jour `settings.py`

**Fichier :** `backend_gn/backend_gn/settings.py`

#### Modification 1 : BASE_DIR
```python
# AVANT
BASE_DIR = Path(__file__).resolve().parent.parent

# APRÈS (inchangé - devrait pointer vers la racine)
BASE_DIR = Path(__file__).resolve().parent.parent
```

#### Modification 2 : INSTALLED_APPS
```python
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',

    'rest_framework',
    'rest_framework.authtoken',
    'rest_framework_simplejwt',
    'rest_framework_simplejwt.token_blacklist',
    'corsheaders',
    
    # AVANT
    # 'Utilisateur',
    # 'Criminel',
    # 'Notification',
    # 'Biometrie',
    # 'Reports',
    # 'intelligence_artificielle',
    
    # APRÈS
    'apps.utilisateur',
    'apps.criminel',
    'apps.notification',
    'apps.biometrie',
    'apps.reports',
    'apps.intelligence_artificielle',
]
```

#### Modification 3 : AUTH_USER_MODEL
```python
# AVANT
AUTH_USER_MODEL = 'Utilisateur.UtilisateurModel'

# APRÈS
AUTH_USER_MODEL = 'utilisateur.UtilisateurModel'
```

---

### Étape 6️⃣ : Mettre à jour `urls.py`

**Fichier :** `backend_gn/backend_gn/urls.py`

```python
# AVANT
path('api/utilisateur/', include('Utilisateur.urls')),
path('api/criminel/', include('Criminel.urls')),
path('api/notifications/', include('Notification.urls')),
path('api/biometrie/', include('Biometrie.urls_simple')),
path('api/reports/', include('Reports.urls')),
path('api/ia/', include('intelligence_artificielle.urls')),

# APRÈS
path('api/utilisateur/', include('apps.utilisateur.urls')),
path('api/criminel/', include('apps.criminel.urls')),
path('api/notifications/', include('apps.notification.urls')),
path('api/biometrie/', include('apps.biometrie.urls_simple')),
path('api/reports/', include('apps.reports.urls')),
path('api/ia/', include('apps.intelligence_artificielle.urls')),
```

---

### Étape 7️⃣ : Mettre à jour les `apps.py` de chaque application

**Pour chaque app, mettre à jour le `name` :**

#### `apps/utilisateur/apps.py`
```python
class UtilisateurConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'apps.utilisateur'  # AVANT: 'Utilisateur'
```

#### `apps/criminel/apps.py`
```python
class CriminelConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'apps.criminel'  # AVANT: 'Criminel'
```

#### `apps/biometrie/apps.py`
```python
class BiometrieConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'apps.biometrie'  # AVANT: 'Biometrie'
```

#### `apps/notification/apps.py`
```python
class NotificationConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'apps.notification'  # AVANT: 'Notification'
```

#### `apps/reports/apps.py`
```python
class ReportsConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'apps.reports'  # AVANT: 'Reports'
```

#### `apps/intelligence_artificielle/apps.py`
```python
class IntelligenceArtificielleConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'apps.intelligence_artificielle'  # AVANT: 'intelligence_artificielle'
```

---

### Étape 8️⃣ : Mettre à jour les imports inter-applications

**Rechercher et remplacer dans TOUS les fichiers Python :**

```python
# AVANT
from Criminel.models import ...
from Biometrie.models import ...
from Utilisateur.models import ...
from Notification.models import ...

# APRÈS
from apps.criminel.models import ...
from apps.biometrie.models import ...
from apps.utilisateur.models import ...
from apps.notification.models import ...
```

**Exemples de fichiers à vérifier :**
- `apps/biometrie/models.py` : `'Criminel.CriminalFicheCriminelle'` → `'criminel.CriminalFicheCriminelle'`
- `apps/intelligence_artificielle/ai_services/analyse_statistique.py` : imports
- Tous les serializers, views, services

---

### Étape 9️⃣ : Mettre à jour `manage.py` et `wsgi.py`

#### `manage.py`
```python
# Normalement pas de changement nécessaire
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'backend_gn.settings')
```

#### `backend_gn/wsgi.py`
```python
# Normalement pas de changement nécessaire
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'backend_gn.settings')
```

#### `backend_gn/asgi.py`
```python
# Normalement pas de changement nécessaire
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'backend_gn.settings')
```

---

### Étape 🔟 : Nettoyer et tester

```powershell
cd "D:\Gendarmerie National\backend_gn"

# Supprimer les caches Python
Get-ChildItem -Path "." -Include __pycache__ -Recurse -Directory -Force | Remove-Item -Recurse -Force
Get-ChildItem -Path "." -Filter "*.pyc" -Recurse -File | Remove-Item -Force

# Vérifier la configuration
python manage.py check

# Vérifier les migrations
python manage.py showmigrations

# Lancer le serveur de test
python manage.py runserver
```

---

## ✅ Checklist Finale

- [ ] Sauvegarde complète créée
- [ ] `manage.py` à la racine
- [ ] `requirements.txt` à la racine
- [ ] Dossier `apps/` créé avec toutes les apps
- [ ] `backend_gn/` contient uniquement la config
- [ ] `INSTALLED_APPS` mis à jour
- [ ] `AUTH_USER_MODEL` mis à jour
- [ ] `urls.py` mis à jour
- [ ] Tous les `apps.py` mis à jour
- [ ] Imports inter-apps mis à jour
- [ ] Caches Python supprimés
- [ ] `python manage.py check` réussi
- [ ] `python manage.py runserver` fonctionne
- [ ] Tests de connexion API réussis

---

## 🆘 En cas de problème

### Restaurer la sauvegarde
```powershell
# Supprimer le dossier actuel
Remove-Item -Path "backend_gn" -Recurse -Force

# Restaurer depuis la sauvegarde
Copy-Item -Path "backend_gn_BACKUP_XXXXXXXX" -Destination "backend_gn" -Recurse
```

### Erreurs communes

#### "No module named 'apps'"
→ Vérifier que `apps/__init__.py` existe

#### "App 'Utilisateur' not found"
→ Vérifier `INSTALLED_APPS` dans `settings.py`

#### "Model 'Criminel.CriminalFicheCriminelle' not found"
→ Mettre à jour les ForeignKey dans les modèles : `'Criminel.Xxx'` → `'criminel.Xxx'`

---

## 📊 Résultat Final

```
backend_gn/                              <- Projet Django
├── manage.py                            <- ✅ Géré ici
├── requirements.txt                     <- ✅ Géré ici
├── .gitignore                           <- ✅ Géré ici
├── .env                                 <- À créer
│
├── backend_gn/                          <- Configuration Django UNIQUEMENT
│   ├── __init__.py
│   ├── settings.py
│   ├── settings_production.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
│
├── apps/                                <- Applications Django
│   ├── __init__.py
│   ├── biometrie/
│   ├── criminel/
│   ├── intelligence_artificielle/
│   ├── notification/
│   ├── reports/
│   └── utilisateur/
│
├── media/                               <- Fichiers uploadés
│   ├── biometrie/
│   └── criminels/
│
├── venv/                                <- Environnement virtuel
└── arcface_env/                         <- (Optionnel - à fusionner ou supprimer)
```

---

**✅ Cette structure est conforme aux standards Django et facilite la maintenance !**

