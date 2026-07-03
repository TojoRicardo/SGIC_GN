# 📧 Configuration Email Simple - 3 Étapes

## ⚠️ Message actuel
```
⚠️ Email non configuré - Les codes OTP seront affichés dans la console Django
   Pour configurer l'email, définissez EMAIL_HOST, EMAIL_HOST_USER et EMAIL_HOST_PASSWORD
```

## ✅ Solution en 3 étapes

### Étape 1 : Créer un mot de passe d'application Gmail

1. Allez sur : **https://myaccount.google.com/apppasswords**
2. Connectez-vous avec votre compte Gmail
3. Sélectionnez **"Mail"** et **"Autre (nom personnalisé)"**
4. Entrez **"SGIC Django"** comme nom
5. Cliquez sur **"Générer"**
6. **COPIEZ** le mot de passe de 16 caractères (ex: `abcd efgh ijkl mnop`)

> ⚠️ **Important** : Utilisez un **mot de passe d'application**, pas votre mot de passe Gmail normal.

### Étape 2 : Configurer les variables d'environnement

**Option A : Utiliser le script automatique (Windows)**

Exécutez simplement :
```bash
configurer_email.bat
```

Le script vous guidera étape par étape.

**Option B : Créer manuellement le fichier `.env`**

Créez un fichier `.env` dans le dossier `backend_gn/` avec ce contenu :

```env
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_USE_TLS=True
EMAIL_HOST_USER=votre_email@gmail.com
EMAIL_HOST_PASSWORD=votre_mot_de_passe_application_16_caracteres
DEFAULT_FROM_EMAIL=votre_email@gmail.com
```

**Remplacez** :
- `votre_email@gmail.com` par votre email Gmail
- `votre_mot_de_passe_application_16_caracteres` par le mot de passe de 16 caractères généré à l'étape 1

### Étape 3 : Installer python-dotenv (si pas déjà installé)

```bash
pip install python-dotenv
```

### Étape 4 : Vérifier que settings.py charge le .env

Ouvrez `backend_gn/backend_gn/settings.py` et vérifiez qu'il y a ces lignes au début (après les imports) :

```python
from dotenv import load_dotenv
load_dotenv()
```

Si ces lignes n'existent pas, ajoutez-les après `import logging`.

### Étape 5 : Redémarrer le serveur Django

Arrêtez le serveur (Ctrl+C) et redémarrez-le :

```bash
python manage.py runserver
```

Vous devriez maintenant voir :
```
📧 Email SMTP configuré: votre_email@gmail.com via smtp.gmail.com:587
```

Au lieu de :
```
⚠️ Email non configuré - Les codes OTP seront affichés dans la console Django
```

## 🧪 Tester la configuration

### Test rapide dans Django shell

```bash
python manage.py shell
```

Puis dans le shell Python :
```python
from django.core.mail import send_mail
from django.conf import settings

# Vérifier la configuration
print("EMAIL_HOST:", settings.EMAIL_HOST)
print("EMAIL_HOST_USER:", settings.EMAIL_HOST_USER)
print("EMAIL_BACKEND:", settings.EMAIL_BACKEND)

# Envoyer un email de test
send_mail(
    'Test Email SGIC',
    'Ceci est un test d\'envoi d\'email depuis SGIC',
    settings.EMAIL_HOST_USER,
    [settings.EMAIL_HOST_USER],  # Envoyer à vous-même
    fail_silently=False,
)
print("Email envoyé! Vérifiez votre boîte de réception.")
```

Si vous recevez l'email, la configuration est correcte ! ✅

## 🔍 Vérifier la configuration actuelle

Pour voir votre configuration actuelle, exécutez :

```bash
python manage.py shell -c "from django.conf import settings; print('EMAIL_BACKEND:', getattr(settings, 'EMAIL_BACKEND', 'NON CONFIGURÉ')); print('EMAIL_HOST:', getattr(settings, 'EMAIL_HOST', 'NON CONFIGURÉ')); print('EMAIL_HOST_USER:', getattr(settings, 'EMAIL_HOST_USER', 'NON CONFIGURÉ'))"
```

## 🐛 Dépannage

### Erreur : "SMTPAuthenticationError"
- ✅ Vérifiez que vous utilisez un **mot de passe d'application** (16 caractères), pas votre mot de passe Gmail
- ✅ Vérifiez que la "Validation en 2 étapes" est activée sur votre compte Gmail
- ✅ Vérifiez que vous avez copié le mot de passe sans espaces (ou avec les espaces, selon ce qui a été généré)

### Erreur : "Connection refused"
- ✅ Vérifiez votre connexion internet
- ✅ Vérifiez que le port 587 n'est pas bloqué par votre firewall
- ✅ Essayez le port 465 avec `EMAIL_USE_SSL=True` au lieu de `EMAIL_USE_TLS=True`

### Les emails ne sont toujours pas envoyés
- ✅ Vérifiez que le fichier `.env` est dans le dossier `backend_gn/` (même dossier que `manage.py`)
- ✅ Vérifiez que `python-dotenv` est installé : `pip list | findstr dotenv`
- ✅ Vérifiez que `load_dotenv()` est appelé dans `settings.py`
- ✅ Redémarrez le serveur Django après avoir modifié `.env`
- ✅ Vérifiez les logs Django pour voir les erreurs détaillées

### Le message d'avertissement persiste
- ✅ Vérifiez que `EMAIL_HOST` n'est pas vide dans `.env`
- ✅ Vérifiez que `EMAIL_HOST_USER` n'est pas vide dans `.env`
- ✅ Vérifiez que `EMAIL_HOST_PASSWORD` n'est pas vide dans `.env`
- ✅ Redémarrez le serveur Django

## 📝 Exemple de fichier .env complet

```env
# Configuration Email Gmail
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_USE_TLS=True
EMAIL_HOST_USER=monemail@gmail.com
EMAIL_HOST_PASSWORD=abcd efgh ijkl mnop
DEFAULT_FROM_EMAIL=monemail@gmail.com

# Autres configurations (optionnel)
DEBUG=True
DJANGO_SECRET_KEY=votre-secret-key
DB_NAME=Gendarmerie_Nationale_db
DB_USER=postgres
DB_PASSWORD=votre_mot_de_passe_db
```

## ✅ Résultat attendu

Après configuration réussie :

1. **Au démarrage du serveur** :
   ```
   📧 Email SMTP configuré: votre_email@gmail.com via smtp.gmail.com:587
   ```

2. **Lors de la connexion avec MFA** :
   - Le code OTP sera **envoyé par email** à l'utilisateur
   - Le code **ne sera plus affiché** dans l'interface
   - Le code **ne sera plus affiché** dans la console Django
   - Vous verrez dans les logs : `OTP envoyé par email à votre_email@gmail.com`

3. **Dans votre boîte email** :
   - Vous recevrez un email avec le sujet : `🔐 Code de vérification SGIC`
   - Le code OTP sera dans le corps de l'email
   - Le code est valide pendant 30 secondes

