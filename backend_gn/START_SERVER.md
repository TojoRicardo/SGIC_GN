# 🚀 Guide de démarrage du serveur Django

## Problème : ERR_CONNECTION_REFUSED

Si vous voyez l'erreur `ERR_CONNECTION_REFUSED` dans le navigateur, cela signifie que le serveur Django n'est pas en cours d'exécution.

## Solution : Démarrer le serveur

### Option 1 : Utiliser le script batch (recommandé)

Double-cliquez sur `runserver.bat` dans le dossier `backend_gn`

### Option 2 : Commande manuelle

Ouvrez un terminal dans le dossier `backend_gn` et exécutez :

```bash
python manage.py runserver
```

Le serveur va automatiquement :
- Détecter un port disponible
- Éviter les ports réservés par Windows (7901-8100)
- Démarrer sur le port 8080 par défaut (ou un autre port disponible)

### Option 3 : Spécifier un port manuellement

```bash
python manage.py runserver 127.0.0.1:8080
```

## Vérification

Une fois le serveur démarré, vous devriez voir :

```
✅ Port 8080 disponible.

Starting development server at http://127.0.0.1:8080/
Quit the server with CTRL-BREAK.
```

## Test de connexion

Ouvrez votre navigateur et allez sur :
- http://127.0.0.1:8080/api/ (page d'accueil de l'API)
- http://127.0.0.1:8080/admin/ (interface d'administration Django)

## Configuration frontend

Le frontend est configuré pour se connecter à `http://127.0.0.1:8080/api/`

Si vous utilisez un autre port, mettez à jour :
- `frontend_gn/src/config/api.js`
- `frontend_gn/src/config/environment.js`

Ou utilisez la variable d'environnement `VITE_API_URL`

