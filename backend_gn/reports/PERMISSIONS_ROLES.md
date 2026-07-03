# Permissions pour la génération de PDF - Rôles et Permissions

## Vue : FicheCriminellePDFViewV2

### Permission requise
La génération de PDF nécessite l'une des permissions suivantes :
- `reports.create` : Permission de créer/générer des rapports
- `reports.export` : Permission d'exporter des rapports

### Rôles actifs dans le projet

> **Note** : Le rôle "Enquêteur Junior" existe dans les modèles pour compatibilité avec d'anciennes données, mais n'est pas utilisé dans le projet actuel.

### Rôles et leurs permissions

#### 1. Enquêteur Principal
- **Rôle backend** : `Enquêteur Principal`
- **Rôle affiché dans PDF** : `Enquêteur Principal`
- **Permissions** :
  - ✅ `reports.view` : Consulter les rapports
  - ✅ `reports.create` : Générer des rapports
  - ✅ `reports.export` : Exporter des rapports
- **Résultat** : ✅ **Peut générer des PDFs**

#### 2. Analyste / Analyste Judiciaire
- **Rôle backend** : `Analyste`
- **Rôle affiché dans PDF** : `Analyste Judiciaire`
- **Permissions** :
  - ✅ `reports.view` : Consulter les rapports
  - ✅ `reports.create` : Générer des rapports
  - ✅ `reports.export` : Exporter des rapports
- **Résultat** : ✅ **Peut générer des PDFs**

#### 3. Observateur / Observateur Externe
- **Rôle backend** : `Observateur`
- **Rôle affiché dans PDF** : `Observateur Externe`
- **Permissions** :
  - ✅ `reports.view` : Consulter les rapports
  - ❌ `reports.create` : **N'a PAS** la permission de créer des rapports
  - ✅ `reports.export` : Exporter des rapports
- **Résultat** : ✅ **Peut générer des PDFs** (via `reports.export`)

> **Note** : Les Observateurs peuvent générer des PDFs car ils ont la permission `reports.export`, ce qui est logique car générer un PDF d'une fiche criminelle est considéré comme une action d'export/consultation plutôt que de création.

### Autres rôles

#### Administrateur Système
- **Permissions** : Toutes les permissions (`*`)
- **Résultat** : ✅ **Peut générer des PDFs**

#### Enquêteur (standard)
- **Permissions** :
  - ✅ `reports.view`
  - ✅ `reports.create`
  - ❌ `reports.export`
- **Résultat** : ✅ **Peut générer des PDFs** (via `reports.create`)

## Implémentation

### Permission personnalisée
La classe `CanGeneratePDF` dans `backend_gn/reports/permissions.py` vérifie que l'utilisateur a soit `reports.create` soit `reports.export`.

### Vue protégée
La vue `FicheCriminellePDFViewV2` utilise :
```python
permission_classes = [IsAuthenticated, CanGeneratePDF]
```

### Affichage dans le PDF
Le footer du PDF affiche :
- Le nom de l'utilisateur qui a généré le PDF
- Le rôle formaté (mapping backend → frontend)
- La date et l'heure de génération

### Mapping des rôles dans le PDF
- `Enquêteur Principal` → `Enquêteur Principal`
- `Analyste` → `Analyste Judiciaire`
- `Observateur` → `Observateur Externe`

