# Module Centralisation

Module Django complet pour la centralisation des données des provinces (6 provinces au total).

## Objectif

Ce module permet à chaque province (ayant son propre sous-système local) d'envoyer ou synchroniser ses données (criminels, enquêtes, rapports, empreintes, etc.) vers un serveur central via une API sécurisée.

## Fonctionnalités

- **Réception des données** : Recevoir les données JSON des provinces via API REST
- **Stockage des métadonnées** : Stocker les métadonnées (province, date, statut de synchronisation)
- **Consultation** : Permettre au super admin de consulter les données reçues, leur état et leur provenance
- **Journal d'audit** : Enregistrer automatiquement toutes les actions importantes
- **Tableau de bord** : Interface HTML pour visualiser les statistiques et activités

## Structure

```
centralisation/
├── models.py              # Modèles Province, DataSync, AuditLog
├── serializers.py         # Serializers DRF pour les API REST
├── views.py               # Views API REST + vues HTML
├── urls.py                # Configuration des routes
├── admin.py               # Interface d'administration Django
├── permissions.py         # Permissions personnalisées
├── services/
│   ├── sync_service.py    # Service de synchronisation
│   └── audit_service.py   # Service d'audit
├── templates/
│   └── centralisation/
│       ├── dashboard.html # Tableau de bord HTML
│       └── details.html   # Détails d'une synchronisation
└── static/
    └── centralisation/
        ├── css/           # Styles CSS
        ├── js/            # Scripts JavaScript
        └── img/           # Images
```

## Modèles

### Province
- `nom` : Nom de la province
- `code` : Code de la province (unique)
- `responsable` : Utilisateur responsable de la province (ForeignKey)
- `est_actif` : Statut actif/inactif

### DataSync
- `type_donnee` : Type de données (criminel, enquete, rapport, empreinte, photo, dossier, preuve, autre)
- `province` : Province source (ForeignKey)
- `statut_sync` : Statut de synchronisation (en_attente, recu, traite, erreur, rejete)
- `date_envoi` : Date d'envoi depuis la province
- `date_reception` : Date de réception sur le serveur central
- `date_traitement` : Date de traitement
- `contenu` : Contenu JSON des données
- `nombre_elements` : Nombre d'éléments dans le contenu
- `message_erreur` : Message d'erreur (si applicable)
- `traite_par` : Utilisateur ayant traité la synchronisation

### AuditLog
- `action` : Type d'action (sync_reception, sync_traitement, sync_erreur, etc.)
- `utilisateur` : Utilisateur ayant effectué l'action
- `date_action` : Date de l'action
- `description` : Description de l'action
- `province` : Province concernée (optionnel)
- `data_sync` : Synchronisation concernée (optionnel)
- `details` : Détails supplémentaires (JSON)
- `ip_address` : Adresse IP
- `user_agent` : User Agent

## API Endpoints

### Synchronisation
- `POST /api/centralisation/sync/` : Recevoir des données depuis une province
- `GET /api/centralisation/test-connection/` : Tester la connexion

### Provinces
- `GET /api/centralisation/provinces/` : Liste des provinces
- `POST /api/centralisation/provinces/` : Créer une province (super admin uniquement)
- `GET /api/centralisation/provinces/{id}/` : Détails d'une province
- `PUT /api/centralisation/provinces/{id}/` : Modifier une province (super admin uniquement)
- `DELETE /api/centralisation/provinces/{id}/` : Supprimer une province (super admin uniquement)

### Synchronisations
- `GET /api/centralisation/syncs/` : Liste des synchronisations
- `POST /api/centralisation/syncs/` : Créer une synchronisation
- `GET /api/centralisation/syncs/{id}/` : Détails d'une synchronisation
- `POST /api/centralisation/syncs/{id}/traiter/` : Traiter une synchronisation (super admin uniquement)
- `POST /api/centralisation/syncs/{id}/rejeter/` : Rejeter une synchronisation (super admin uniquement)

### Audit
- `GET /api/centralisation/audit/` : Liste des actions d'audit
- `GET /api/centralisation/audit/{id}/` : Détails d'une action d'audit

### Tableau de bord
- `GET /api/centralisation/dashboard/` : Statistiques du tableau de bord (API)
- `GET /api/centralisation/dashboard.html` : Tableau de bord HTML

## Permissions

- **SuperAdmin** : Accès total (lecture/écriture) à toutes les provinces
- **AdminProvince** : Accès restreint (envoi/synchronisation uniquement de ses données)
- **Responsable de province** : Peut consulter uniquement les données de sa province

## Services

### SyncService
- `recevoir_donnees()` : Recevoir un paquet de données JSON depuis une province
- `traiter_synchronisation()` : Traiter une synchronisation reçue
- `rejeter_synchronisation()` : Rejeter une synchronisation
- `sync_with_central()` : Méthode utilitaire pour les sous-systèmes provinciaux

### AuditService
- `enregistrer_action()` : Enregistrer une action dans le journal d'audit
- `enregistrer_sync_reception()` : Enregistrer une réception de synchronisation
- `enregistrer_sync_traitement()` : Enregistrer un traitement de synchronisation
- `enregistrer_sync_erreur()` : Enregistrer une erreur de synchronisation

## Commandes de gestion

### Créer un super admin
```bash
python manage.py create_superadmin
```

Options :
- `--username` : Nom d'utilisateur (défaut: superadmin)
- `--email` : Email (défaut: superadmin@gendarmerie.gov)
- `--password` : Mot de passe (si non fourni, sera demandé)
- `--noinput` : Ne pas demander d'interaction utilisateur

## Utilisation

### 1. Appliquer les migrations
```bash
python manage.py migrate centralisation
```

### 2. Créer un super admin
```bash
python manage.py create_superadmin
```

### 3. Créer des provinces
Via l'interface d'administration Django ou via l'API REST

### 4. Synchroniser des données depuis une province
```python
from centralisation.services.sync_service import SyncService

# Exemple d'utilisation
data_sync = SyncService.recevoir_donnees(
    province_id=1,
    type_donnee='criminel',
    contenu_json={'data': [...]},
    date_envoi=None,
    utilisateur=request.user,
    request=request
)
```

### 5. Utiliser la méthode sync_with_central() depuis un sous-système provincial
```python
from centralisation.services.sync_service import SyncService

# Envoyer des données vers le serveur central
response = SyncService.sync_with_central(
    province_code='PA',
    type_donnee='criminel',
    donnees={'data': [...]},
    api_url='https://central.example.com',
    token='your_jwt_token'
)
```

## Format de données pour la synchronisation

```json
{
    "province_code": "PA",
    "type_donnee": "criminel",
    "contenu": {
        "data": [
            {
                "id": 1,
                "nom": "John Doe",
                "infractions": [...]
            }
        ]
    },
    "date_envoi": "2024-01-01T12:00:00Z"
}
```

## Interface d'administration Django

Le module est entièrement intégré à l'interface d'administration Django :
- Gestion des provinces
- Consultation des synchronisations
- Consultation du journal d'audit
- Actions en masse (marquer comme traité, marquer comme erreur)

## Sécurité

- Authentification JWT requise pour tous les endpoints
- Permissions basées sur les rôles (super admin, responsable de province)
- Journal d'audit complet pour la traçabilité
- Validation des données avant stockage

## Notes

- Le module est déjà intégré dans `INSTALLED_APPS` et `urls.py`
- Les migrations sont prêtes à être appliquées
- Les templates HTML nécessitent une authentification
- Les fichiers statiques sont servis automatiquement en mode développement

