# 📘 Guide de Migration - Nouvelle Structure

Ce guide explique comment migrer vers la nouvelle structure du projet Django.

---

## ✅ Changements Effectués

### 1. **Structure des Settings**

**AVANT :**
```
backend_gn/
└── backend_gn/
    └── settings.py
```

**APRÈS :**
```
backend_gn/
└── backend_gn/
    └── settings/
        ├── __init__.py
        ├── base.py
        ├── dev.py
        ├── prod.py
        └── test.py
```

### 2. **Structure des Requirements**

**AVANT :**
```
backend_gn/
└── requirements.txt
```

**APRÈS :**
```
backend_gn/
└── requirements/
    ├── base.txt
    ├── dev.txt
    └── prod.txt
```

### 3. **Nouveaux Dossiers**

- ✅ `static/` - Fichiers statiques personnalisés
- ✅ `scripts/` - Scripts utilitaires
- ✅ `logs/` - Logs de l'application
- ✅ `.gitignore` - Fichiers à ignorer

---

## 🔧 Étapes de Migration

### Étape 1 : Sauvegarder l'ancien settings.py

L'ancien fichier a été renommé en `backend_gn/backend_gn/settings_old_backup.py` pour référence.

### Étape 2 : Mettre à jour les dépendances

```bash
# Désinstaller les anciennes dépendances
pip uninstall -r requirements.txt -y

# Installer les nouvelles dépendances
pip install -r requirements/dev.txt
```

### Étape 3 : Configurer les variables d'environnement

1. Créer un fichier `.env` à la racine du projet :

```bash
cp env_example_config.txt .env
```

2. Remplir les valeurs dans `.env` :

```env
DJANGO_SETTINGS_ENV=dev
DJANGO_SECRET_KEY=votre-nouvelle-secret-key
DB_NAME=Gendarmerie_Nationale_db
DB_USER=postgres
DB_PASSWORD=votre_mot_de_passe
```

### Étape 4 : Tester les migrations

```bash
# Vérifier les migrations
python manage.py makemigrations --dry-run

# Appliquer les migrations
python manage.py migrate
```

### Étape 5 : Lancer le serveur

```bash
python manage.py runserver
```

---

## 🌍 Changer d'Environnement

### Développement (par défaut)

```bash
# Dans .env ou variable d'environnement
DJANGO_SETTINGS_ENV=dev

python manage.py runserver
```

### Production

```bash
# Dans .env ou variable d'environnement
DJANGO_SETTINGS_ENV=prod

gunicorn backend_gn.wsgi:application
```

### Tests

```bash
# Dans .env ou variable d'environnement
DJANGO_SETTINGS_ENV=test

python manage.py test
```

---

## 🔍 Vérification Post-Migration

### 1. Vérifier que les settings se chargent correctement

```bash
python manage.py check
```

### 2. Vérifier les applications installées

```bash
python manage.py showmigrations
```

### 3. Tester l'accès à l'admin

```
http://127.0.0.1:8000/admin/
```

### 4. Tester l'API

```
http://127.0.0.1:8000/
```

Vous devriez voir la page d'accueil de l'API avec la liste des endpoints.

---

## ⚠️ Points d'Attention

### Imports

Les imports dans les fichiers Python restent identiques :
- ✅ `from apps.utilisateur.models import UtilisateurModel`
- ✅ `from django.conf import settings`
- ❌ Pas de changement nécessaire dans le code existant

### Commandes manage.py

Toutes les commandes Django fonctionnent normalement :
```bash
python manage.py migrate
python manage.py createsuperuser
python manage.py collectstatic
```

Le fichier `manage.py` charge automatiquement le bon environnement via `backend_gn.settings`.

---

## 🐛 Dépannage

### Erreur : "No module named 'backend_gn.settings'"

**Solution :** Vérifiez que le dossier `backend_gn/backend_gn/settings/` contient bien un fichier `__init__.py`.

### Erreur : "ImproperlyConfigured: SECRET_KEY"

**Solution :** Créez un fichier `.env` avec `DJANGO_SECRET_KEY=votre-cle`.

### Erreur : Variables d'environnement non chargées

**Solution :** Installez `python-dotenv` et ajoutez dans `manage.py` et `wsgi.py` :

```python
from dotenv import load_dotenv
load_dotenv()
```

### Les fichiers statiques ne se chargent pas

**Solution :**
```bash
python manage.py collectstatic --noinput
```

---

## 📋 Checklist de Migration

- [ ] Ancien `settings.py` sauvegardé
- [ ] Nouvelles dépendances installées (`requirements/dev.txt`)
- [ ] Fichier `.env` créé et configuré
- [ ] Migrations appliquées (`python manage.py migrate`)
- [ ] Superutilisateur créé (`python manage.py createsuperuser`)
- [ ] Serveur de développement démarre sans erreur
- [ ] Interface admin accessible
- [ ] API répond correctement
- [ ] Logs s'écrivent dans `logs/`
- [ ] Fichiers media accessibles

---

## 🎯 Avantages de la Nouvelle Structure

### ✅ Séparation des Environnements
- Configuration développement/production séparée
- Plus de sécurité (secrets en variables d'environnement)
- Déploiement facilité

### ✅ Maintenabilité
- Code mieux organisé
- Dépendances séparées par environnement
- Documentation complète

### ✅ Bonnes Pratiques
- Structure conforme aux recommandations Django
- Évolutivité améliorée
- Meilleure collaboration en équipe

---

## 📞 Support

En cas de problème durant la migration :
1. Consultez les logs dans `logs/django.log`
2. Vérifiez le fichier `.env`
3. Consultez `settings_old_backup.py` pour référence
4. Contactez l'équipe technique

---

**Bonne migration ! 🚀**

