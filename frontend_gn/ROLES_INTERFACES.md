# Interfaces par Rôle - Configuration Complète

## 📋 Vue d'ensemble

Ce document décrit les interfaces et permissions pour chaque rôle utilisateur dans le système SGIC.

## 🔐 Rôles et Permissions

### 1. Enquêteur Principal

**Description** : Responsable des enquêtes, création et gestion complète des dossiers criminels

**Permissions** :
- ✅ Tableau de bord
- ✅ Fiches criminelles (création, modification, suppression)
- ✅ Biométrie (ajout, modification)
- ✅ Rapports (génération, consultation, export)
- ✅ Intelligence Artificielle (reconnaissance faciale, prédiction)
- ✅ Journal d'audit (lecture seule - ses propres actions)
- ✅ Enquêtes (création, modification, clôture)
- ✅ Suspects (création, modification)
- ✅ Preuves (gestion complète)
- ✅ Analyses
- ✅ Notifications
- ✅ **Assignations** (vue et gestion)

**Menu visible** :
- Tableau de bord
- Assignations
- Fiches Criminelles
- Biométrie
- Rapports
- Intelligence Artificielle
- Journal d'audit

**Actions disponibles** :
- Créer, modifier, supprimer des fiches criminelles
- Ajouter des données biométriques
- Générer des rapports
- Utiliser la reconnaissance faciale
- Utiliser l'analyse prédictive
- Confirmer des assignations
- Gérer les enquêtes

---

### 2. Observateur

**Description** : Consultation uniquement, sans modification

**Permissions** :
- ✅ Tableau de bord (vue)
- ✅ Fiches criminelles (vue uniquement)
- ✅ Biométrie (vue uniquement)
- ✅ Rapports (vue et export)
- ✅ Intelligence Artificielle (vue des résultats uniquement)
- ✅ Enquêtes (vue uniquement)
- ✅ Suspects (vue uniquement)
- ✅ Preuves (vue uniquement)
- ✅ Notifications (vue)

**Menu visible** :
- Tableau de bord
- Fiches Criminelles
- Biométrie
- Rapports
- Intelligence Artificielle

