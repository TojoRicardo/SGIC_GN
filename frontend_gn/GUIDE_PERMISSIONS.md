# Guide d'utilisation du système de permissions

Ce guide explique comment utiliser le système de gestion des permissions et des rôles dans l'application.

## Vue d'ensemble

Le système de permissions permet de contrôler l'accès aux fonctionnalités selon le rôle de l'utilisateur :

- **Administrateur Système** : Accès complet à toutes les fonctionnalités
- **Enquêteur Principal** : Gestion complète des dossiers, enquêtes et biométrie
- **Analyste** : Consultation et génération de rapports, analyses prédictives
- **Observateur** : Consultation uniquement (lecture seule)

## 1. Hook `usePermissions`

Le hook principal pour vérifier les permissions :

```jsx
import { usePermissions } from '../hooks/usePermissions';

function MonComposant() {
  const { 
    hasPermission,      // Vérifier une permission
    hasAllPermissions,  // Vérifier plusieurs permissions (toutes)
    hasAnyPermission,   // Vérifier plusieurs permissions (au moins une)
    hasRole,           // Vérifier un rôle
    isAdmin,           // Est administrateur ?
    canModify,         // Peut modifier une ressource ?
    displayRestrictions // Restrictions d'affichage
  } = usePermissions();

  // Exemples
  const canCreate = hasPermission(PERMISSIONS.FICHES_CREATE);
  const canEdit = hasPermission(PERMISSIONS.FICHES_EDIT);
  const isReadOnly = displayRestrictions.isReadOnly;

  return (
    // ...
  );
}
```

## 2. Composants utilitaires

### `RoleBasedUI` - Afficher du contenu selon les permissions

```jsx
import { RoleBasedUI } from '../components/RoleBasedUI';
import { PERMISSIONS } from '../constants/permissions';

// Afficher uniquement si l'utilisateur a la permission
<RoleBasedUI permission={PERMISSIONS.FICHES_CREATE}>
  <button>Créer une fiche</button>
</RoleBasedUI>

// Afficher uniquement pour certains rôles
<RoleBasedUI roles={['Administrateur Système', 'Enquêteur Principal']}>
  <button>Action sensible</button>
</RoleBasedUI>

// Avec un fallback si pas de permission
<RoleBasedUI 
  permission={PERMISSIONS.USERS_VIEW}
  fallback={<p>Accès refusé</p>}
>
  <UserList />
</RoleBasedUI>
```

### `PermissionButton` - Bouton avec permissions

```jsx
import { PermissionButton } from '../components/RoleBasedUI';

// Bouton visible uniquement avec la permission
<PermissionButton
  permission={PERMISSIONS.FICHES_CREATE}
  onClick={handleCreate}
  className="btn-primary"
>
  Créer
</PermissionButton>

// Avec message personnalisé
<PermissionButton
  permission={PERMISSIONS.FICHES_DELETE}
  disabledMessage="Seul un administrateur peut supprimer"
  onClick={handleDelete}
>
  Supprimer
</PermissionButton>
```

### `PermissionSection` - Section entière

```jsx
import { PermissionSection } from '../components/RoleBasedUI';

<PermissionSection 
  permission={PERMISSIONS.ADMIN}
  title="Configuration avancée"
  showPlaceholder={true}
>
  <AdminSettings />
</PermissionSection>
```

### `RoleBadge` - Badge de rôle

```jsx
import { RoleBadge } from '../components/RoleBasedUI';

<RoleBadge role="Administrateur Système" size="md" />
```

## 3. Composants de garde de routes

### `PermissionGuard` - Protéger une route

```jsx
import PermissionGuard from '../router/PermissionGuard';
import { PERMISSIONS } from '../constants/permissions';

// Dans votre router
<Route 
  path="/admin" 
  element={
    <PermissionGuard requiredPermission={PERMISSIONS.USERS_VIEW}>
      <AdminPanel />
    </PermissionGuard>
  } 
/>

// Avec redirection automatique
<Route 
  path="/fiches/create" 
  element={
    <PermissionGuard 
      requiredPermission={PERMISSIONS.FICHES_CREATE}
      redirectToDashboard={true}
    >
      <CreateFiche />
    </PermissionGuard>
  } 
/>
```

### `GardePermissions` - Composant de garde flexible

```jsx
import GardePermissions from '../../components/authentification/GardePermissions';

<GardePermissions 
  permissions={[PERMISSIONS.FICHES_CREATE, PERMISSIONS.FICHES_EDIT]}
  requireAll={false} // Au moins une permission
>
  <FormulaireFiche />
</GardePermissions>

// Avec rôles
<GardePermissions roles={['Administrateur Système']}>
  <AdminPanel />
</GardePermissions>
```

## 4. Menu dynamique

Le menu se filtre automatiquement selon les permissions :

```jsx
import { getFilteredMenuItems } from '../constants/menuItems';
import { usePermissions } from '../hooks/usePermissions';

function Sidebar() {
  const { permissions } = usePermissions();
  const menuItems = getFilteredMenuItems(permissions);

  return (
    <nav>
      {menuItems.map(item => (
        <NavLink key={item.id} to={item.path}>
          <item.icon />
          {item.label}
        </NavLink>
      ))}
    </nav>
  );
}
```

## 5. Exemple complet

