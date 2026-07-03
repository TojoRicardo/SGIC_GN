# Guide Complet du Système MFA/OTP

## 📋 Résumé des fonctionnalités implémentées

### ✅ Backend

1. **Génération et validation OTP**
   - Codes OTP valides pendant **30 secondes** (configurable)
   - Génération automatique via `pyotp`
   - Vérification avec fenêtre de tolérance

2. **Stockage sécurisé des secrets MFA**
   - Secrets TOTP **hachés** (SHA256) et **encryptés** (Fernet)
   - Stockage dans `MFASecret` avec `secret_key_encrypted`
   - Décryptage uniquement pour la vérification

3. **Envoi OTP par email**
   - Configuration SMTP dans `settings.py`
   - Support Gmail avec mot de passe d'application
   - Messages d'email professionnels

4. **Protection contre tentatives multiples**
   - **5 tentatives maximum** par code OTP
   - **Blocage temporaire** de 5 minutes après 5 échecs
   - Compteur de tentatives dans `OTPVerification`

5. **APIs sécurisées**
   - `/api/utilisateur/verify-otp/` - Vérifier un code OTP
   - `/api/utilisateur/resend-otp/` - Renvoyer un code
   - `/api/utilisateur/totp-qrcode/` - Obtenir QR Code
   - `/api/utilisateur/activate-totp/` - Activer TOTP
   - `/api/utilisateur/verify-totp/` - Vérifier TOTP
   - `/api/utilisateur/enable-mfa/` - Activer MFA
   - `/api/utilisateur/disable-mfa/` - Désactiver MFA
   - `/api/utilisateur/mfa-status/` - Statut MFA

6. **Intégration Journal d'Audit**
   - Toutes les actions MFA sont enregistrées
   - Tentatives réussies/échouées
   - Activation/désactivation

### ✅ Frontend

1. **Formulaire de connexion avec MFA**
   - Détection automatique du MFA requis
   - Modal de vérification OTP intégré
   - Support email et TOTP

2. **Composant OTP Verification**
   - Timer de 30 secondes
   - Compteur de tentatives
   - Bouton renvoyer code
   - Messages d'erreur clairs

3. **Configuration Google Authenticator**
   - Génération QR Code
   - Scanner avec l'application
   - Test de code avant activation

4. **Gestion MFA**
   - Activer/désactiver MFA
   - Vérification OTP pour désactivation

## 🔧 Installation

### 1. Backend

```bash
cd backend_gn
pip install -r requirements_mfa.txt
```

### 2. Configuration Email

Dans `settings.py` ou `.env` :

```python
EMAIL_HOST = 'smtp.gmail.com'
EMAIL_PORT = 587
EMAIL_USE_TLS = True
EMAIL_HOST_USER = 'votre_email@gmail.com'
EMAIL_HOST_PASSWORD = 'mot_de_passe_application'
DEFAULT_FROM_EMAIL = 'sgic@systeme.gov'
```

### 3. Clé de chiffrement (Production)

Générez une clé Fernet :

```python
from cryptography.fernet import Fernet
key = Fernet.generate_key()
print(key.decode())
```

Ajoutez dans `settings.py` :

```python
MFA_ENCRYPTION_KEY = 'votre_cle_fernet_ici'
```

### 4. Migrations

```bash
python manage.py makemigrations utilisateur
python manage.py migrate
```

## 🧪 Tests

```bash
python manage.py test utilisateur.tests_mfa
```

## 📊 Modèles de données

### OTPVerification
- `user` : Utilisateur
- `secret_key` : Clé secrète OTP
- `otp_code` : Code généré (optionnel)
- `expires_at` : Date d'expiration (30s)
- `is_verified` : Vérifié ou non
- `attempts` : Nombre de tentatives
- `max_attempts` : Maximum (5)
- `blocked_until` : Date de fin de blocage

### MFASecret
- `user` : Utilisateur (OneToOne)
- `secret_key` : Clé hachée (SHA256)
- `secret_key_encrypted` : Clé encryptée (Fernet)
- `is_active` : TOTP activé ou non
- `backup_codes` : Codes de secours (JSON)

## 🔐 Sécurité

1. **Secrets MFA**
   - Hachage SHA256 pour `secret_key`
   - Chiffrement Fernet pour `secret_key_encrypted`
   - Décryptage uniquement en mémoire

2. **Codes OTP**
   - Expiration après 30 secondes
   - Maximum 5 tentatives
   - Blocage temporaire après échecs

3. **Audit**
   - Toutes les actions enregistrées
   - IP, timestamp, succès/échec

## 📱 Utilisation

### Connexion avec MFA Email

1. Utilisateur entre email/mot de passe
2. Backend détecte MFA requis
3. Code OTP envoyé par email
4. Modal s'affiche pour entrer le code
5. Code vérifié → Connexion réussie

### Connexion avec TOTP

1. Utilisateur entre email/mot de passe
2. Backend détecte TOTP activé
3. Modal demande code TOTP
4. Code vérifié → Connexion réussie

### Configuration Google Authenticator

1. Aller dans paramètres de sécurité
2. Cliquer "Configurer Google Authenticator"
3. Scanner le QR Code
4. Entrer un code de test
5. TOTP activé

## 🐛 Dépannage

### Codes OTP non reçus
- Vérifier configuration email
- Vérifier logs Django
- Tester avec backend console

### QR Code ne s'affiche pas
- Vérifier `qrcode[pil]` installé
- Vérifier `Pillow` installé

### Erreur de chiffrement
- Vérifier `cryptography` installé
- Configurer `MFA_ENCRYPTION_KEY`

## 📚 Documentation API

Voir `README_MFA.md` pour la documentation complète des endpoints.

