# 🔒 Checklist de Sécurité - Actions Immédiates

## 📋 Actions à Effectuer MAINTENANT

### 1. ✅ Créer le fichier `.env`

**Localisation:** `backend_gn/backend_gn/.env`

```env
# Django Configuration
SECRET_KEY=changez-cette-cle-par-une-tres-longue-chaine-aleatoire-et-securisee
DEBUG=False
ALLOWED_HOSTS=localhost,127.0.0.1,votre-domaine.com

# Database
DB_ENGINE=django.db.backends.postgresql
DB_NAME=Gendarmerie_Nationale_db
DB_USER=postgres
DB_PASSWORD=CHANGEZ_CE_MOT_DE_PASSE
DB_HOST=localhost
DB_PORT=5432

# CORS
CORS_ALLOWED_ORIGINS=http://localhost:3002,http://127.0.0.1:3002

# JWT
JWT_ACCESS_TOKEN_LIFETIME_HOURS=8
JWT_REFRESH_TOKEN_LIFETIME_DAYS=7

# Redis (Celery)
REDIS_URL=redis://localhost:6379/0

# Email (optionnel)
EMAIL_HOST=smtp.example.com
EMAIL_PORT=587
EMAIL_USE_TLS=True
EMAIL_HOST_USER=votre_email@example.com
EMAIL_HOST_PASSWORD=votre_mot_de_passe_email
```

---

### 2. ✅ Modifier `settings.py`

**Fichier:** `backend_gn/backend_gn/backend_gn/settings.py`

#### Installation de python-decouple
```bash
pip install python-decouple
```

#### Modifications du settings.py

```python
from pathlib import Path
from datetime import timedelta
from decouple import config, Csv

# Build paths
BASE_DIR = Path(__file__).resolve().parent.parent

# SÉCURITÉ
SECRET_KEY = config('SECRET_KEY')
DEBUG = config('DEBUG', default=False, cast=bool)
ALLOWED_HOSTS = config('ALLOWED_HOSTS', cast=Csv(), default='localhost,127.0.0.1')

# ... (reste du code)

# CORS - Configuration sécurisée
CORS_ALLOW_ALL_ORIGINS = False  # ❌ NE PLUS UTILISER True
CORS_ALLOWED_ORIGINS = config(
    'CORS_ALLOWED_ORIGINS', 
    cast=Csv(),
    default='http://localhost:3002,http://127.0.0.1:3002'
)
CORS_ALLOW_CREDENTIALS = True

# Database
DATABASES = {
    'default': {
        'ENGINE': config('DB_ENGINE', default='django.db.backends.postgresql'),
        'NAME': config('DB_NAME'),
        'USER': config('DB_USER'),
        'PASSWORD': config('DB_PASSWORD'),
        'HOST': config('DB_HOST', default='localhost'),
        'PORT': config('DB_PORT', default='5432'),
    }
}

# JWT Configuration
SIMPLE_JWT = {
    'ACCESS_TOKEN_LIFETIME': timedelta(
        hours=config('JWT_ACCESS_TOKEN_LIFETIME_HOURS', default=8, cast=int)
    ),
    'REFRESH_TOKEN_LIFETIME': timedelta(
        days=config('JWT_REFRESH_TOKEN_LIFETIME_DAYS', default=7, cast=int)
    ),
    'ROTATE_REFRESH_TOKENS': True,
    'BLACKLIST_AFTER_ROTATION': True,
    'UPDATE_LAST_LOGIN': True,
    
    'ALGORITHM': 'HS256',
    'SIGNING_KEY': SECRET_KEY,
    'VERIFYING_KEY': None,
    'AUDIENCE': None,
    'ISSUER': None,
    
    'AUTH_HEADER_TYPES': ('Bearer',),
    'AUTH_HEADER_NAME': 'HTTP_AUTHORIZATION',
    'USER_ID_FIELD': 'id',
    'USER_ID_CLAIM': 'user_id',
    
    'AUTH_TOKEN_CLASSES': ('rest_framework_simplejwt.tokens.AccessToken',),
    'TOKEN_TYPE_CLAIM': 'token_type',
    
    'JTI_CLAIM': 'jti',
}
```

