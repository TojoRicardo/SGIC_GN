# 🚀 Guide de démarrage rapide

## ⚠️ Erreur : ERR_CONNECTION_REFUSED

Si vous voyez cette erreur dans le navigateur, cela signifie que **le serveur Django n'est pas démarré**.

## ✅ Solution en 3 étapes

### Étape 1 : Ouvrir un terminal dans le dossier backend_gn

```bash
cd backend_gn
```

### Étape 2 : Démarrer le serveur Django

**Option A : Script batch (recommandé)**
- Double-cliquez sur `start_server.bat` ou `runserver.bat`

**Option B : Commande manuelle**
```bash
python manage.py runserver
```

### Étape 3 : Vérifier que le serveur est démarré

Vous devriez voir dans le terminal :
```
✅ Port 8080 disponible.

Starting development server at http://127.0.0.1:8080/
Quit the server with CTRL-BREAK.
```

## 🔍 Vérification

Ouvrez votre navigateur et testez :
- http://127.0.0.1:8080/api/ → Devrait afficher la page d'accueil de l'API
- http://127.0.0.1:8080/admin/ → Devrait afficher la page d'administration Django

Si ces URLs fonctionnent, le frontend pourra se connecter.

## ⚙️ Configuration

- **Port par défaut** : 8080 (évite les ports réservés Windows)
- **Frontend configuré pour** : http://127.0.0.1:8080/api/
- **Détection automatique** : Le script détecte automatiquement un port disponible

## 📝 Notes importantes

1. **Gardez le terminal ouvert** : Le serveur doit rester en cours d'exécution pendant que vous utilisez l'application
2. **Arrêter le serveur** : Appuyez sur `CTRL+C` dans le terminal
3. **Changer de port** : Si nécessaire, utilisez `python manage.py runserver 127.0.0.1:3000`

## 🐛 Dépannage

### Le port 8080 est déjà utilisé
Le script détecte automatiquement un autre port disponible.

### Erreur de permission
Le script évite automatiquement les ports réservés par Windows (7901-8100).

### Le serveur ne démarre pas
1. Vérifiez que Python est installé : `python --version`
2. Vérifiez que vous êtes dans le bon dossier : `cd backend_gn`
3. Vérifiez que les dépendances sont installées : `pip install -r requirements.txt`

