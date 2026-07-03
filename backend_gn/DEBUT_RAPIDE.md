# 🚀 Guide de Démarrage Rapide - Backend Django

## ⚠️ Erreur `ERR_CONNECTION_REFUSED`

Si vous voyez cette erreur dans la console du navigateur :
```
Failed to load resource: net::ERR_CONNECTION_REFUSED
127.0.0.1:3000/api/audit/...
```

**Cela signifie que le serveur Django n'est pas démarré.**

## ✅ Solution : Démarrer le serveur Django

### Option 1 : Démarrage manuel (recommandé)

Ouvrez un terminal dans le dossier `backend_gn` et exécutez :

```bash
cd backend_gn
python manage.py runserver 127.0.0.1:3000
```

**Résultat attendu :**
```
Starting development server at http://127.0.0.1:3000/
Quit the server with CTRL-BREAK.
```

### Option 2 : Port automatique

Si le port 3000 est occupé, Django trouvera automatiquement un port disponible :

```bash
cd backend_gn
python manage.py runserver
```

Le serveur utilisera alors le port 8080 ou un autre port disponible.

### Option 3 : Script de démarrage (Windows)

Créez un fichier `start_backend.bat` dans `backend_gn/` :

```batch
@echo off
cd /d "%~dp0"
python manage.py runserver 127.0.0.1:3000
pause
```

Double-cliquez sur `start_backend.bat` pour démarrer le serveur.

## 🔍 Vérification

### 1. Vérifier que le serveur est démarré

Ouvrez votre navigateur et allez sur :
```
http://127.0.0.1:3000/api/
```

Vous devriez voir une réponse JSON ou une page d'erreur Django (pas "ERR_CONNECTION_REFUSED").

### 2. Vérifier les logs

Dans le terminal où le serveur Django tourne, vous devriez voir les requêtes :
```
[17/Nov/2025 21:50:33] "GET /api/audit/ HTTP/1.1" 200 1234
```

### 3. Vérifier le frontend

Rechargez la page du frontend. Les erreurs `ERR_CONNECTION_REFUSED` devraient disparaître.

## 🔧 Ports utilisés

- **Backend Django** : `127.0.0.1:3000` (ou port automatique)
- **Frontend React** : `127.0.0.1:3002` (ou autre port Vite)
- **Ollama** : `127.0.0.1:11434` (pour LLaMA)

## ⚙️ Configuration

### Changer le port du backend

Si vous voulez utiliser un autre port (ex: 8000) :

```bash
python manage.py runserver 127.0.0.1:8000
```

Puis modifiez `frontend_gn/src/config/api.js` :
```javascript
const DEFAULT_BACKEND_URL = 'http://127.0.0.1:8000/api'
```

### Variables d'environnement

Créez un fichier `.env` dans `backend_gn/` si nécessaire :
```bash
DEBUG=True
DJANGO_SECRET_KEY=votre_cle_secrete
DB_NAME=Gendarmerie_Nationale_db
DB_USER=postgres
DB_PASSWORD=votre_mot_de_passe
```

## 🐛 Dépannage

### Le port 3000 est déjà utilisé

**Solution 1 :** Utiliser un autre port
```bash
python manage.py runserver 127.0.0.1:8080
```

**Solution 2 :** Trouver et arrêter le processus qui utilise le port 3000
```bash
# Windows
netstat -ano | findstr :3000
taskkill /PID <PID> /F

# Linux/Mac
lsof -ti:3000 | xargs kill
```

### Erreur de base de données

Vérifiez que PostgreSQL est démarré et que les migrations sont appliquées :
```bash
python manage.py migrate
```

### Erreur de dépendances

Installez les dépendances Python :
```bash
pip install -r requirements.txt
```

## 📝 Commandes utiles

```bash
# Démarrer le serveur
python manage.py runserver 127.0.0.1:3000

# Appliquer les migrations
python manage.py migrate

# Créer un superutilisateur
python manage.py createsuperuser

# Vérifier LLaMA/Ollama
python manage.py check_llama

# Collecter les fichiers statiques
python manage.py collectstatic --noinput
```

## ✅ Checklist de démarrage

Avant de lancer le frontend, assurez-vous que :

- [ ] ✅ Le serveur Django est démarré sur le port 3000
- [ ] ✅ PostgreSQL est démarré et accessible
- [ ] ✅ Les migrations sont appliquées (`python manage.py migrate`)
- [ ] ✅ Ollama est démarré (pour les descriptions narratives LLaMA)
- [ ] ✅ Le modèle LLaMA 3.1 est téléchargé (`ollama pull llama3.1`)

## 🎯 Ordre de démarrage recommandé

1. **PostgreSQL** (si pas en service)
2. **Ollama** (pour LLaMA)
3. **Backend Django** (`python manage.py runserver 127.0.0.1:3000`)
4. **Frontend React** (`npm run dev`)

---

**Le serveur Django doit être démarré pour que le frontend puisse communiquer avec l'API !** 🚀

