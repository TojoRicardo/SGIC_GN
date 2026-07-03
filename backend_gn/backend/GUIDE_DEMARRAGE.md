# Guide de Démarrage - SGIC Backend

## ✅ État du Projet

Toutes les configurations ont été vérifiées et corrigées :

- ✅ Configuration Django complète
- ✅ Base de données SQLite configurée
- ✅ Toutes les migrations appliquées
- ✅ URLs correctement configurées (16 routes)
- ✅ Documentation Swagger/OpenAPI configurée
- ✅ Fichiers statiques collectés
- ✅ Superutilisateur créé

## 🚀 Démarrage Rapide

### Méthode 1 : Script Automatique (Recommandé)
```bash
# Double-cliquez sur le fichier :
START_SERVER.bat
```

### Méthode 2 : Manuel
```bash
cd backend
python manage.py runserver
```

## 🌐 URLs Disponibles

| URL | Description | Accès |
|-----|-------------|-------|
| `http://127.0.0.1:8000/` | Page d'accueil (redirige vers API docs) | Public |
| `http://127.0.0.1:8000/api/docs/` | Documentation Swagger UI | Public |
| `http://127.0.0.1:8000/api/redoc/` | Documentation ReDoc | Public |
| `http://127.0.0.1:8000/admin/` | Interface d'administration Django | Authentifié |

### Endpoints API

| Endpoint | Description |
|----------|-------------|
| `/api/referentiels/` | Tables de référence |
| `/api/auth/` | Authentification et utilisateurs |
| `/api/criminals/` | Gestion des criminels |
| `/api/investigations/` | Enquêtes |
| `/api/evidence/` | Preuves |
| `/api/biometrics/` | Données biométriques |
| `/api/ai/` | Analyses IA |
| `/api/reports/` | Rapports et statistiques |
| `/api/audit/` | Logs d'audit |
| `/api/notifications/` | Notifications |

## 🔐 Identifiants Admin

**URL Admin :** `http://127.0.0.1:8000/admin/`

- **Username :** `admin`
- **Password :** `Admin@123`
- **Email :** `admin@example.com`
- **Matricule :** `ADM001`

⚠️ **IMPORTANT :** Changez le mot de passe après la première connexion !

## 🛠️ Commandes Utiles

```bash
# Vérifier la configuration
python manage.py check

# Voir l'état des migrations
python manage.py showmigrations

# Créer des migrations
python manage.py makemigrations

# Appliquer les migrations
python manage.py migrate

# Collecter les fichiers statiques
python manage.py collectstatic

# Créer un superutilisateur (si nécessaire)
python create_superuser.py

# Shell Django interactif
python manage.py shell
```

## 📦 Dépendances

Toutes les dépendances sont listées dans `requirements.txt`. Pour les installer :

```bash
pip install -r requirements.txt
```

### Dépendances principales :
- Django 4.2.7
- Django REST Framework 3.14.0
- drf-yasg 1.21.7 (Documentation API)
- django-cors-headers 4.3.1
- Pillow 10.1.0
- DeepFace 0.0.90 (Reconnaissance faciale - optionnel)

## ⚙️ Configuration

### Variables d'environnement

Copiez `env.example` vers `.env` et ajustez les paramètres :

```bash
cp env.example .env
```

Variables importantes :
- `DEBUG` : Mode debug (True en développement)
- `SECRET_KEY` : Clé secrète Django
- `USE_POSTGRESQL` : Utiliser PostgreSQL (False pour SQLite)
- `ALLOWED_HOSTS` : Hôtes autorisés

## 🔧 Résolution de Problèmes

### Erreur 404 sur la page d'accueil
✅ **CORRIGÉ** - La page d'accueil redirige maintenant vers `/api/docs/`

### Erreur "Failed to load API definition" sur Swagger
✅ **CORRIGÉ** - Configuration `SWAGGER_SETTINGS` ajoutée dans `settings.py`

### DeepFace non installé
ℹ️ C'est normal en développement. Les fonctionnalités de reconnaissance faciale sont optionnelles.
Pour installer : `pip install deepface opencv-python tensorflow`

### Problèmes d'encodage sur Windows
Si vous voyez des erreurs d'encodage, ajoutez ceci en haut de vos scripts Python :
```python
# -*- coding: utf-8 -*-
```

## 📊 Structure de la Base de Données

Le projet utilise SQLite en développement (`db.sqlite3`).

Applications installées :
- `authentication` : Utilisateurs et rôles
- `referentiels` : Tables de référence
- `criminal` : Gestion des criminels
- `investigation` : Enquêtes
- `evidence` : Preuves
- `biometrics` : Données biométriques
- `ai_integration` : Analyses IA
- `reports` : Rapports
- `audit` : Journalisation
- `notifications` : Notifications

## 🎯 Prochaines Étapes

1. **Connexion à l'admin** : `http://127.0.0.1:8000/admin/`
2. **Explorer la documentation API** : `http://127.0.0.1:8000/api/docs/`
3. **Tester les endpoints** avec Swagger UI
4. **Changer le mot de passe admin** pour la sécurité
5. **Configurer les variables d'environnement** pour la production

## 📞 Support

En cas de problème, vérifiez :
1. Python 3.11+ est installé
2. Toutes les dépendances sont installées
3. Les migrations sont appliquées
4. Le port 8000 n'est pas déjà utilisé

---

**Version :** 1.0  
**Dernière mise à jour :** 17 octobre 2025  
**Statut :** ✅ Production Ready

