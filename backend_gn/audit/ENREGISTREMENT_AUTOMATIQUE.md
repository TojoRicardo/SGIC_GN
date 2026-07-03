# Enregistrement Automatique dans le Journal d'Audit

## ✅ Actions enregistrées automatiquement

Le système enregistre automatiquement toutes les actions suivantes dans le Journal d'Audit :

### 🔐 Authentification
- **Connexion** : Lorsqu'un utilisateur se connecte
- **Déconnexion** : Lorsqu'un utilisateur se déconnecte

### 📄 Fiches Criminelles
- **Création** : Lors de la création d'une nouvelle fiche
- **Modification** : Lors de la modification d'une fiche existante
- **Suppression** : Lors de la suppression d'une fiche

### 📸 Photos Biométriques
- **Création** : Lors de l'upload d'une photo biométrique
- **Modification** : Lors de la modification d'une photo (qualité, type, etc.)
- **Suppression** : Lors de la suppression d'une photo

### 👆 Empreintes Digitales
- **Création** : Lors de l'upload d'une empreinte
- **Modification** : Lors de la modification d'une empreinte
- **Suppression** : Lors de la suppression d'une empreinte

### 👥 Utilisateurs
- **Création** : Lors de la création d'un nouvel utilisateur
- **Modification** : Lors de la modification d'un utilisateur (sauf auto-modification)
- **Suppression/Suspension** : Lors de la suspension d'un utilisateur

## 🔧 Fonctionnement Technique

### Middleware
Le middleware `AuditMiddleware` stocke l'utilisateur et la requête actuels dans le thread local, permettant aux signals d'y accéder.

### Signals Django
Les signals `post_save` et `post_delete` sont automatiquement déclenchés lors des opérations sur les modèles :
- `CriminalFicheCriminelle`
- `BiometriePhoto`
- `BiometrieEmpreinte`
- `User` (UtilisateurModel)

### Génération de Descriptions
Chaque action génère automatiquement une description intelligente via l'IA locale (Ollama) si disponible, sinon une description par défaut est utilisée.

## 📝 Enregistrement Manuel

Pour enregistrer manuellement une action dans le journal d'audit :

```python
from audit.signals import enregistrer_action_audit

enregistrer_action_audit(
    action='creation',
    ressource='Document',
    ressource_id='123',
    details={'nom_fichier': 'rapport.pdf', 'taille': '2.5 MB'}
)
```

L'utilisateur, l'IP et le User-Agent seront automatiquement récupérés depuis la requête actuelle.

## 🎯 Exemple de Données Enregistrées

Chaque entrée contient :
- **Utilisateur** : Qui a effectué l'action
- **Action** : Type d'action (création, modification, suppression, etc.)
- **Ressource** : Type de ressource concernée
- **Ressource ID** : Identifiant de la ressource
- **Description** : Description intelligente générée par l'IA
- **IP Adresse** : Adresse IP de l'utilisateur
- **User Agent** : Navigateur et système d'exploitation
- **Détails** : Informations complémentaires (JSON)
- **Date** : Date et heure de l'action
- **Statut** : Succès ou échec

## ⚙️ Configuration

Le middleware est automatiquement activé dans `settings.py` :
```python
MIDDLEWARE = [
    ...
    'audit.middleware.AuditMiddleware',  # Après AuthenticationMiddleware
    ...
]
```

Les signals sont automatiquement enregistrés lors du chargement de l'application via `apps.py`.

