# 📜 Changelog - SGIC Backend

Tous les changements notables de ce projet seront documentés dans ce fichier.

Le format est basé sur [Keep a Changelog](https://keepachangelog.com/fr/1.0.0/),
et ce projet adhère au [Semantic Versioning](https://semver.org/lang/fr/).

---

## [Non publié]

### À venir
- Intégration avec système de messagerie interne
- Module de planification d'interventions
- Export de données en format CSV

---

## [1.0.0] - 2024-10-27

### ✨ Ajouté

#### Structure du Projet
- **Configuration modulaire des settings** (`settings/base.py`, `dev.py`, `prod.py`, `test.py`)
- **Structure requirements/** avec séparation dev/prod
- **Dossiers** : `static/`, `scripts/`, `logs/`
- **Fichiers de documentation** : README.md, INSTALLATION.md, ARCHITECTURE.md
- **.gitignore** complet pour environnements Python/Django

#### Modules Fonctionnels
- **Module Utilisateur** : Authentification JWT, gestion des rôles
- **Module Criminel** : Fiches criminelles, infractions, historique
- **Module Biométrie** : Photos biométriques, empreintes digitales
- **Module IA** : Reconnaissance faciale avec ArcFace
- **Module Notification** : Notifications en temps réel
- **Module Reports** : Génération de rapports PDF/Excel

#### Fonctionnalités
- Authentification JWT avec refresh tokens
- Système de permissions basé sur les rôles
- Upload et traitement d'images biométriques
- Reconnaissance faciale automatisée
- Notifications automatiques via signaux Django
- Génération de rapports statistiques

#### Sécurité
- Blacklist des refresh tokens JWT
- Validation stricte des mots de passe
- CORS configuré correctement
- CSRF protection activée
- Séparation des secrets en variables d'environnement

### 🔧 Modifié
- Migration de `settings.py` vers structure modulaire
- Optimisation des requêtes avec `select_related` et `prefetch_related`
- Amélioration du système de logging
- Configuration Redis pour le cache

### 🐛 Corrigé
- Problème de validation des empreintes digitales
- Bug de doublon dans les numéros de fiche
- Correction des permissions sur certains endpoints
- Fix des migrations conflictuelles

### 📚 Documentation
- README.md complet avec instructions
- Guide d'installation détaillé
- Documentation de l'architecture
- Guide de contribution
- Guide de migration

---

## [0.9.0] - 2024-10-15

### ✨ Ajouté
- Module d'intelligence artificielle de base
- Intégration ArcFace pour reconnaissance faciale
- Service de traitement d'images

### 🔧 Modifié
- Refactoring du module biométrie
- Amélioration des performances de recherche

### 🐛 Corrigé
- Bug de chargement des photos
- Problème de cache Redis

---

## [0.8.0] - 2024-10-01

### ✨ Ajouté
- Module de notifications
- Système d'alertes automatiques
- Celery pour tâches asynchrones

### 🔧 Modifié
- Amélioration de l'interface admin Django
- Optimisation des sérialiseurs

---

## [0.7.0] - 2024-09-15

### ✨ Ajouté
- Module de génération de rapports
- Export PDF et Excel
- Graphiques statistiques

### 🐛 Corrigé
- Bug de pagination sur liste des criminels
- Problème d'encodage UTF-8

---

## [0.6.0] - 2024-09-01

### ✨ Ajouté
- Module biométrie complet
- Upload d'empreintes digitales
- Validation de qualité des images

### 🔧 Modifié
- Amélioration du stockage des fichiers media
- Optimisation du modèle BiometriePhoto

---

## [0.5.0] - 2024-08-15

### ✨ Ajouté
- Module des fiches criminelles
- Gestion des infractions
- Historique des affaires

### 🔧 Modifié
- Refactoring des modèles
- Ajout d'index sur les champs fréquemment recherchés

---

## [0.4.0] - 2024-08-01

### ✨ Ajouté
- Système de permissions avancé
- Rôles utilisateurs (Admin, Enquêteur, Analyste, Observateur)
- Audit des actions utilisateurs

### 🐛 Corrigé
- Problème de connexion multiple
- Bug de session expirée

---

## [0.3.0] - 2024-07-15

### ✨ Ajouté
- Authentification JWT complète
- Endpoints login/logout
- Refresh token mechanism

### 🔧 Modifié
- Migration de TokenAuthentication vers JWT
- Amélioration de la sécurité

---

## [0.2.0] - 2024-07-01

### ✨ Ajouté
- Module utilisateur de base
- Modèle utilisateur personnalisé
- Interface admin Django

### 🔧 Modifié
- Configuration PostgreSQL
- Structure des applications

---

## [0.1.0] - 2024-06-15

### ✨ Ajouté
- Initialisation du projet Django
- Configuration de base
- Django REST Framework
- Structure des applications

---

## Légende des Types de Changements

- ✨ **Ajouté** : Nouvelles fonctionnalités
- 🔧 **Modifié** : Changements dans fonctionnalités existantes
- 🗑️ **Déprécié** : Fonctionnalités bientôt supprimées
- 🐛 **Corrigé** : Corrections de bugs
- 🔒 **Sécurité** : Corrections de vulnérabilités
- 📚 **Documentation** : Changements uniquement documentation

---

## Versions à Venir

### [1.1.0] - Prévu pour Novembre 2024
- Module de géolocalisation des incidents
- Intégration avec système de cartographie
- Amélioration de l'IA avec de nouveaux modèles

### [1.2.0] - Prévu pour Décembre 2024
- Application mobile (API optimisée)
- Mode hors-ligne
- Synchronisation automatique

---

**Note** : Les dates et versions sont indicatives et peuvent être modifiées selon les priorités du projet.

