# 🏗️ Architecture du Système - SGIC Backend

Documentation détaillée de l'architecture du backend Django.

---

## 📊 Vue d'Ensemble

Le système SGIC (Système de Gestion Intégrée Criminelle) est construit selon une architecture modulaire basée sur Django REST Framework, avec une séparation claire des responsabilités.

```
┌─────────────────────────────────────────────────────────────┐
│                    Frontend React (Port 3002)                │
└───────────────────────────┬─────────────────────────────────┘
                            │ HTTP/REST API
                            │ JWT Authentication
┌───────────────────────────▼─────────────────────────────────┐
│              Backend Django (Port 8000)                      │
│  ┌─────────────────────────────────────────────────────┐   │
│  │           Django REST Framework API Layer            │   │
│  └───────────┬────────────────────────────┬────────────┘   │
│              │                            │                 │
│  ┌───────────▼────────┐      ┌───────────▼────────┐       │
│  │  Business Logic     │      │  Authentication    │       │
│  │  (Services Layer)   │      │  & Permissions     │       │
│  └───────────┬─────────┘      └────────────────────┘       │
│              │                                               │
│  ┌───────────▼─────────────────────────────────────┐       │
│  │           Models Layer (ORM)                     │       │
│  └───────────┬─────────────────────────────────────┘       │
└──────────────┼─────────────────────────────────────────────┘
               │
┌──────────────▼─────────────┐    ┌─────────────────────┐
│   PostgreSQL Database      │    │   Redis Cache       │
└────────────────────────────┘    └─────────────────────┘
               │
┌──────────────▼─────────────┐    ┌─────────────────────┐
│   Media Storage (Local)    │    │   Celery Workers    │
└────────────────────────────┘    └─────────────────────┘
```

---

## 🏛️ Architecture en Couches

### 1. **Couche Présentation (API Layer)**

#### URLs & Views
- **Responsabilité** : Routage des requêtes HTTP et gestion des réponses
- **Technologies** : Django REST Framework ViewSets, APIViews
- **Localisation** : `apps/*/urls.py`, `apps/*/views.py`

```python
# Exemple de structure
apps/utilisateur/
├── urls.py          # Routes de l'application
└── views.py         # ViewSets et APIViews
```

#### Serializers
- **Responsabilité** : Validation et transformation des données (JSON ↔ Python)
- **Technologies** : DRF Serializers
- **Localisation** : `apps/*/serializers.py`

```python
# Exemple
class UtilisateurSerializer(serializers.ModelSerializer):
    class Meta:
        model = UtilisateurModel
        fields = ['id', 'username', 'email', 'role']
```

---

### 2. **Couche Métier (Business Logic Layer)**

#### Services
- **Responsabilité** : Logique métier complexe, orchestration
- **Localisation** : `apps/*/services.py`, `apps/*/services/`

```python
# Exemple
class BiometrieService:
    @staticmethod
    def analyser_photo(photo_id):
        # Logique métier complexe
        pass
```

#### Permissions
- **Responsabilité** : Contrôle d'accès basé sur les rôles
- **Localisation** : `apps/*/permissions.py`

```python
# Exemple
class EstEnqueteurPrincipal(BasePermission):
    def has_permission(self, request, view):
        return request.user.role == 'Enquêteur Principal'
```

---

### 3. **Couche Données (Data Layer)**

#### Models
- **Responsabilité** : Définition des structures de données et relations
- **Technologies** : Django ORM
- **Localisation** : `apps/*/models.py`

```python
# Exemple
class CriminalFicheCriminelle(models.Model):
    numero_fiche = models.CharField(max_length=50, unique=True)
    nom = models.CharField(max_length=200)
    # ... autres champs
```

#### Migrations
- **Responsabilité** : Évolution du schéma de base de données
- **Localisation** : `apps/*/migrations/`

---

## 📦 Modules Principaux

### 1. **Module Utilisateur** (`apps.utilisateur`)

**Responsabilités :**
- Authentification JWT
- Gestion des rôles et permissions
- Audit des connexions
- Profils utilisateurs

**Dépendances :**
- `rest_framework_simplejwt`
- `django-otp` (MFA)

**Endpoints Clés :**
```
POST /api/utilisateur/login/
POST /api/utilisateur/logout/
GET  /api/utilisateur/utilisateurs/
POST /api/utilisateur/register/
```

