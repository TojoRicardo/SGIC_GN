# Guide de Démarrage du Serveur Django

## Problème : Erreur "Le serveur Django n'est pas démarré"

Si vous voyez cette erreur dans le navigateur :
```
ERR_CONNECTION_REFUSED
Le serveur Django n'est pas démarré. Veuillez démarrer le serveur avec "python manage.py runserver" dans le dossier backend_gn.
```

## Solutions

### Méthode 1 : Utiliser le script batch (Recommandé)

1. Ouvrez un terminal dans le dossier `backend_gn`
2. Double-cliquez sur `demarrer_serveur.bat`
   - Ou exécutez : `.\demarrer_serveur.bat`

Le serveur démarrera automatiquement sur le port **3000**.

### Méthode 2 : Commande manuelle

1. Ouvrez un terminal dans le dossier `backend_gn`
2. Exécutez :
   ```bash
   python manage.py runserver 3000
   ```

### Méthode 3 : Port automatique

1. Ouvrez un terminal dans le dossier `backend_gn`
2. Exécutez :
   ```bash
   python manage.py runserver
   ```
   Le serveur trouvera automatiquement un port disponible (8080, 3000, etc.)

## Vérifier que le serveur fonctionne

### Dans le terminal Django, vous devriez voir :
```
Starting development server at http://127.0.0.1:3000/
Quit the server with CTRL-BREAK.
```

### Tester dans le navigateur :
- Ouvrez : `http://127.0.0.1:3000/api/utilisateur/login/`
- Vous devriez voir une page Django (même si c'est une erreur, cela confirme que le serveur fonctionne)

## Problèmes courants

### Port déjà utilisé

Si vous voyez :
```
Error: That port is already in use.
```

**Solution :**
1. Trouvez le processus qui utilise le port :
   ```bash
   netstat -ano | findstr :3000
   ```
2. Tuez le processus :
   ```bash
   taskkill /F /PID <PID>
   ```
3. Redémarrez le serveur

### Permission refusée

Si vous voyez :
```
Error: You don't have permission to access that port.
```

**Solution :**
- Le script `manage.py` détecte automatiquement un port disponible
- Utilisez simplement : `python manage.py runserver`

## Arrêter le serveur

Dans le terminal où le serveur tourne, appuyez sur :
- **CTRL+C** (Windows/Linux)
- **CTRL+BREAK** (Windows)

## Configuration Frontend

Le frontend est configuré pour se connecter au port **3000** par défaut.

Si vous changez le port, mettez à jour :
- `frontend_gn/src/config/api.js`
- `frontend_gn/src/config/environment.js`