---

### 3. ✅ Créer `settings_production.py`

**Fichier:** `backend_gn/backend_gn/backend_gn/settings_production.py`

```python
from .settings import *

# SÉCURITÉ PRODUCTION
DEBUG = False
ALLOWED_HOSTS = config('ALLOWED_HOSTS', cast=Csv())

# HTTPS
SECURE_SSL_REDIRECT = True
SESSION_COOKIE_SECURE = True
CSRF_COOKIE_SECURE = True
SECURE_BROWSER_XSS_FILTER = True
SECURE_CONTENT_TYPE_NOSNIFF = True
X_FRAME_OPTIONS = 'DENY'

# HSTS
SECURE_HSTS_SECONDS = 31536000
SECURE_HSTS_INCLUDE_SUBDOMAINS = True
SECURE_HSTS_PRELOAD = True

# Logging
LOGGING = {
    'version': 1,
    'disable_existing_loggers': False,
    'formatters': {
        'verbose': {
            'format': '{levelname} {asctime} {module} {message}',
            'style': '{',
        },
    },
    'handlers': {
        'file': {
            'level': 'ERROR',
            'class': 'logging.FileHandler',
            'filename': BASE_DIR / 'logs' / 'django.log',
            'formatter': 'verbose',
        },
        'console': {
            'level': 'INFO',
            'class': 'logging.StreamHandler',
            'formatter': 'verbose',
        },
    },
    'loggers': {
        'django': {
            'handlers': ['file', 'console'],
            'level': 'INFO',
            'propagate': True,
        },
    },
}

# Base de données avec pool de connexions
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.postgresql',
        'NAME': config('DB_NAME'),
        'USER': config('DB_USER'),
        'PASSWORD': config('DB_PASSWORD'),
        'HOST': config('DB_HOST'),
        'PORT': config('DB_PORT'),
        'OPTIONS': {
            'sslmode': 'require',  # Si votre BDD nécessite SSL
        },
        'CONN_MAX_AGE': 600,  # Connexions persistantes
    }
}

# Cache avec Redis
CACHES = {
    'default': {
        'BACKEND': 'django_redis.cache.RedisCache',
        'LOCATION': config('REDIS_URL', default='redis://localhost:6379/1'),
        'OPTIONS': {
            'CLIENT_CLASS': 'django_redis.client.DefaultClient',
        }
    }
}

# Static/Media pour production
STATIC_ROOT = BASE_DIR / 'staticfiles'
MEDIA_ROOT = BASE_DIR / 'media'

# WhiteNoise pour servir les fichiers statiques
MIDDLEWARE.insert(1, 'whitenoise.middleware.WhiteNoiseMiddleware')
STATICFILES_STORAGE = 'whitenoise.storage.CompressedManifestStaticFilesStorage'
```

---

### 4. ✅ Générer une SECRET_KEY sécurisée

**Option 1: En Python**
```python
python manage.py shell
```
```python
from django.core.management.utils import get_random_secret_key
print(get_random_secret_key())
```

**Option 2: En ligne de commande**
```bash
python -c "from django.core.management.utils import get_random_secret_key; print(get_random_secret_key())"
```

Copiez le résultat dans votre fichier `.env`:
```env
SECRET_KEY=la-cle-generee-ici
```

---

### 5. ✅ Sécuriser le mot de passe PostgreSQL

```bash
# Se connecter à PostgreSQL
psql -U postgres

# Changer le mot de passe
ALTER USER postgres WITH PASSWORD 'VotreMotDePasseSecurise2025!';

# Sortir
\q
```

Mettre à jour le `.env`:
```env
DB_PASSWORD=VotreMotDePasseSecurise2025!
```

---

### 6. ✅ Créer le dossier logs

