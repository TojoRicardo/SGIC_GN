# 🛠️ Guide d'Installation - SGIC Backend

Guide complet d'installation du backend Django pour le Système de Gestion Intégrée Criminelle.

---

## 📋 Prérequis Système

### Logiciels Requis

| Logiciel | Version Minimale | Recommandée |
|----------|------------------|-------------|
| Python | 3.9 | 3.11+ |
| PostgreSQL | 13 | 15+ |
| Redis | 6.0 | 7.0+ |
| Git | 2.30+ | Dernière |
| pip | 21.0+ | Dernière |

### Système d'Exploitation

- ✅ **Windows** 10/11
- ✅ **Linux** Ubuntu 20.04+, Debian 11+, CentOS 8+
- ✅ **macOS** Big Sur+

---

## 🚀 Installation Rapide (Développement)

### Windows

```powershell
# 1. Cloner le dépôt
git clone <url-du-depot>
cd backend_gn

# 2. Créer l'environnement virtuel
python -m venv venv
.\venv\Scripts\activate

# 3. Installer les dépendances
pip install -r requirements\dev.txt

# 4. Créer le fichier .env
Copy-Item env_example_config.txt .env
# Éditer .env avec vos valeurs

# 5. Créer la base de données PostgreSQL
# (Voir section PostgreSQL ci-dessous)

# 6. Effectuer les migrations
python manage.py migrate

# 7. Créer un superutilisateur
python manage.py createsuperuser

# 8. Lancer le serveur
python manage.py runserver
```

### Linux / macOS

```bash
# 1. Cloner le dépôt
git clone <url-du-depot>
cd backend_gn

# 2. Créer l'environnement virtuel
python3 -m venv venv
source venv/bin/activate

# 3. Installer les dépendances
pip install -r requirements/dev.txt

# 4. Créer le fichier .env
cp env_example_config.txt .env
# Éditer .env avec vos valeurs

# 5. Créer la base de données PostgreSQL
# (Voir section PostgreSQL ci-dessous)

# 6. Effectuer les migrations
python manage.py migrate

# 7. Créer un superutilisateur
python manage.py createsuperuser

# 8. Lancer le serveur
python manage.py runserver
```

---

## 🐘 Configuration PostgreSQL

### Installation PostgreSQL

**Windows :**
```powershell
# Télécharger depuis : https://www.postgresql.org/download/windows/
# Ou utiliser Chocolatey :
choco install postgresql
```

**Ubuntu/Debian :**
```bash
sudo apt update
sudo apt install postgresql postgresql-contrib
```

**macOS :**
```bash
brew install postgresql
brew services start postgresql
```

### Créer la Base de Données

1. Se connecter à PostgreSQL :

```bash
# Windows
psql -U postgres

# Linux
sudo -u postgres psql
```

2. Créer la base de données et l'utilisateur :

```sql
-- Créer la base de données
CREATE DATABASE Gendarmerie_Nationale_db;

-- Créer l'utilisateur (si nécessaire)
CREATE USER postgres WITH PASSWORD 'votre_mot_de_passe';

-- Accorder les privilèges
GRANT ALL PRIVILEGES ON DATABASE Gendarmerie_Nationale_db TO postgres;

-- Se connecter à la base
\c Gendarmerie_Nationale_db

-- Quitter
\q
```

3. Vérifier la connexion :

```bash
psql -U postgres -d Gendarmerie_Nationale_db -h localhost
```

---

## 🔴 Configuration Redis

### Installation Redis

**Windows :**
```powershell
# Télécharger depuis : https://github.com/microsoftarchive/redis/releases
# Ou utiliser WSL
```

**Ubuntu/Debian :**
```bash
sudo apt update
sudo apt install redis-server
sudo systemctl start redis-server
sudo systemctl enable redis-server
```

**macOS :**
```bash
brew install redis
brew services start redis
```

### Vérifier Redis

```bash
redis-cli ping
# Devrait retourner : PONG
```

---

## ⚙️ Configuration du Projet

### 1. Fichier .env

Créer un fichier `.env` à la racine de `backend_gn/` :

```env
# Environnement
DJANGO_SETTINGS_ENV=dev

# Django
DJANGO_SECRET_KEY=votre-secret-key-generee-ici
DEBUG=True

# Base de données
DB_NAME=Gendarmerie_Nationale_db
DB_USER=postgres
DB_PASSWORD=votre_mot_de_passe
DB_HOST=localhost
DB_PORT=5432

# Celery / Redis
CELERY_BROKER_URL=redis://localhost:6379/0
CELERY_RESULT_BACKEND=redis://localhost:6379/0
REDIS_URL=redis://localhost:6379/1
```

