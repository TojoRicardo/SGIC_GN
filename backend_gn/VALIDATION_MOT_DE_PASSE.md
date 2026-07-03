# 🔐 Validation des Mots de Passe

## 📋 Règles de Validation

Le système exige maintenant des mots de passe robustes pour tous les utilisateurs. Voici les critères obligatoires :

### ✅ Critères Obligatoires

| Critère | Description | Exemple |
|---------|-------------|---------|
| **Longueur minimale** | Au moins 8 caractères | `Exemple123!` |
| **Lettre majuscule** | Au moins une lettre A-Z | `E`xemple123! |
| **Lettre minuscule** | Au moins une lettre a-z | `e`xemple123! |
| **Chiffre** | Au moins un chiffre 0-9 | Exemple`123`! |
| **Symbole spécial** | Au moins un symbole `!@#$%^&*()_+-=[]{}|;:,.<>?` | Exemple123`!` |

### ❌ Mots de Passe Interdits

Les mots de passe courants suivants sont **interdits** :
- `password`, `password123`
- `12345678`, `1234567890`, `123456789`
- `qwerty`, `abc123`
- `admin`, `admin123`
- `letmein`, `welcome`, `monkey`

### ✅ Exemples de Mots de Passe Valides

```
✅ Securite2025!
✅ Gendarme@2024
✅ MotDeP@sse123
✅ Pr0tect!on#2025
✅ C0mpl3x&Pass
```

### ❌ Exemples de Mots de Passe Invalides

```
❌ admin123          → Mot de passe trop commun
❌ password          → Mot de passe trop commun
❌ court7!           → Moins de 8 caractères
❌ sansmajuscule1!   → Pas de lettre majuscule
❌ SANSMINUSCULE1!   → Pas de lettre minuscule
❌ SansChiffre!      → Pas de chiffre
❌ SansSymbole123    → Pas de symbole spécial
```

---

## 🔄 Changement de Mot de Passe

### API Endpoint

```http
POST /api/utilisateur/change-password/
Authorization: Bearer <token>
Content-Type: application/json
```

### Requête

```json
{
  "old_password": "AncienMotDePasse123!",
  "new_password": "NouveauMotDePasse456@",
  "confirm_password": "NouveauMotDePasse456@"
}
```

### Réponse Succès (200 OK)

```json
{
  "message": "Mot de passe modifié avec succès."
}
```

### Réponses d'Erreur (400 Bad Request)

#### 1. Ancien mot de passe incorrect

```json
{
  "old_password": ["L'ancien mot de passe est incorrect."]
}
```

#### 2. Nouveau mot de passe trop faible

```json
{
  "new_password": ["Le mot de passe doit contenir au moins 8 caractères."]
}
```

ou

```json
{
  "new_password": ["Le mot de passe doit contenir au moins une lettre majuscule (A-Z)."]
}
```

#### 3. Confirmation incorrecte

```json
{
  "confirm_password": ["Les mots de passe ne correspondent pas."]
}
```

#### 4. Nouveau mot de passe identique à l'ancien

```json
{
  "new_password": ["Le nouveau mot de passe doit être différent de l'ancien."]
}
```

---

## 🔧 Utilisation dans le Frontend

### Service JavaScript

```javascript
import { changePassword } from '../services/authService'

// Fonction pour changer le mot de passe
const handleChangePassword = async (oldPassword, newPassword, confirmPassword) => {
  try {
    const result = await changePassword({
      old_password: oldPassword,
      new_password: newPassword,
      confirm_password: confirmPassword
    })
    
    // Succès
    console.log(result.message)
    alert('Mot de passe modifié avec succès!')
    
  } catch (error) {
    // Gestion des erreurs
    if (error.errors) {
      // Erreurs spécifiques aux champs
      if (error.errors.old_password) {
        console.error('Erreur ancien mot de passe:', error.errors.old_password)
      }
      if (error.errors.new_password) {
        console.error('Erreur nouveau mot de passe:', error.errors.new_password)
      }
      if (error.errors.confirm_password) {
        console.error('Erreur confirmation:', error.errors.confirm_password)
      }
    }
    
    // Message général
    console.error(error.message)
    alert(error.message)
  }
}
```

---