```bash
cd backend_gn/backend_gn
mkdir logs
```

Ajouter au `.gitignore`:
```
logs/
*.log
```

---

### 7. ✅ Mettre à jour requirements.txt

Ajouter:
```
python-decouple==3.8
django-redis==5.4.0
```

Installer:
```bash
pip install python-decouple django-redis
```

---

### 8. ✅ Configurer le démarrage

**Développement:**
```bash
python manage.py runserver
```

**Production:**
```bash
# Avec Gunicorn
gunicorn backend_gn.wsgi:application --bind 0.0.0.0:8000 --workers 4
```

Ou créer un fichier `start_production.sh`:
```bash
#!/bin/bash
export DJANGO_SETTINGS_MODULE=backend_gn.settings_production
python manage.py collectstatic --noinput
python manage.py migrate
gunicorn backend_gn.wsgi:application \
    --bind 0.0.0.0:8000 \
    --workers 4 \
    --worker-class sync \
    --timeout 120 \
    --access-logfile logs/access.log \
    --error-logfile logs/error.log
```

---

## 🔍 Vérification de Sécurité

### Test 1: Vérifier DEBUG
```python
python manage.py shell
```
```python
from django.conf import settings
print(f"DEBUG: {settings.DEBUG}")  # Doit être False en production
print(f"ALLOWED_HOSTS: {settings.ALLOWED_HOSTS}")
print(f"SECRET_KEY starts with: {settings.SECRET_KEY[:10]}")
```

### Test 2: Vérifier CORS
```python
from django.conf import settings
print(f"CORS_ALLOW_ALL_ORIGINS: {settings.CORS_ALLOW_ALL_ORIGINS}")  # Doit être False
print(f"CORS_ALLOWED_ORIGINS: {settings.CORS_ALLOWED_ORIGINS}")
```

### Test 3: Django Check
```bash
python manage.py check --deploy
```

---

## 🚨 IMPORTANT: Ne JAMAIS commiter

### Fichiers à ne JAMAIS versionner:
- ✅ `.env` (déjà dans .gitignore)
- ✅ `db.sqlite3` (déjà dans .gitignore)
- ✅ `logs/*.log` (déjà dans .gitignore)
- ✅ Fichiers avec mots de passe
- ✅ Clés API tierces

### Vérifier que .gitignore contient:
```
.env
*.log
logs/
db.sqlite3
__pycache__/
*.pyc
venv/
arcface_env/
```

---

## 📋 Checklist Finale

- [ ] Fichier `.env` créé avec vraies valeurs
- [ ] `SECRET_KEY` unique générée
- [ ] Mot de passe BDD changé
- [ ] `DEBUG = False` en production
- [ ] `CORS_ALLOW_ALL_ORIGINS = False`
- [ ] `CORS_ALLOWED_ORIGINS` défini
- [ ] `python-decouple` installé
- [ ] `settings.py` modifié
- [ ] `settings_production.py` créé
- [ ] Dossier `logs/` créé
- [ ] `.env` dans `.gitignore`
- [ ] Tests de sécurité passés
- [ ] `python manage.py check --deploy` réussi

---

## 🆘 En cas de problème

### Erreur: "SECRET_KEY not found"
```bash
# Vérifier que .env existe
ls -la .env

# Vérifier le contenu
cat .env | grep SECRET_KEY
```

### Erreur: "Database connection failed"
```bash
# Tester la connexion PostgreSQL
psql -U postgres -d Gendarmerie_Nationale_db -h localhost

# Vérifier les variables .env
cat .env | grep DB_
```

### Erreur: CORS
```python
# Dans settings.py, temporairement pour debug:
CORS_ALLOW_ALL_ORIGINS = True  # Seulement pour tester

# Une fois que ça marche, revenir à:
CORS_ALLOW_ALL_ORIGINS = False
CORS_ALLOWED_ORIGINS = ['http://localhost:3002']
```

---

**✅ Une fois ces actions complétées, votre application sera beaucoup plus sécurisée !**

