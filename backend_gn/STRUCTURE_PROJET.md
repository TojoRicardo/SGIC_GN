# 📁 Structure Détaillée du Projet - SGIC Gendarmerie Nationale

## 🎯 Vue d'Ensemble

**Type:** Backend REST API  
**Framework:** Django 4.2.7 + Django REST Framework  
**Base de données:** PostgreSQL  
**Authentification:** JWT (Simple JWT)  
**Architecture:** Modulaire (6 applications Django)

---

## 📂 Arborescence Complète

```
backend_gn/
│
├── backend_gn/                          # Répertoire racine du projet
│   ├── backend_gn/                      # Configuration Django principale
│   │   ├── __init__.py
│   │   ├── settings.py                  # ⚠️ Configuration générale
│   │   ├── settings_secure.py           # Configuration sécurisée
│   │   ├── urls.py                      # ✅ Routes principales
│   │   ├── wsgi.py                      # WSGI pour déploiement
│   │   └── asgi.py                      # ASGI pour WebSocket
│   │
│   ├── Utilisateur/                     # 👤 Application Gestion Utilisateurs
│   │   ├── models.py                    # ✅ Custom User Model
│   │   ├── views.py                     # API endpoints
│   │   ├── serializers.py               # Sérializers DRF
│   │   ├── urls.py                      # Routes utilisateurs
│   │   ├── permissions.py               # Permissions personnalisées
│   │   ├── validators.py                # Validateurs
│   │   ├── middleware.py                # Middleware personnalisé
│   │   ├── session_tracker.py           # Tracking des sessions
│   │   ├── audit_middleware.py          # Audit des actions
│   │   ├── models_connection.py         # Modèles connexion
│   │   ├── views_connection.py          # Vues connexion
│   │   ├── serializers_connection.py    # Sérializers connexion
│   │   ├── management/
│   │   │   └── commands/
│   │   │       ├── create_superuser_custom.py
│   │   │       ├── create_test_users.py
│   │   │       └── cleanup_sessions.py
│   │   └── migrations/                  # 7 migrations
│   │
│   ├── Criminel/                        # 🔍 Application Fiches Criminelles
│   │   ├── models.py                    # ✅ Modèles (Fiche, Infraction)
│   │   ├── views.py                     # API CRUD
│   │   ├── serializers.py               # Sérializers
│   │   ├── urls.py                      # Routes criminels
│   │   ├── admin.py                     # Interface admin
│   │   └── migrations/                  # 8 migrations
│   │
│   ├── Biometrie/                       # 👁️ Application Biométrie
│   │   ├── models.py                    # ✅ Photos, Empreintes, Paumes
│   │   ├── views.py                     # API biométrie
│   │   ├── serializers.py               # Sérializers
│   │   ├── urls.py                      # Routes simple
│   │   ├── urls_simple.py               # Routes simplifiées
│   │   ├── services.py                  # Services métier
│   │   ├── permissions.py               # Permissions
│   │   ├── face_recognition_service.py  # Service reconnaissance
│   │   ├── utils/
│   │   │   └── __init__.py
│   │   ├── management/
│   │   │   └── commands/
│   │   │       └── test_facial_recognition.py
│   │   └── migrations/                  # 5 migrations
│   │
│   ├── intelligence_artificielle/       # 🤖 Application IA
│   │   ├── models.py                    # ✅ Modèles IA
│   │   ├── views.py                     # ✅ API IA (ViewSets)
│   │   ├── serializers.py               # Sérializers IA
│   │   ├── urls.py                      # Routes IA
│   │   ├── services.py                  # Services IA
│   │   ├── ai_services/
│   │   │   ├── __init__.py
│   │   │   ├── analyse_statistique.py   # ✅ Analyses stats
│   │   │   ├── analyse_predictive.py    # ✅ Prédictions
│   │   │   ├── matching_intelligent.py  # ✅ Matching
│   │   │   ├── pattern_correlation.py   # ✅ Patterns
│   │   │   ├── alert_system.py          # ✅ Alertes
│   │   │   └── prediction_recherche.py  # ✅ Recherche
│   │   ├── utils/
│   │   │   ├── face_recognition_arcface.py  # ArcFace
│   │   │   ├── face_detection.py
│   │   │   ├── image_preprocessing.py
│   │   │   └── similarity_calculator.py
│   │   ├── management/
│   │   │   └── commands/
│   │   │       ├── test_arcface.py
│   │   │       └── setup_arcface.py
│   │   ├── migrations/                  # 3 migrations
│   │   ├── README_ARCFACE.md            # 📖 Documentation
│   │   ├── INSTALLATION_ARCFACE.md      # 📖 Installation
│   │   ├── EXEMPLES_UTILISATION.md      # 📖 Exemples
│   │   ├── LIVRABLE_ARCFACE.md          # 📖 Livrable
│   │   └── test_arcface_api.py          # Tests
│   │
│   ├── Notification/                    # 🔔 Application Notifications
│   │   ├── models.py                    # ✅ Modèle Notification
│   │   ├── views.py                     # API notifications
│   │   ├── serializers.py               # Sérializers
│   │   ├── urls.py                      # Routes
│   │   ├── signals.py                   # Signaux Django
│   │   ├── utils.py                     # Utilitaires
│   │   ├── management/
│   │   │   └── commands/
│   │   │       ├── cleanup_notifications.py
│   │   │       ├── send_test_notification.py
│   │   │       └── ...
│   │   └── migrations/                  # 2 migrations
│   │
│   ├── Reports/                         # 📊 Application Rapports
│   │   ├── models.py                    # Modèles rapports
│   │   ├── views.py                     # ✅ Génération rapports
│   │   ├── urls.py                      # Routes
│   │   └── admin.py                     # Admin
│   │
│   ├── media/                           # 📁 Fichiers uploadés
│   │   ├── biometrie/
│   │   │   ├── photos/                  # Photos biométriques
│   │   │   └── empreintes/              # Empreintes digitales
│   │   └── criminels/
│   │       └── photos/                  # Photos criminels
│   │
│   ├── venv/                            # 🐍 Environnement virtuel principal
│   ├── arcface_env/                     # 🐍 Environnement ArcFace
│   │
│   ├── manage.py                        # ✅ Commande Django
│   ├── requirements.txt                 # ✅ Dépendances (66 packages)
│   ├── env_example.txt                  # Exemple variables env
│   │
│   ├── .gitignore                       # ✅ Git ignore (créé)
│   ├── RAPPORT_VERIFICATION.md          # ✅ Rapport complet (nouveau)
│   ├── SECURITE_CHECKLIST.md            # ✅ Checklist sécurité (nouveau)
│   └── STRUCTURE_PROJET.md              # ✅ Ce fichier (nouveau)
```

