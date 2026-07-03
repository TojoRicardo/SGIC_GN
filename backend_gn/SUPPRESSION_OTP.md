# Guide de Suppression de l'OTP (One-Time Password)

Ce document décrit les étapes effectuées pour supprimer complètement toutes les fonctionnalités OTP/MFA du projet SGIC.

## ✅ Étapes Déjà Effectuées

### 1. **Suppression des modèles et migrations**
   - Champ `mfa_enabled` retiré de `UtilisateurModel`
   - Migration créée : `0014_remove_mfa_enabled_field.py`
   - Les migrations précédentes (`0010_add_mfa_otp_models.py`, `0011_remove_otpcode.py`, `0012_remove_otpverification_user_and_more.py`) ont déjà supprimé les modèles `MFASecret`, `OTPVerification`, et `OTPCode`

### 2. **Suppression des fichiers frontend**
   - `frontend_gn/src/components/mfa/OTPVerificationModal.jsx` - Supprimé
   - `frontend_gn/src/components/mfa/GoogleAuthenticatorSetup.jsx` - Supprimé
   - `frontend_gn/src/services/mfaService.js` - Supprimé
   - Dossier `frontend_gn/src/components/mfa/` - Vide (peut être supprimé)

### 3. **Nettoyage du code backend**
   - Tout le code OTP commenté supprimé de `utilisateur/views.py`
   - Commentaires OTP retirés de `utilisateur/urls.py`
   - Commentaires OTP retirés de `utilisateur/admin.py`
   - Commentaires OTP retirés de `utilisateur/models.py`
   - Référence `requires_mfa` retirée de la réponse de login

### 4. **Nettoyage du code frontend**
   - Fonction `verifierMFA` supprimée de `AuthContext.jsx`
   - Référence `requiresMFA` retirée de `AuthContext.jsx`
   - Références OTP/MFA retirées de `authService.js`
   - Références OTP/MFA retirées de `Connexion.jsx`
   - Références OTP/MFA retirées de `auditAnalysisCache.js`

### 5. **Configuration**
   - Configurations MFA/OTP retirées de `settings.py` :
     - `MFA_ENABLED`
     - `MFA_REQUIRED_FOR_ROLES`
     - `OTP_VALIDITY_DURATION`
     - `OTP_MAX_ATTEMPTS`

### 6. **Dépendances**
   - Packages OTP retirés de `requirements/base.txt` :
     - `django-otp==1.6.1`
     - `pyotp==2.9.0`
     - `qrcode==7.4.2`
   - Fichier `requirements_mfa.txt` - Supprimé

## 🔧 Étapes à Effectuer Manuellement

### 1. Appliquer les migrations

```bash
cd backend_gn
python manage.py migrate utilisateur
```

### 2. Supprimer les tables OTP de la base de données

Exécutez le script SQL suivant dans votre base de données PostgreSQL :

```sql
-- Supprimer les tables dans l'ordre (en respectant les contraintes de clés étrangères)
DROP TABLE IF EXISTS utilisateur_otpverification CASCADE;
DROP TABLE IF EXISTS utilisateur_mfasecret CASCADE;
DROP TABLE IF EXISTS utilisateur_otpcode CASCADE;

-- Supprimer les séquences associées (si elles existent)
DROP SEQUENCE IF EXISTS utilisateur_otpverification_id_seq CASCADE;
DROP SEQUENCE IF EXISTS utilisateur_mfasecret_id_seq CASCADE;
DROP SEQUENCE IF EXISTS utilisateur_otpcode_id_seq CASCADE;
```

**Méthode 1 : Via psql**
```bash
psql -U postgres -d Gendarmerie_Nationale_db -f backend_gn/scripts/remove_otp_tables.sql
```

**Méthode 2 : Via l'interface de gestion PostgreSQL**
- Ouvrez pgAdmin ou votre outil de gestion PostgreSQL
- Connectez-vous à la base de données `Gendarmerie_Nationale_db`
- Exécutez le contenu du fichier `backend_gn/scripts/remove_otp_tables.sql`

### 3. Désinstaller les packages OTP (optionnel)

Si vous voulez désinstaller les packages Python OTP de votre environnement :

```bash
pip uninstall django-otp pyotp qrcode[pil] -y
```

### 4. Supprimer le dossier mfa vide (optionnel)

```bash
# Windows PowerShell
Remove-Item -Path "frontend_gn\src\components\mfa" -Force
```

### 5. Vérifier que le projet fonctionne

Après avoir appliqué les migrations et supprimé les tables, testez le projet :

```bash
cd backend_gn
python manage.py check
python manage.py migrate
python manage.py runserver
```

Le serveur devrait démarrer sans erreurs liées à l'OTP.

## 📋 Fichiers Supprimés

### Backend
- `backend_gn/requirements_mfa.txt` - Fichier de dépendances MFA

### Frontend
- `frontend_gn/src/components/mfa/OTPVerificationModal.jsx` - Modal de vérification OTP
- `frontend_gn/src/components/mfa/GoogleAuthenticatorSetup.jsx` - Configuration Google Authenticator
- `frontend_gn/src/services/mfaService.js` - Service MFA/OTP

## 📋 Modifications Effectuées

### Backend
- `utilisateur/models.py` - Champ `mfa_enabled` supprimé
- `utilisateur/views.py` - Code OTP/MFA supprimé
- `utilisateur/urls.py` - Routes OTP/MFA supprimées
- `utilisateur/admin.py` - Commentaires OTP supprimés
- `backend_gn/settings.py` - Configurations MFA/OTP supprimées
- `requirements/base.txt` - Packages OTP retirés

### Frontend
- `context/AuthContext.jsx` - Fonction `verifierMFA` et références supprimées
- `services/authService.js` - Vérifications MFA supprimées
- `pages/Connexion.jsx` - Commentaires MFA supprimés
- `utils/auditAnalysisCache.js` - Détection d'événements OTP/MFA supprimée

## ⚠️ Notes Importantes

- **Migration automatique** : La migration `0014_remove_mfa_enabled_field.py` supprime le champ `mfa_enabled` du modèle
- **Tables OTP** : Les tables `utilisateur_otpverification`, `utilisateur_mfasecret`, et `utilisateur_otpcode` doivent être supprimées manuellement via SQL (elles ont déjà été supprimées par les migrations précédentes, mais le script SQL assure un nettoyage complet)
- **Pas de perte de données** : Aucune donnée utilisateur n'est supprimée, seul le champ `mfa_enabled` est retiré
- **Packages Python** : Les packages `django-otp`, `pyotp`, et `qrcode` peuvent être désinstallés si vous ne les utilisez pas ailleurs

## ✅ Vérification Finale

Après avoir exécuté le script SQL, vérifiez que :

1. ✅ Le serveur Django démarre sans erreurs
2. ✅ Aucune référence à `OTP`, `MFA`, `mfa_enabled` dans les logs (sauf dans les migrations historiques)
3. ✅ Le frontend se connecte correctement au backend
4. ✅ La connexion fonctionne sans demander de code OTP
5. ✅ Toutes les autres fonctionnalités fonctionnent normalement

Si vous rencontrez des erreurs, vérifiez que :
- Les migrations ont été appliquées
- Les tables OTP ont été supprimées de la base de données
- Aucun import de modules OTP/MFA n'existe dans le code
- Les routes frontend ne référencent plus les composants OTP

