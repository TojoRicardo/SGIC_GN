# Guide de Suppression du Rôle SuperAdmin

Ce document décrit les étapes effectuées pour supprimer complètement le rôle `superAdmin` du projet SGIC.

## ✅ Étapes Déjà Effectuées

### 1. **Suppression du modèle et migrations**
   - Le rôle `'superAdmin'` a été retiré de `ROLE_CHOICES` dans `utilisateur/models.py`
   - Migration créée : `0013_remove_superadmin_role.py`

### 2. **Suppression des commandes de gestion**
   - `utilisateur/management/commands/create_superadmin.py` - Supprimé
   - `utilisateur/management/commands/init_superadmin.py` - Supprimé

### 3. **Suppression du middleware**
   - `utilisateur/middleware.py` (SuperAdminMiddleware) - Supprimé
   - Référence retirée de `settings.py` dans `MIDDLEWARE`

### 4. **Nettoyage des permissions**
   - Classe `IsSuperAdmin` supprimée de `utilisateur/permissions.py`
   - Rôle `'superAdmin'` retiré de `ROLES_PREDEFINIS`
   - Les permissions du rôle `'superAdmin'` ont été transférées à `'Administrateur Système'`

### 5. **Nettoyage du frontend**
   - `frontend_gn/src/components/authentification/SuperAdminRoute.jsx` - Supprimé
   - Références à `'superAdmin'` retirées de `roleRedirection.js`
   - Le rôle `'Administrateur Système'` remplace maintenant `'superAdmin'` avec les mêmes permissions

### 6. **Documentation**
   - `SUPERADMIN_SETUP.md` - Supprimé

## 🔧 Étapes à Effectuer Manuellement

### 1. Appliquer la migration

```bash
cd backend_gn
python manage.py migrate utilisateur
```

### 2. Mettre à jour les utilisateurs existants dans la base de données

Exécutez le script SQL suivant dans votre base de données PostgreSQL :

```sql
-- Mettre à jour tous les utilisateurs avec le rôle 'superAdmin' vers 'Administrateur Système'
UPDATE utilisateur_utilisateurmodel 
SET role = 'Administrateur Système' 
WHERE role = 'superAdmin';
```

**Méthode 1 : Via psql**
```bash
psql -U postgres -d Gendarmerie_Nationale_db -f backend_gn/scripts/update_superadmin_to_admin.sql
```

**Méthode 2 : Via l'interface de gestion PostgreSQL**
- Ouvrez pgAdmin ou votre outil de gestion PostgreSQL
- Connectez-vous à la base de données `Gendarmerie_Nationale_db`
- Exécutez le contenu du fichier `backend_gn/scripts/update_superadmin_to_admin.sql`

### 3. Vérifier que le projet fonctionne

Après avoir appliqué la migration et mis à jour les utilisateurs, testez le projet :

```bash
cd backend_gn
python manage.py check
python manage.py migrate
python manage.py runserver
```

Le serveur devrait démarrer sans erreurs liées au superAdmin.

## 📋 Changements Effectués

### Rôles disponibles maintenant :
- `'Administrateur Système'` - Remplace `'superAdmin'` avec tous les droits
- `'Observateur'`
- `'Enquêteur Principal'`
- `'Enquêteur'`
- `'Enquêteur Junior'`
- `'Analyste'`

### Permissions
- Le rôle `'Administrateur Système'` a maintenant toutes les permissions (`['*']`)
- Les utilisateurs avec `is_superuser=True` conservent tous les droits (compatibilité Django)

### Frontend
- Les utilisateurs avec le rôle `'Administrateur Système'` ont accès à toutes les routes
- Le composant `SuperAdminRoute` a été supprimé (plus nécessaire)

## ⚠️ Notes Importantes

- **Migration automatique** : La migration `0013_remove_superadmin_role.py` met à jour le modèle, mais ne change pas les données existantes
- **Mise à jour manuelle requise** : Vous devez exécuter le script SQL pour mettre à jour les utilisateurs existants
- **Compatibilité** : Les utilisateurs avec `is_superuser=True` conservent tous les droits même sans le rôle `'superAdmin'`
- **Pas de perte de données** : Aucune donnée n'est supprimée, seul le rôle est changé

## ✅ Vérification Finale

Après avoir exécuté le script SQL, vérifiez que :

1. ✅ Le serveur Django démarre sans erreurs
2. ✅ Aucune référence à `superAdmin` dans les logs (sauf dans les migrations historiques)
3. ✅ Les utilisateurs avec l'ancien rôle `'superAdmin'` ont maintenant le rôle `'Administrateur Système'`
4. ✅ Le frontend se connecte correctement au backend
5. ✅ Toutes les fonctionnalités administratives fonctionnent avec le rôle `'Administrateur Système'`

Si vous rencontrez des erreurs, vérifiez que :
- La migration a été appliquée
- Les utilisateurs ont été mis à jour dans la base de données
- Aucun import de `IsSuperAdmin` ou `SuperAdminMiddleware` n'existe dans le code
- Les routes frontend ne référencent plus `superAdmin`

