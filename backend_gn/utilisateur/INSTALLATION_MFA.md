# Guide d'Installation MFA - Étapes Rapides

## 📋 Checklist d'installation

### 1. Installer les dépendances Python

```bash
cd backend_gn
pip install pyotp qrcode[pil]
```

Ou avec le fichier requirements :

```bash
pip install -r requirements_mfa.txt
```

### 2. Configurer l'email (OBLIGATOIRE)

Créez un fichier `.env` dans `backend_gn/` ou configurez les variables d'environnement :

```bash
# Configuration Email (Gmail exemple)
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_USE_TLS=True
EMAIL_HOST_USER=votre_email@gmail.com
EMAIL_HOST_PASSWORD=votre_mot_de_passe_application_gmail
DEFAULT_FROM_EMAIL=sgic@systeme.gov
```

**Important pour Gmail** :
1. Activez la validation en 2 étapes sur votre compte Google
2. Créez un "Mot de passe d'application" dans les paramètres de sécurité
3. Utilisez ce mot de passe d'application (pas votre mot de passe habituel)

### 3. Créer les migrations

```bash
python manage.py makemigrations utilisateur
python manage.py migrate
```

Cela créera les tables :
- `utilisateur_otpverification` : Stocke les codes OTP temporaires
- `utilisateur_mfasecret` : Stocke les clés secrètes TOTP

### 4. Tester l'envoi d'email (optionnel)

Pour tester sans configurer un vrai serveur email, utilisez le backend console :

Dans `settings.py` temporairement :
```python
EMAIL_BACKEND = 'django.core.mail.backends.console.EmailBackend'
```

Les emails s'afficheront dans la console Django.

### 5. Redémarrer le serveur Django

```bash
python manage.py runserver
```

## ✅ Vérification

1. **Tester la connexion avec MFA** :
   - Connectez-vous avec un compte administrateur ou enquêteur principal
   - Vous devriez recevoir un code OTP par email
   - Entrez le code pour vous connecter

2. **Vérifier dans l'admin Django** :
   - Allez sur `/admin/utilisateur/otpverification/`
   - Vous devriez voir les codes OTP générés

3. **Vérifier le Journal d'Audit** :
   - Allez sur `/admin/audit/journalaudit/`
   - Vous devriez voir les entrées "Code OTP" créées et validées

## 🔧 Configuration avancée (optionnel)

### Activer le MFA pour tous les utilisateurs

Dans `settings.py` :
```python
MFA_ENABLED = True
MFA_REQUIRED_FOR_ROLES = '*'  # Tous les rôles
```

### Changer la durée de validité des codes

```python
OTP_VALIDITY_DURATION = 600  # 10 minutes au lieu de 5
```

### Changer le nombre de tentatives

```python
OTP_MAX_ATTEMPTS = 5  # 5 tentatives au lieu de 3
```

## 🐛 Problèmes courants

### Erreur : "ModuleNotFoundError: No module named 'pyotp'"

**Solution** : Installez les dépendances
```bash
pip install pyotp qrcode[pil]
```

### Erreur : "SMTPAuthenticationError"

**Solution** : Vérifiez vos identifiants email et utilisez un mot de passe d'application pour Gmail

### Les codes OTP n'arrivent pas

**Solution** :
1. Vérifiez les logs Django pour les erreurs
2. Testez avec le backend console
3. Vérifiez que l'email de l'utilisateur est valide

### Erreur de migration

**Solution** :
```bash
python manage.py makemigrations utilisateur --name add_otp_models
python manage.py migrate
```

## 📚 Documentation complète

Consultez `README_MFA.md` pour la documentation complète du système MFA.

