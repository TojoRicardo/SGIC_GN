# 📘 Guide d'utilisation - Système JWT Corrigé

## 🚀 Démarrage rapide

### 1. Créer un utilisateur de test (si pas déjà fait)

```bash
cd backend_gn
python manage.py createsuperuser
```

Remplissez les informations demandées :
- Username: admin
- Email: admin@test.com
- Password: admin123

### 2. Démarrer le serveur

```bash
python manage.py runserver
```

Le serveur démarre sur : `http://127.0.0.1:8000`

### 3. Tester la configuration JWT

Testez directement depuis votre frontend ou utilisez un outil comme Postman/Insomnia pour tester les endpoints.

---

## 📡 Utilisation dans votre application

### Frontend - Connexion

```javascript
// Exemple avec fetch
const login = async (email, password) => {
  const response = await fetch('http://127.0.0.1:8000/utilisateur/login/', {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
    },
    body: JSON.stringify({ email, password })
  });
  
  const data = await response.json();
  
  // Sauvegarder les tokens
  localStorage.setItem('access_token', data.access);
  localStorage.setItem('refresh_token', data.refresh);
  localStorage.setItem('user', JSON.stringify(data.user));
  
  console.log('✅ Connecté pour 8 heures !');
  return data;
};
```

### Frontend - Utiliser le token

```javascript
// Pour chaque requête API
const headers = {
  'Authorization': `Bearer ${localStorage.getItem('access_token')}`,
  'Content-Type': 'application/json',
};

// Exemple
fetch('http://127.0.0.1:8000/utilisateur/api/', {
  headers: headers
}).then(response => response.json());
```

### Frontend - Rafraîchir le token

```javascript
const refreshToken = async () => {
  const refresh = localStorage.getItem('refresh_token');
  
  const response = await fetch('http://127.0.0.1:8000/auth/token/refresh/', {
    method: 'POST',
    headers: {
      'Content-Type': 'application/json',
    },
    body: JSON.stringify({ refresh })
  });
  
  const data = await response.json();
  
  // Sauvegarder les nouveaux tokens
  localStorage.setItem('access_token', data.access);
  if (data.refresh) {
    localStorage.setItem('refresh_token', data.refresh);
  }
  
  console.log('✅ Token rafraîchi !');
  return data.access;
};
```

### Frontend - Gestion automatique (déjà implémenté dans votre projet)

Votre frontend a déjà ces fichiers :
- `src/hooks/useTokenRefresh.js` ✅
- `src/services/tokenRefresh.js` ✅
- `src/components/TokenRefreshManager.jsx` ✅

Ils gèrent automatiquement le refresh !

---

## ⏱️ Durées de vie configurées

| Token | Durée | Détails |
|-------|-------|---------|
| **Access Token** | **8 heures** | Pour les requêtes API |
| **Refresh Token** | **7 jours** | Pour renouveler l'access token |
| **Vérification** | **2 minutes** | Frontend vérifie toutes les 2 min |
| **Seuil refresh** | **10 minutes** | Refresh si < 10 min avant expiration |

---

## 🔒 Sécurité

### ✅ Fonctionnalités activées :

1. **Rotation des refresh tokens** 
   - Un nouveau refresh token est généré à chaque utilisation
   - L'ancien est automatiquement invalidé

2. **Blacklist des tokens**
   - Les anciens tokens sont ajoutés à une blacklist
   - Impossible de réutiliser un token expiré ou révoqué

3. **Mise à jour de la dernière connexion**
   - Le champ `derniere_connexion` est automatiquement mis à jour

---

## 🛠️ Commandes utiles

### Voir les tokens en base de données

```bash
python manage.py shell
```

```python
from rest_framework_simplejwt.token_blacklist.models import OutstandingToken, BlacklistedToken

# Voir tous les tokens actifs
print(OutstandingToken.objects.count())

# Voir les tokens blacklistés
print(BlacklistedToken.objects.count())
```

### Nettoyer les vieux tokens

```bash
python manage.py flushexpiredtokens
```

Cela supprime les tokens expirés de la base de données.

---

## 📊 Structure de la base de données

Nouvelles tables créées par JWT :

```
token_blacklist_outstandingtoken
├── id
├── user_id (FK vers Utilisateur_utilisateurmodel)
├── jti (unique token identifier)
├── token (le refresh token complet)
├── created_at
└── expires_at

token_blacklist_blacklistedtoken
├── id
├── token_id (FK vers outstandingtoken)
└── blacklisted_at
```

---

## ❌ Résolution de problèmes

### Problème : "Token is invalid or expired"

**Solution** : Utilisez le refresh token pour obtenir un nouveau access token

```javascript
await refreshToken();
```

### Problème : "No refresh token available"

**Solution** : L'utilisateur doit se reconnecter

```javascript
await login(email, password);
```

### Problème : 401 Unauthorized

**Vérifications** :
1. Le token est-il dans le header Authorization ?
2. Format correct : `Bearer <token>` ?
3. Le token est-il expiré ?
4. L'utilisateur existe-t-il toujours ?

---

## 🎯 Conseils d'utilisation

### ✅ FAIRE :
- Stocker les tokens en localStorage (déjà fait)
- Rafraîchir automatiquement le token (déjà fait)
- Gérer les erreurs 401 avec refresh automatique
- Nettoyer périodiquement les vieux tokens

### ❌ NE PAS FAIRE :
- Stocker les tokens dans les cookies sans HttpOnly
- Partager le SECRET_KEY
- Oublier de gérer l'expiration
- Faire des requêtes sans Bearer token

---

## 🎉 Résultat final

### Avant :
```
❌ Token expire en 5 minutes
❌ Perte constante de données
❌ Pas de refresh automatique
❌ Mauvaise expérience utilisateur
```

### Après :
```
✅ Token valide 8 HEURES
✅ Refresh automatique avant expiration
✅ 7 jours de validité du refresh token
✅ Sécurité renforcée avec blacklist
✅ Expérience utilisateur fluide
```

---

## 📞 Support

Si vous avez des questions ou des problèmes :

1. Vérifiez que le serveur est démarré
2. Testez avec le script `test_jwt_token.py`
3. Consultez les logs du serveur Django
4. Vérifiez la console du navigateur (F12)

---

**✨ Votre système JWT est maintenant complètement opérationnel ! ✨**