### 2. Générer une SECRET_KEY

```bash
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

Copier le résultat dans `.env` → `DJANGO_SECRET_KEY=...`

---

## 🔧 Installation des Dépendances Python

### Développement

```bash
pip install -r requirements/dev.txt
```

Inclut :
- Django + DRF
- Outils de développement (debug toolbar, extensions)
- Tests (pytest, coverage)
- Linters (flake8, black, pylint)

### Production

```bash
pip install -r requirements/prod.txt
```

Inclut :
- Django + DRF
- Gunicorn (serveur WSGI)
- WhiteNoise (fichiers statiques)
- Monitoring (Sentry)

---

## 🗃️ Migrations et Données Initiales

### 1. Créer les migrations

```bash
python manage.py makemigrations
```

### 2. Appliquer les migrations

```bash
python manage.py migrate
```

### 3. Créer un superutilisateur

```bash
python manage.py createsuperuser
```

Remplir :
- Nom d'utilisateur
- Email
- Mot de passe

### 4. Charger des données de test (optionnel)

```bash
python manage.py loaddata apps/utilisateur/fixtures/roles.json
python manage.py loaddata apps/criminel/fixtures/types_infractions.json
```

---

## 📦 Fichiers Statiques

### Développement

```bash
# Les fichiers statiques sont servis automatiquement par Django
python manage.py runserver
```

### Production

```bash
# Collecter tous les fichiers statiques
python manage.py collectstatic --noinput
```

---

## 🚀 Lancer l'Application

### Serveur de Développement

```bash
python manage.py runserver
```

Accès :
- **API** : http://127.0.0.1:8000/
- **Admin** : http://127.0.0.1:8000/admin/

### Serveur de Production

```bash
# Définir l'environnement
export DJANGO_SETTINGS_ENV=prod  # Linux/Mac
# ou
set DJANGO_SETTINGS_ENV=prod     # Windows

# Lancer avec Gunicorn (Linux/Mac uniquement)
gunicorn backend_gn.wsgi:application --bind 0.0.0.0:8000 --workers 4
```

---

## 🔄 Celery (Tâches Asynchrones)

### Lancer le Worker Celery

**Linux/Mac :**
```bash
celery -A backend_gn worker -l info
```

**Windows :**
```bash
celery -A backend_gn worker -l info --pool=solo
```

### Lancer Celery Beat (Tâches Planifiées)

```bash
celery -A backend_gn beat -l info
```

---

## ✅ Vérifications Post-Installation

### 1. Vérifier la configuration

```bash
python manage.py check
```

### 2. Tester les migrations

```bash
python manage.py showmigrations
```

### 3. Accéder à l'admin

1. Ouvrir : http://127.0.0.1:8000/admin/
2. Se connecter avec le superutilisateur
3. Vérifier les modèles (Utilisateurs, Criminels, etc.)

### 4. Tester l'API

```bash
# Page d'accueil de l'API
curl http://127.0.0.1:8000/

# Devrait retourner un JSON avec la liste des endpoints
```

---

## 🧪 Lancer les Tests

```bash
# Tous les tests
python manage.py test

# Tests d'une app spécifique
python manage.py test apps.utilisateur

# Avec pytest
pytest

# Avec couverture
pytest --cov=apps --cov-report=html
```

---

## 🐛 Dépannage

### Erreur : "psycopg2 not installed"

**Solution :**
```bash
pip install psycopg2-binary
```

### Erreur : "Can't connect to PostgreSQL"

**Solutions :**
1. Vérifier que PostgreSQL est démarré
2. Vérifier les credentials dans `.env`
3. Tester la connexion manuellement :
```bash
psql -U postgres -h localhost
```

### Erreur : "Redis connection refused"

**Solution :**
```bash
# Démarrer Redis
redis-server

# ou
sudo systemctl start redis-server
```

### Erreur : "ModuleNotFoundError: No module named 'X'"

**Solution :**
```bash
pip install -r requirements/dev.txt
```

### Les fichiers media ne s'affichent pas

**Solution :**
Vérifier dans `settings/base.py` :
```python
MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'
```

---

## 📚 Ressources Additionnelles

- [Documentation Django](https://docs.djangoproject.com/)
- [Django REST Framework](https://www.django-rest-framework.org/)
- [PostgreSQL Documentation](https://www.postgresql.org/docs/)
- [Celery Documentation](https://docs.celeryproject.org/)

---

## 📞 Support

En cas de problème :
1. Consulter les logs : `logs/django.log`
2. Vérifier le fichier `.env`
3. Contacter l'équipe technique

---

**Installation réussie ! 🎉**

Vous pouvez maintenant commencer à développer sur le projet SGIC.