---

## 🎯 Applications et Responsabilités

### 1. **Utilisateur** 👤
**Rôle:** Gestion complète des utilisateurs et authentification

**Fonctionnalités:**
- Custom User Model Django
- Authentification JWT (access + refresh tokens)
- Gestion des rôles et permissions
- Tracking des sessions
- Audit des actions
- Middleware personnalisé
- Management commands

**Modèles principaux:**
- `UtilisateurModel` (Custom User)
- `UserSession` (Sessions)
- `AuditLog` (Logs d'audit)

**Endpoints:**
- `/api/utilisateur/login/`
- `/api/utilisateur/logout/`
- `/api/utilisateur/register/`
- `/api/utilisateur/utilisateurs/`
- `/api/utilisateur/roles/`

---

### 2. **Criminel** 🔍
**Rôle:** Gestion des fiches criminelles et infractions

**Fonctionnalités:**
- CRUD fiches criminelles
- Génération automatique numéros
- Gestion des infractions
- Statuts et types
- Relations ForeignKey
- Upload photos criminels

**Modèles principaux:**
- `CriminalFicheCriminelle`
- `CriminalInfraction`
- `CriminalTypeInfraction`
- `RefStatutFiche`
- `RefStatutAffaire`
- `RefTypeInfraction`

**Endpoints:**
- `/api/criminel/fiches-criminelles/`
- `/api/criminel/infractions/`
- `/api/criminel/types-infractions/`
- `/api/criminel/statuts-fiche/`
- `/api/criminel/statuts-affaire/`

---

### 3. **Biometrie** 👁️
**Rôle:** Gestion des données biométriques

**Fonctionnalités:**
- Stockage photos biométriques
- Empreintes digitales
- Empreintes palmaires
- Encodages faciaux
- Scores de qualité
- Conformité CNIL/légale
- Service de reconnaissance

**Modèles principaux:**
- `BiometriePhoto` (Photos faces/profils)
- `BiometrieEmpreinte` (Empreintes digitales)
- `BiometriePaume` (Empreintes palmaires)
- `BiometrieScanResultat` (Résultats scans)

**Endpoints:**
- `/api/biometrie/photos/`
- `/api/biometrie/empreintes/`
- `/api/biometrie/paumes/`
- `/api/biometrie/photos/par_criminel/`

---

### 4. **intelligence_artificielle** 🤖
**Rôle:** IA, reconnaissance faciale, analyses prédictives

**Fonctionnalités:**
- Reconnaissance faciale ArcFace
- Analyses statistiques crimes
- Prédictions tendances
- Matching intelligent
- Détection de patterns
- Corrélations
- Système d'alertes

**Modèles principaux:**
- `IAReconnaissanceFaciale`
- `IAAnalyseStatistique`
- `IAMatchBiometrique`
- `IAPrediction`
- `IAPattern`
- `IACorrelation`

**Services IA:**
- `AnalyseStatistiqueService`
- `AnalysePredictiveService`
- `MatchingIntelligentService`
- `PatternCorrelationService`
- `AlertSystemService`
- `PredictionRechercheService`

**Endpoints:**
- `/api/ia/reconnaissance-faciale/`
- `/api/ia/analyse-statistique/`
- `/api/ia/matching-biometrique/`
- `/api/ia/predictions/`
- `/api/ia/patterns/`
- `/api/ia/correlations/`

---

### 5. **Notification** 🔔
**Rôle:** Système de notifications en temps réel

**Fonctionnalités:**
- Notifications push
- Types variés (info, alerte, erreur)
- Marquage lu/non lu
- Nettoyage automatique
- Signaux Django
- Management commands

**Modèles principaux:**
- `Notification`

**Endpoints:**
- `/api/notifications/`
- `/api/notifications/non_lues/`
- `/api/notifications/count_non_lues/`
- `/api/notifications/{id}/marquer_lue/`
- `/api/notifications/marquer_toutes_lues/`

---

### 6. **Reports** 📊
**Rôle:** Génération de rapports et exports

**Fonctionnalités:**
- Rapports PDF
- Exports Excel
- Statistiques
- Visualisations

**Endpoints:**
- `/api/reports/`

---

## 🔧 Technologies et Packages Clés

### Framework & API
- Django 4.2.7
- Django REST Framework 3.14.0
- djangorestframework-simplejwt 5.3.0

### Intelligence Artificielle
- PyTorch ≥2.0.0
- torchvision ≥0.15.0
- facenet-pytorch ≥2.5.3
- opencv-python 4.12.0.88

### Analyse de Données
- pandas ≥2.3.0
- numpy 2.2.6
- scikit-learn ≥1.7.0
- matplotlib 3.10.7

### Base de Données
- PostgreSQL (psycopg2-binary 2.9.9)

### Sécurité
- bcrypt 4.3.0
- cryptography ≥46.0.0
- PyJWT 2.10.1
- django-otp 1.6.1

### Tâches Asynchrones
- Celery 5.3.4
- Redis 5.0.1

### Documents
- reportlab 4.0.7
- weasyprint 60.1
- python-docx 1.2.0

---

## 📊 Statistiques du Projet

| Métrique | Valeur |
|----------|--------|
| **Applications** | 6 apps Django |
| **Modèles** | ~20 modèles |
| **Migrations** | 25+ migrations |
| **Endpoints API** | ~50+ endpoints |
| **Services IA** | 6 services |
| **Management Commands** | ~10 commandes |
| **Packages Python** | 66 packages |
| **Lignes de code** | ~5000+ lignes |

---

## 🗄️ Schéma Base de Données (Simplifié)

```
┌─────────────────────┐
│  UtilisateurModel   │
└──────────┬──────────┘
           │
           ├───────────────────────────────┐
           │                               │
┌──────────▼──────────┐       ┌───────────▼────────────┐
│ CriminalFiche       │       │  Notification          │
│ Criminelle          │       └────────────────────────┘
└──────────┬──────────┘
           │
           ├─────────┬─────────┬──────────┐
           │         │         │          │
┌──────────▼───┐ ┌───▼─────┐ ┌▼────────┐ ┌▼──────────┐
│ Biometrie    │ │Criminal │ │IA       │ │IA         │
│ Photo        │ │Infrac   │ │Reconnai │ │Match      │
└──────────────┘ └─────────┘ └─────────┘ └───────────┘
```

---

## 🔐 Sécurité

### Authentification
- JWT avec access & refresh tokens
- Blacklist des tokens révoqués
- Durée de vie configurable

### Permissions
- Permissions par rôle
- Middleware d'audit
- Tracking des sessions

### Données Sensibles
- ⚠️ À améliorer: Variables d'environnement
- ⚠️ À améliorer: CORS restrictions
- ✅ Validation des entrées
- ✅ Chiffrement bcrypt

---

## 🚀 Déploiement

### Développement
```bash
python manage.py runserver
```

### Production
```bash
gunicorn backend_gn.wsgi:application --bind 0.0.0.0:8000
```

### Celery (Tâches asynchrones)
```bash
celery -A backend_gn worker -l info
celery -A backend_gn beat -l info
```

---

## 📖 Documentation Disponible

1. **RAPPORT_VERIFICATION.md** - Rapport complet d'analyse
2. **SECURITE_CHECKLIST.md** - Actions de sécurité
3. **STRUCTURE_PROJET.md** - Ce fichier
4. **README_ARCFACE.md** - Documentation ArcFace
5. **INSTALLATION_ARCFACE.md** - Installation ArcFace
6. **EXEMPLES_UTILISATION.md** - Exemples d'utilisation IA

---

## ✅ État Actuel

**Version:** 1.0.0  
**Statut:** ✅ Fonctionnel en développement  
**Production Ready:** ⚠️ Nécessite sécurisation (voir SECURITE_CHECKLIST.md)

### Points Forts
✅ Architecture modulaire propre  
✅ API REST complète  
✅ IA intégrée (ArcFace)  
✅ Documentation présente  
✅ Migrations à jour  
✅ Code sans erreurs linter

### À Améliorer
⚠️ Sécurité (variables d'environnement)  
⚠️ CORS trop permissif  
⚠️ Configuration production  
⚠️ Tests unitaires  
⚠️ Logging configuré

---

**🎯 Pour plus de détails, consultez RAPPORT_VERIFICATION.md**