---

### 2. **Module Criminel** (`apps.criminel`)

**Responsabilités :**
- Gestion des fiches criminelles
- Infractions et historique
- Référentiels (statuts, types)

**Relations :**
- Lié à `apps.biometrie` (photos, empreintes)
- Lié à `apps.intelligence_artificielle` (reconnaissance)

**Endpoints Clés :**
```
GET  /api/criminel/fiches-criminelles/
POST /api/criminel/fiches-criminelles/
GET  /api/criminel/infractions/
```

---

### 3. **Module Biométrie** (`apps.biometrie`)

**Responsabilités :**
- Stockage des photos biométriques
- Stockage des empreintes digitales
- Encodages faciaux
- Validation de qualité

**Technologies :**
- OpenCV (traitement d'images)
- Pillow (manipulation d'images)

**Endpoints Clés :**
```
GET  /api/biometrie/photos/
POST /api/biometrie/photos/
GET  /api/biometrie/empreintes/
```

---

### 4. **Module Intelligence Artificielle** (`apps.intelligence_artificielle`)

**Responsabilités :**
- Reconnaissance faciale (ArcFace)
- Analyse de patterns
- Prédictions comportementales
- Détection d'anomalies

**Technologies :**
- PyTorch (deep learning)
- facenet-pytorch
- scikit-learn

**Architecture IA :**
```
apps/intelligence_artificielle/
├── ai_services/
│   ├── facial_recognition.py    # Reconnaissance faciale
│   ├── pattern_analysis.py      # Analyse de patterns
│   ├── predictive_analytics.py  # Prédictions
│   └── arcface_service.py       # Service ArcFace
├── models/                       # Modèles ML entraînés
└── utils/                        # Utilitaires IA
```

**Endpoints Clés :**
```
POST /api/ia/reconnaissance-faciale/
GET  /api/ia/analyse-predictive/
```

---

### 5. **Module Notification** (`apps.notification`)

**Responsabilités :**
- Notifications en temps réel
- Alertes système
- Historique des notifications

**Mécanismes :**
- Signaux Django (automatique)
- Celery (notifications différées)

**Endpoints Clés :**
```
GET  /api/notifications/
POST /api/notifications/{id}/marquer_lue/
GET  /api/notifications/non_lues/
```

---

### 6. **Module Reports** (`apps.reports`)

**Responsabilités :**
- Génération de rapports PDF
- Export Excel
- Statistiques

**Technologies :**
- ReportLab (PDF)
- openpyxl (Excel)
- matplotlib (graphiques)

**Endpoints Clés :**
```
GET  /api/reports/
POST /api/reports/generer/
```

---

## 🔐 Sécurité

### Authentification

**JWT (JSON Web Tokens) :**
```python
SIMPLE_JWT = {
    'ACCESS_TOKEN_LIFETIME': timedelta(hours=8),
    'REFRESH_TOKEN_LIFETIME': timedelta(days=7),
    'ROTATE_REFRESH_TOKENS': True,
    'BLACKLIST_AFTER_ROTATION': True,
}
```

**Flow d'authentification :**
```
1. Login → Access Token + Refresh Token
2. Requêtes avec Access Token (Bearer)
3. Refresh Token pour renouveler l'Access Token
4. Blacklist des anciens Refresh Tokens
```

### Permissions

**Système de Rôles :**
- **Administrateur Système** : Tous les droits
- **Enquêteur Principal** : Gestion des fiches, accès complet
- **Analyste** : Lecture + analyse IA
- **Observateur** : Lecture seule

**Implémentation :**
```python
class BiometriePourEnqueteur(BasePermission):
    def has_permission(self, request, view):
        return request.user.role in [
            'Administrateur Système',
            'Enquêteur Principal'
        ]
```

---

## 🔄 Flux de Données

### Exemple : Création d'une Fiche Criminelle avec Photo

```
1. Frontend envoie POST /api/criminel/fiches-criminelles/
   ├─ Données JSON (nom, prenom, etc.)
   └─ Photo (multipart/form-data)

2. View reçoit la requête
   └─ Validation des permissions

3. Serializer valide les données
   └─ Création du modèle CriminalFicheCriminelle

4. Signal post_save déclenché
   └─ Notification créée automatiquement

5. Photo uploadée → BiometrieService
   ├─ Validation de la qualité
   ├─ Génération de l'encodage facial (IA)
   └─ Stockage dans BiometriePhoto

6. Réponse JSON retournée au Frontend
```

---

## 🗄️ Base de Données

### Schéma Principal

```sql
-- Tables principales
utilisateur_utilisateurmodel
criminel_criminalfichecriminelle
criminel_infraction
biometrie_biometriephoto
biometrie_biometrieempreinte
intelligence_artificielle_reconnaissancefaciale
notification_notification

-- Relations clés
CriminalFicheCriminelle
  ├── 1:N → Infraction
  ├── 1:N → BiometriePhoto
  └── 1:N → BiometrieEmpreinte
```

### Indexation

```python
class CriminalFicheCriminelle(models.Model):
    class Meta:
        indexes = [
            models.Index(fields=['numero_fiche']),
            models.Index(fields=['nom', 'prenom']),
            models.Index(fields=['date_creation']),
        ]
```

---

## 🚀 Performance

### Caching

**Strategy :**
- Redis pour le cache applicatif
- Cache des requêtes fréquentes (listes de référence)
- Cache des résultats IA (encodages)

```python
from django.core.cache import cache

def get_statuts_fiche():
    statuts = cache.get('statuts_fiche')
    if not statuts:
        statuts = RefStatutFiche.objects.all()
        cache.set('statuts_fiche', statuts, 3600)
    return statuts
```

### Optimisation des Requêtes

**select_related & prefetch_related :**
```python
# Éviter le N+1 problem
fiches = CriminalFicheCriminelle.objects.select_related(
    'statut_fiche',
    'statut_affaire'
).prefetch_related(
    'infractions',
    'photos_biometriques'
)
```

---

## 🔧 Tâches Asynchrones (Celery)

### Configuration

```python
CELERY_BROKER_URL = 'redis://localhost:6379/0'
CELERY_RESULT_BACKEND = 'redis://localhost:6379/0'
```

### Tâches Typiques

```python
@shared_task
def generer_rapport_mensuel():
    """Génère le rapport mensuel des activités"""
    pass

@shared_task
def nettoyer_anciennes_notifications():
    """Supprime les notifications de plus de 30 jours"""
    pass

@shared_task
def analyser_photo_biometrique(photo_id):
    """Analyse asynchrone d'une photo biométrique"""
    pass
```

---

## 📊 Monitoring & Logs

### Structure des Logs

```
logs/
├── django.log         # Logs généraux Django
├── access.log         # Logs d'accès (Gunicorn)
└── error.log          # Logs d'erreurs (Gunicorn)
```

### Niveaux de Log

```python
LOGGING = {
    'loggers': {
        'django': {'level': 'INFO'},
        'apps': {'level': 'DEBUG'},  # Nos applications
    }
}
```

---

## 🧪 Tests

### Structure

```
apps/utilisateur/
├── tests/
│   ├── test_models.py
│   ├── test_views.py
│   ├── test_serializers.py
│   └── test_permissions.py
```

### Stratégie de Test

- **Unit Tests** : Modèles, serializers, services
- **Integration Tests** : API endpoints
- **Performance Tests** : Requêtes optimisées

---

## 🔄 CI/CD (Recommandations)

### Pipeline Proposé

```yaml
1. Linting (flake8, black)
2. Tests unitaires
3. Tests d'intégration
4. Analyse de sécurité
5. Build Docker
6. Déploiement staging
7. Tests E2E
8. Déploiement production
```

---

## 📈 Évolutivité

### Horizontale

- **Gunicorn workers** : Augmenter le nombre de workers
- **Load Balancer** : Nginx en frontal
- **Database replication** : Master-Slave PostgreSQL

### Verticale

- Augmentation des ressources serveur
- Optimisation des requêtes
- Utilisation du cache

---

## 📚 Références

- [Django Documentation](https://docs.djangoproject.com/)
- [DRF Best Practices](https://www.django-rest-framework.org/)
- [12-Factor App](https://12factor.net/)
- [REST API Design](https://restfulapi.net/)

---

**Version Architecture** : 1.0  
**Dernière mise à jour** : Octobre 2024