**Actions disponibles** :
- Consulter les fiches criminelles
- Consulter les données biométriques
- Consulter les rapports
- Exporter les rapports
- Voir les résultats IA (pas d'utilisation)
- Consulter les enquêtes
- Consulter les notifications

**Actions bloquées** :
- ❌ Création, modification, suppression de fiches
- ❌ Ajout de données biométriques
- ❌ Génération de rapports
- ❌ Utilisation de la reconnaissance faciale
- ❌ Utilisation de l'analyse prédictive
- ❌ Confirmation d'assignations
- ❌ Modification d'enquêtes

---

### 3. Analyste

**Description** : Spécialiste en analyse de données et rapports

**Permissions** :
- ✅ Tableau de bord
- ✅ Fiches criminelles (vue uniquement)
- ✅ Biométrie (vue uniquement)
- ✅ Rapports (génération, consultation, export)
- ✅ Intelligence Artificielle (vue des résultats + analyse prédictive)
- ✅ Journal d'audit (ses propres actions)
- ✅ Analyses
- ✅ Preuves (vue uniquement)
- ✅ Notifications

**Menu visible** :
- Tableau de bord
- Fiches Criminelles
- Biométrie
- Rapports
- Intelligence Artificielle
- Journal d'audit

**Actions disponibles** :
- Consulter les fiches criminelles
- Consulter les données biométriques
- Générer des rapports
- Exporter des rapports
- Utiliser l'analyse prédictive
- Voir les résultats IA
- Consulter ses propres actions dans l'audit
- Consulter les analyses
- Consulter les preuves
- Consulter les notifications

**Actions bloquées** :
- ❌ Création, modification, suppression de fiches
- ❌ Ajout de données biométriques
- ❌ Utilisation de la reconnaissance faciale
- ❌ Confirmation d'assignations
- ❌ Modification d'enquêtes

---

## 🎨 Interface Utilisateur

### Sidebar (Barre Latérale)

Le sidebar affiche automatiquement les éléments de menu selon les permissions de l'utilisateur :

1. **Chargement** : Affiche un indicateur de chargement pendant la récupération des permissions
2. **Filtrage** : Seuls les éléments de menu correspondant aux permissions sont affichés
3. **État vide** : Si aucune permission, affiche "Aucun menu disponible"

### Tableau de Bord

Chaque rôle voit un tableau de bord adapté à ses permissions :
- **Enquêteur Principal** : Vue complète avec statistiques d'enquêtes
- **Observateur** : Vue en lecture seule avec statistiques générales
- **Analyste** : Vue avec focus sur les analyses et rapports

---

## 🔄 Synchronisation Backend/Frontend

### Backend (`backend_gn/utilisateur/permissions.py`)

Les permissions sont définies dans `ROLES_PREDEFINIS` avec le format :
```python
'Enquêteur Principal': {
    'permissions': [
        'dashboard.view',
        'fiches.view',
        'fiches.create',
        # ...
    ],
}
```

### Frontend (`frontend_gn/src/constants/permissions.js`)

Les permissions sont définies dans `ROLE_PERMISSIONS` avec les constantes :
```javascript
'Enquêteur Principal': {
    permissions: [
        PERMISSIONS.DASHBOARD_VIEW,
        PERMISSIONS.FICHES_VIEW,
        PERMISSIONS.FICHES_CREATE,
        // ...
    ],
}
```

### Mapping des Permissions

| Backend | Frontend |
|---------|----------|
| `dashboard.view` | `PERMISSIONS.DASHBOARD_VIEW` |
| `fiches.view` | `PERMISSIONS.FICHES_VIEW` |
| `fiches.create` | `PERMISSIONS.FICHES_CREATE` |
| `biometrie.view` | `PERMISSIONS.BIOMETRIE_VIEW` |
| `reports.view` | `PERMISSIONS.REPORTS_VIEW` |
| `ia.view_results` | `PERMISSIONS.IA_VIEW_RESULTS` |
| `investigations.view` | `PERMISSIONS.INVESTIGATIONS_VIEW` |

---

## 🚀 Test des Interfaces

### Pour tester chaque rôle :

1. **Se connecter avec un compte du rôle souhaité**
2. **Vérifier le sidebar** : Seuls les menus autorisés doivent être visibles
3. **Vérifier les actions** : Les boutons de création/modification doivent être cachés si non autorisés
4. **Vérifier les redirections** : L'utilisateur doit être redirigé vers son tableau de bord approprié

### Vérifications spécifiques :

**Enquêteur Principal** :
- ✅ Peut voir "Assignations" dans le menu
- ✅ Peut créer des fiches criminelles
- ✅ Peut utiliser la reconnaissance faciale
- ✅ Peut confirmer des assignations

**Observateur** :
- ✅ Ne voit pas "Assignations" dans le menu
- ✅ Ne peut pas créer de fiches (bouton caché)
- ✅ Ne peut pas utiliser la reconnaissance faciale
- ✅ Peut seulement consulter

**Analyste** :
- ✅ Ne voit pas "Assignations" dans le menu
- ✅ Peut générer des rapports
- ✅ Peut utiliser l'analyse prédictive
- ✅ Ne peut pas utiliser la reconnaissance faciale

---

## 📝 Notes Importantes

1. **Permissions dynamiques** : Les permissions sont chargées depuis le backend à chaque connexion
2. **Cache** : Les permissions sont mises en cache dans localStorage mais rafraîchies automatiquement
3. **Sécurité** : Les vérifications de permissions sont faites côté serveur ET côté client
4. **Évolutivité** : Pour ajouter un nouveau rôle, modifier les deux fichiers (backend et frontend)

---

## 🔧 Maintenance

### Ajouter une nouvelle permission :

1. **Backend** : Ajouter dans `ROLES_PREDEFINIS` pour chaque rôle concerné
2. **Frontend** : Ajouter dans `PERMISSIONS` et `ROLE_PERMISSIONS`
3. **Menu** : Ajouter dans `MENU_ITEMS` avec la permission requise
4. **Tester** : Vérifier que le menu s'affiche correctement pour chaque rôle

### Modifier les permissions d'un rôle :

1. Modifier `ROLES_PREDEFINIS` dans le backend
2. Modifier `ROLE_PERMISSIONS` dans le frontend
3. Les utilisateurs devront se reconnecter pour voir les changements
4. Ou utiliser `rafraichirUtilisateur()` pour mettre à jour sans reconnexion

