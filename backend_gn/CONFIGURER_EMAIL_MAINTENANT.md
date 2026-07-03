# 📧 Configuration Email - Guide Rapide

## ❌ Problème actuel
L'email n'est **PAS configuré**, c'est pourquoi vous ne recevez pas les codes OTP par email.

## ✅ Solution en 3 minutes

### Étape 1 : Créer un mot de passe d'application Gmail (2 minutes)

1. Allez sur : **https://myaccount.google.com/apppasswords**
2. Connectez-vous avec votre compte Gmail
3. Si vous ne voyez pas l'option "Mots de passe des applications" :
   - Activez d'abord la **Validation en 2 étapes** : https://myaccount.google.com/security
4. Sélectionnez **"Mail"** et **"Autre (nom personnalisé)"**
5. Entrez **"SGIC Django"** comme nom
6. Cliquez sur **"Générer"**
7. **COPIEZ** le mot de passe de 16 caractères (ex: `abcd efgh ijkl mnop`)

> ⚠️ **IMPORTANT** : Utilisez un **mot de passe d'application**, pas votre mot de passe Gmail normal.

### Étape 2 : Créer le fichier .env (30 secondes)

1. Ouvrez le dossier `backend_gn/` (où se trouve `manage.py`)
2. Créez un nouveau fichier nommé `.env` (sans extension)
3. Copiez-collez ce contenu dans le fichier `.env` :

```env
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_USE_TLS=True
EMAIL_HOST_USER=votre_email@gmail.com
EMAIL_HOST_PASSWORD=votre_mot_de_passe_application_16_caracteres
DEFAULT_FROM_EMAIL=votre_email@gmail.com
```

4. **Remplacez** :
   - `votre_email@gmail.com` par votre email Gmail (ex: `tojoricardo@gmail.com`)
   - `votre_mot_de_passe_application_16_caracteres` par le mot de passe de 16 caractères copié à l'étape 1

**Exemple réel** :
```env
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_USE_TLS=True
EMAIL_HOST_USER=tojoricardo@gmail.com
EMAIL_HOST_PASSWORD=abcd efgh ijkl mnop
DEFAULT_FROM_EMAIL=tojoricardo@gmail.com
```

### Étape 3 : Redémarrer le serveur Django (30 secondes)

1. Arrêtez le serveur Django (appuyez sur `Ctrl+C` dans le terminal)
2. Redémarrez-le :
   ```bash
   python manage.py runserver
   ```

3. Vous devriez maintenant voir :
   ```
   📧 Email SMTP configuré: tojoricardo@gmail.com via smtp.gmail.com:587
   ```

Au lieu de :
```
⚠️ Email non configuré - Les codes OTP seront affichés dans la console Django
```

## 🧪 Tester la configuration

Après avoir configuré, testez avec :

```bash
python diagnostic_email.py
```

Vous devriez voir :
- ✅ Email SMTP configuré correctement
- ✅ Email envoyé avec succès !

## ✅ Résultat

Maintenant, quand vous vous connectez avec MFA :
1. Le code OTP sera **envoyé par email** à votre adresse
2. Vous recevrez un email avec le sujet : `🔐 Code de vérification SGIC`
3. Le code sera dans le corps de l'email
4. Le code est valide pendant 30 secondes

## 🐛 Si ça ne fonctionne toujours pas

### Erreur : "SMTPAuthenticationError"
- ✅ Vérifiez que vous utilisez un **mot de passe d'application** (16 caractères), pas votre mot de passe Gmail
- ✅ Vérifiez que la "Validation en 2 étapes" est activée sur votre compte Gmail
- ✅ Vérifiez que vous avez copié le mot de passe correctement (avec ou sans espaces)

### Erreur : "Connection refused"
- ✅ Vérifiez votre connexion internet
- ✅ Vérifiez que le port 587 n'est pas bloqué par votre firewall
- ✅ Essayez le port 465 avec `EMAIL_USE_SSL=True` au lieu de `EMAIL_USE_TLS=True`

### Le fichier .env n'est pas lu
- ✅ Vérifiez que le fichier `.env` est dans le dossier `backend_gn/` (même dossier que `manage.py`)
- ✅ Vérifiez que `python-dotenv` est installé : `pip install python-dotenv`
- ✅ Redémarrez le serveur Django après avoir créé/modifié `.env`

## 📞 Besoin d'aide ?

Exécutez le diagnostic :
```bash
python diagnostic_email.py
```

Et partagez le résultat pour obtenir de l'aide.

