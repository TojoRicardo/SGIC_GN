# Guide de Suppression de la Centralisation

Ce document décrit les étapes effectuées pour supprimer complètement le module de centralisation du projet SGIC.

## ✅ Étapes Déjà Effectuées

1. **Suppression de l'application Django**
   - Le dossier `backend_gn/centralisation/` a été complètement supprimé

2. **Nettoyage de la configuration Django**
   - `'centralisation'` retiré de `INSTALLED_APPS` dans `settings.py`
   - Routes `centralisation/` supprimées de `urls.py`
   - Références dans `api_home()` supprimées

3. **Nettoyage du frontend**
   - Mention "Centralisation" retirée de `roleRedirection.js`

## 🔧 Étapes à Effectuer Manuellement

### 1. Supprimer les tables de la base de données

Exécutez le script SQL suivant dans votre base de données PostgreSQL :

```sql
-- Supprimer les tables dans l'ordre (en respectant les contraintes de clés étrangères)
DROP TABLE IF EXISTS centralisation_synchronisation CASCADE;
DROP TABLE IF EXISTS centralisation_province CASCADE;

-- Supprimer les séquences associées (si elles existent)
DROP SEQUENCE IF EXISTS centralisation_synchronisation_id_seq CASCADE;
DROP SEQUENCE IF EXISTS centralisation_province_id_seq CASCADE;
```

**Méthode 1 : Via psql**
```bash
psql -U postgres -d Gendarmerie_Nationale_db -f backend_gn/scripts/remove_centralisation_tables.sql
```

**Méthode 2 : Via l'interface de gestion PostgreSQL**
- Ouvrez pgAdmin ou votre outil de gestion PostgreSQL
- Connectez-vous à la base de données `Gendarmerie_Nationale_db`
- Exécutez le contenu du fichier `backend_gn/scripts/remove_centralisation_tables.sql`

### 2. Vérifier que le projet fonctionne

Après avoir supprimé les tables, testez le projet :

```bash
cd backend_gn
python manage.py check
python manage.py migrate
python manage.py runserver
```

Le serveur devrait démarrer sans erreurs liées à la centralisation.

### 3. Vérifier le frontend

Démarrez le frontend et vérifiez qu'il n'y a pas d'erreurs :

```bash
cd frontend_gn
npm run dev
```

## 📋 Fichiers Supprimés

- `backend_gn/centralisation/` (dossier complet)
  - `models.py` (modèles Province, Synchronisation)
  - `views.py` (vues API et dashboard)
  - `urls.py` (routes)
  - `serializers.py` (sérialiseurs DRF)
  - `admin.py` (configuration admin)
  - `permissions.py` (permissions personnalisées)
  - `services/` (services de synchronisation et audit)
  - `utils/` (utilitaires)
  - `templates/` (templates HTML)
  - `static/` (fichiers statiques)
  - `migrations/` (toutes les migrations)
  - `management/` (commandes de gestion)

## ⚠️ Notes Importantes

- Le dossier `centralisation/` à la racine du projet est un projet séparé et n'a pas été supprimé
- Les mentions de "province" dans les fiches criminelles (`CreerFicheCriminelle.jsx`, `ModifierFicheCriminelle.jsx`) sont légitimes et ne sont pas liées à la centralisation
- Le mot "centralisé" dans "services centralisé" (fichier `intelligence_artificielle/services.py`) est un simple adjectif et n'est pas lié au module de centralisation

## ✅ Vérification Finale

Après avoir exécuté le script SQL, vérifiez que :

1. ✅ Le serveur Django démarre sans erreurs
2. ✅ Aucune référence à `centralisation` dans les logs
3. ✅ Le frontend se connecte correctement au backend
4. ✅ Toutes les autres fonctionnalités fonctionnent normalement

Si vous rencontrez des erreurs, vérifiez que :
- Les tables ont bien été supprimées de la base de données
- Aucun import de `centralisation` n'existe dans le code
- Les migrations Django sont à jour

