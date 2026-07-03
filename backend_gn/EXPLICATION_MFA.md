# 🔐 Explication : Pourquoi le Modal OTP s'affiche

## ✅ C'est Normal !

Le modal de vérification OTP que vous voyez est **normal** et fait partie du **système MFA avancé** (Multi-Factor Authentication) qui est **actif et fonctionnel** dans votre projet.

## 📋 Quand le Modal OTP s'affiche-t-il ?

Le modal s'affiche lors de la connexion si :

1. **L'utilisateur a activé le MFA manuellement** (`mfa_enabled = True`)
2. **OU l'utilisateur a un rôle qui nécessite le MFA par défaut** :
   - Administrateur système
   - Administrateur
   - Enquêteur principal
   - (et autres rôles sensibles)

## 🔍 Comment vérifier si un utilisateur a le MFA activé ?

### Via Django Admin
1. Allez dans Django Admin → Utilisateurs
2. Ouvrez l'utilisateur concerné
3. Vérifiez le champ "MFA activé" (`mfa_enabled`)

### Via la base de données
```sql
SELECT username, email, mfa_enabled, role 
FROM utilisateur_utilisateurmodele 
WHERE username = 'votre_username';
```

### Via Django Shell
```python
python manage.py shell
from utilisateur.models import UtilisateurModel
user = UtilisateurModel.objects.get(username='votre_username')
print(f"MFA activé: {user.mfa_enabled}")
print(f"Rôle: {user.role}")
```

## 🛠️ Comment désactiver le MFA pour un utilisateur ?

### Option 1 : Via Django Admin
1. Allez dans Django Admin → Utilisateurs
2. Ouvrez l'utilisateur
3. Décochez "MFA activé"
4. Sauvegardez

### Option 2 : Via Django Shell
```python
python manage.py shell
from utilisateur.models import UtilisateurModel
user = UtilisateurModel.objects.get(username='votre_username')
user.mfa_enabled = False
user.save()
print(f"MFA désactivé pour {user.username}")
```

### Option 3 : Via l'API (si l'utilisateur est connecté)
```
POST /utilisateur/disable-mfa/
{
  "otp_code": "code_otp_actuel",
  "method": "email"
}
```

## 📝 Différence entre l'ancien OTP simple et le MFA avancé

### ❌ Ancien système OTP simple (SUPPRIMÉ)
- Modèle : `OTPCode` (supprimé)
- Routes : `/otp/send/`, `/otp/verify/` (supprimées)
- Fichiers : `otp_simple.py`, `otp_views.py` (supprimés)

### ✅ Système MFA avancé (ACTIF)
- Modèles : `OTPVerification`, `MFASecret`
- Routes : `/verify-otp/`, `/resend-otp/`, `/totp-qrcode/`, etc.
- Fichiers : `mfa_otp.py`, `views_mfa.py`, `admin_otp.py`
- Fonctionnalités :
  - Codes OTP par email
  - TOTP (Google Authenticator)
  - Gestion des tentatives et blocage
  - Expiration automatique (30 secondes)

## 🎯 Conclusion

Le modal OTP que vous voyez est **normal** et fait partie du système de sécurité MFA avancé. Si vous ne voulez pas que le MFA soit demandé pour certains utilisateurs, vous pouvez :

1. Désactiver le MFA pour ces utilisateurs (`mfa_enabled = False`)
2. Modifier la liste des rôles qui nécessitent le MFA dans `mfa_otp.py` (fonction `is_mfa_required`)

Le système fonctionne correctement ! ✅