```jsx
import React from 'react';
import { usePermissions } from '../hooks/usePermissions';
import { PERMISSIONS } from '../constants/permissions';
import { 
  RoleBasedUI, 
  PermissionButton, 
  PermissionSection,
  RoleBadge 
} from '../components/RoleBasedUI';
import { Trash2, Edit, Eye, Plus } from 'lucide-react';

function FicheCriminelleCard({ fiche }) {
  const { 
    hasPermission, 
    canModify, 
    isAdmin, 
    displayRestrictions 
  } = usePermissions();

  const canEdit = canModify(fiche.createdBy) || isAdmin;

  return (
    <div className="card-pro p-6">
      <div className="flex justify-between items-start mb-4">
        <div>
          <h3 className="font-bold text-lg">{fiche.nom}</h3>
          <p className="text-gray-600">{fiche.description}</p>
        </div>
        <RoleBadge role={fiche.status} size="sm" />
      </div>

      {/* Section visible uniquement avec permission */}
      <PermissionSection 
        permission={PERMISSIONS.BIOMETRIE_VIEW}
        title="Données biométriques"
      >
        <BiometricData data={fiche.biometrics} />
      </PermissionSection>

      {/* Boutons d'action */}
      <div className="flex justify-end space-x-2 mt-4">
        {/* Toujours visible */}
        <button className="btn-secondary">
          <Eye size={16} />
          Voir
        </button>

        {/* Visible avec permission */}
        <PermissionButton
          permission={PERMISSIONS.FICHES_EDIT}
          onClick={() => handleEdit(fiche)}
          className="btn-primary"
          disabled={!canEdit}
          disabledMessage="Vous ne pouvez modifier que vos propres fiches"
        >
          <Edit size={16} />
          Modifier
        </PermissionButton>

        {/* Admin uniquement */}
        <RoleBasedUI permission={PERMISSIONS.FICHES_DELETE}>
          <button 
            onClick={() => handleDelete(fiche)}
            className="btn-danger"
          >
            <Trash2 size={16} />
            Supprimer
          </button>
        </RoleBasedUI>
      </div>

      {/* Alerte mode lecture seule */}
      {displayRestrictions.isReadOnly && (
        <div className="mt-4 p-3 bg-yellow-50 border border-yellow-200 rounded-lg text-sm text-yellow-800">
          Mode consultation uniquement
        </div>
      )}
    </div>
  );
}

// Bouton de création conditionnel
function PageHeader() {
  const { hasPermission } = usePermissions();

  return (
    <div className="flex justify-between items-center">
      <h1>Fiches Criminelles</h1>
      
      <RoleBasedUI permission={PERMISSIONS.FICHES_CREATE}>
        <button className="btn-primary">
          <Plus size={16} />
          Nouvelle fiche
        </button>
      </RoleBasedUI>
    </div>
  );
}
```

## 6. Permissions disponibles

Voir le fichier `src/constants/permissions.js` pour la liste complète des permissions :

- `PERMISSIONS.DASHBOARD_VIEW`
- `PERMISSIONS.FICHES_VIEW`, `FICHES_CREATE`, `FICHES_EDIT`, `FICHES_DELETE`
- `PERMISSIONS.BIOMETRIE_VIEW`, `BIOMETRIE_ADD`, `BIOMETRIE_EDIT`, `BIOMETRIE_DELETE`
- `PERMISSIONS.REPORTS_VIEW`, `REPORTS_CREATE`, `REPORTS_EXPORT`
- `PERMISSIONS.IA_VIEW_RESULTS`, `IA_USE_RECOGNITION`, `IA_USE_PREDICTION`
- `PERMISSIONS.AUDIT_VIEW`, `AUDIT_VIEW_OWN`, `AUDIT_VIEW_ALL`
- `PERMISSIONS.USERS_VIEW`, `USERS_CREATE`, `USERS_EDIT`, `USERS_DELETE`
- `PERMISSIONS.ROLES_VIEW`, `ROLES_MANAGE`

## 7. Bonnes pratiques

1. **Toujours utiliser les constantes** : Utilisez `PERMISSIONS.XXX` au lieu de chaînes en dur
2. **Privilégier les composants utilitaires** : Utilisez `RoleBasedUI` plutôt que des conditions manuelles
3. **Protéger les routes sensibles** : Utilisez `PermissionGuard` sur toutes les routes restreintes
4. **Feedback utilisateur** : Affichez des messages clairs quand une action n'est pas autorisée
5. **Mode lecture seule** : Utilisez `displayRestrictions.isReadOnly` pour adapter l'UI
6. **Désactiver plutôt que cacher** : Pour les actions importantes, désactivez les boutons plutôt que de les cacher complètement

## 8. Page de visualisation des permissions

Une page dédiée permet aux utilisateurs de voir leurs permissions :

- Route : `/mes-permissions`
- Composant : `src/pages/MesPermissions.jsx`
- Affiche le rôle, les permissions actives et les restrictions

```jsx
import { Link } from 'react-router-dom';

<Link to="/mes-permissions">
  Voir mes permissions
</Link>
```

## Résumé

- **usePermissions()** : Hook principal pour vérifier les permissions
- **RoleBasedUI** : Afficher/cacher du contenu selon les permissions
- **PermissionButton** : Bouton avec vérification automatique
- **PermissionGuard** : Protéger les routes
- **GardePermissions** : Protection flexible avec fallback
- **displayRestrictions** : Informations sur les restrictions utilisateur

Le système est conçu pour être simple, flexible et sécurisé. Tous les contrôles frontend sont également validés côté backend.