## 📝 Validation lors de la Création d'Utilisateur

Les mêmes règles s'appliquent lors de la création ou de la mise à jour d'un utilisateur via l'API :

```http
POST /api/utilisateur/utilisateurs/
Authorization: Bearer <token>
Content-Type: application/json
```

```json
{
  "username": "nouveau_user",
  "email": "nouveau@gn.mg",
  "password": "MotDePasse123!",
  "confirm_password": "MotDePasse123!",
  "nom": "Doe",
  "prenom": "John",
  "role": "Observateur"
}
```

Si le mot de passe ne respecte pas les critères :

```json
{
  "password": ["Le mot de passe doit contenir au moins un symbole spécial (!@#$%^&*()_+-=[]{}|;:,.<>?)."]
}
```

---

## 🛠️ Fichiers Modifiés

### Backend

| Fichier | Description |
|---------|-------------|
| `Utilisateur/validators.py` | Fonctions de validation du mot de passe |
| `Utilisateur/serializers.py` | `ChangePasswordSerializer` et validation dans `UtilisateurCreateSerializer` |
| `Utilisateur/views.py` | `ChangePasswordView` pour l'endpoint de changement de mot de passe |
| `Utilisateur/urls.py` | Route `/change-password/` |

### Frontend

| Fichier | Description |
|---------|-------------|
| `services/authService.js` | Fonction `changePassword()` avec gestion d'erreurs améliorée |

---

## 🧪 Tests

### Test 1 : Mot de passe trop court

```bash
curl -X POST http://localhost:8000/api/utilisateur/change-password/ \
  -H "Authorization: Bearer <token>" \
  -H "Content-Type: application/json" \
  -d '{
    "old_password": "Admin123!",
    "new_password": "Court1!",
    "confirm_password": "Court1!"
  }'
```

**Réponse attendue :**
```json
{
  "new_password": ["Le mot de passe doit contenir au moins 8 caractères."]
}
```

### Test 2 : Mot de passe sans symbole

```bash
curl -X POST http://localhost:8000/api/utilisateur/change-password/ \
  -H "Authorization: Bearer <token>" \
  -H "Content-Type: application/json" \
  -d '{
    "old_password": "Admin123!",
    "new_password": "SansSymbole123",
    "confirm_password": "SansSymbole123"
  }'
```

**Réponse attendue :**
```json
{
  "new_password": ["Le mot de passe doit contenir au moins un symbole spécial (!@#$%^&*()_+-=[]{}|;:,.<>?)."]
}
```

### Test 3 : Mot de passe valide

```bash
curl -X POST http://localhost:8000/api/utilisateur/change-password/ \
  -H "Authorization: Bearer <token>" \
  -H "Content-Type: application/json" \
  -d '{
    "old_password": "Admin123!",
    "new_password": "NouveauSecure456@",
    "confirm_password": "NouveauSecure456@"
  }'
```

**Réponse attendue :**
```json
{
  "message": "Mot de passe modifié avec succès."
}
```

---

## 🔒 Sécurité

### Bonnes Pratiques Implémentées

1. ✅ **Validation côté serveur** : Toutes les validations sont effectuées sur le backend
2. ✅ **Hashage sécurisé** : Les mots de passe sont hashés avec `set_password()` de Django
3. ✅ **Vérification de l'ancien mot de passe** : Empêche les changements non autorisés
4. ✅ **Empêcher la réutilisation** : Le nouveau mot de passe doit être différent de l'ancien
5. ✅ **Messages d'erreur clairs** : Aide l'utilisateur à créer un mot de passe conforme
6. ✅ **Protection contre les mots de passe communs** : Liste noire des mots de passe courants

### Recommandations Supplémentaires

Pour renforcer encore la sécurité, vous pourriez ajouter :

- **Historique des mots de passe** : Empêcher la réutilisation des 5 derniers mots de passe
- **Expiration des mots de passe** : Forcer un changement tous les 90 jours
- **Limitation des tentatives** : Bloquer temporairement après 5 échecs
- **Authentification à deux facteurs (2FA)** : Ajouter une couche de sécurité supplémentaire

---

## 📞 Support

En cas de problème avec le changement de mot de passe, contacter l'administrateur système à `admin@gn.mg`.

