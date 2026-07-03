# 🚀 Configuration Email Rapide pour OTP

## ⚠️ Problème Actuel

Votre configuration actuelle :
- `EMAIL_BACKEND`: `django.core.mail.backends.console.EmailBackend` (mode console)
- `EMAIL_HOST`: **VIDE** ❌
- `EMAIL_HOST_USER`: **VIDE** ❌

**Résultat** : Les codes OTP sont affichés dans la console Django au lieu d'être envoyés par email.

## ✅ Solution Rapide : Configuration Gmail

### Étape 1 : Créer un mot de passe d'application Gmail

1. Allez sur : https://myaccount.google.com/apppasswords
2. Connectez-vous avec votre compte Gmail
3. Sélectionnez "Mail" et "Autre (nom personnalisé)"
4. Entrez "SGIC Django" comme nom
5. Cliquez sur "Générer"
6. **Copiez le mot de passe de 16 caractères** (ex: `abcd efgh ijkl mnop`)

### Étape 2 : Configurer dans Django

**Option A : Modifier directement `settings.py`** (pour test rapide)

Ouvrez `backend_gn/backend_gn/settings.py` et modifiez la section email (ligne ~299) :

```python
# ========== Configuration Email pour MFA/OTP ==========
# En mode développement, utiliser le backend console pour afficher les emails dans la console
# En production, configurer un vrai serveur SMTP
if DEBUG:
    # DÉCOMMENTEZ ET MODIFIEZ CES LIGNES POUR ENVOYER DES EMAILS RÉELS
    EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'  # CHANGÉ
    EMAIL_HOST = 'smtp.gmail.com'  # AJOUTÉ
    EMAIL_PORT = 587  # DÉJÀ CONFIGURÉ
    EMAIL_USE_TLS = True  # DÉJÀ CONFIGURÉ
    EMAIL_HOST_USER = 'votre_email@gmail.com'  # REMPLACEZ PAR VOTRE EMAIL
    EMAIL_HOST_PASSWORD = 'votre_mot_de_passe_application'  # REMPLACEZ PAR LE MOT DE PASSE DE 16 CARACTÈRES
    DEFAULT_FROM_EMAIL = 'votre_email@gmail.com'  # REMPLACEZ PAR VOTRE EMAIL
else:
    EMAIL_BACKEND = os.environ.get(
        'EMAIL_BACKEND',
        'django.core.mail.backends.smtp.EmailBackend'
    )

EMAIL_HOST = os.environ.get('EMAIL_HOST', 'smtp.gmail.com')  # MODIFIÉ
EMAIL_PORT = int(os.environ.get('EMAIL_PORT', '587'))
EMAIL_USE_TLS = os.environ.get('EMAIL_USE_TLS', 'True').lower() == 'true'
EMAIL_USE_SSL = os.environ.get('EMAIL_USE_SSL', 'False').lower() == 'true'
EMAIL_HOST_USER = os.environ.get('EMAIL_HOST_USER', 'votre_email@gmail.com')  # MODIFIÉ
EMAIL_HOST_PASSWORD = os.environ.get('EMAIL_HOST_PASSWORD', 'votre_mot_de_passe_application')  # MODIFIÉ
DEFAULT_FROM_EMAIL = os.environ.get('DEFAULT_FROM_EMAIL', EMAIL_HOST_USER or 'sgic@systeme.gov')
```

**Option B : Utiliser un fichier `.env`** (recommandé pour la sécurité)

1. Créez un fichier `.env` dans `backend_gn/` :

```env
# Configuration Email Gmail
EMAIL_BACKEND=django.core.mail.backends.smtp.EmailBackend
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_USE_TLS=True
EMAIL_HOST_USER=votre_email@gmail.com
EMAIL_HOST_PASSWORD=votre_mot_de_passe_application_16_caracteres
DEFAULT_FROM_EMAIL=votre_email@gmail.com
```

2. Installez `python-dotenv` si ce n'est pas déjà fait :
```bash
pip install python-dotenv
```

3. Dans `settings.py`, ajoutez au début (après les imports) :
```python
from dotenv import load_dotenv
load_dotenv()
```

### Étape 3 : Tester la configuration

1. **Redémarrez le serveur Django** :
```bash
python manage.py runserver 3000
```

2. **Testez l'envoi d'email** :
```bash
python manage.py shell
```

Puis dans le shell :
```python
from django.core.mail import send_mail
send_mail(
    'Test Email SGIC',
    'Ceci est un test d\'envoi d\'email',
    'votre_email@gmail.com',
    ['destinataire@example.com'],  # Remplacez par votre email de test
    fail_silently=False,
)
```

Si vous recevez l'email, la configuration est correcte ! ✅

3. **Testez la connexion avec MFA** :
   - Connectez-vous avec un compte qui a le MFA activé
   - Le code OTP devrait être **envoyé par email** au lieu d'être affiché dans l'interface
   - Vérifiez votre boîte de réception (et les spams)

## 🔍 Vérifier la configuration actuelle

Pour voir votre configuration actuelle, exécutez :
```bash
python manage.py shell -c "from django.conf import settings; print('EMAIL_BACKEND:', getattr(settings, 'EMAIL_BACKEND', 'NON CONFIGURÉ')); print('EMAIL_HOST:', getattr(settings, 'EMAIL_HOST', 'NON CONFIGURÉ')); print('EMAIL_HOST_USER:', getattr(settings, 'EMAIL_HOST_USER', 'NON CONFIGURÉ'))"
```

## 📧 Autres services email

### Outlook/Office 365
```python
EMAIL_HOST = 'smtp.office365.com'
EMAIL_PORT = 587
EMAIL_USE_TLS = True
EMAIL_HOST_USER = 'votre_email@outlook.com'
EMAIL_HOST_PASSWORD = 'votre_mot_de_passe'
```

### Yahoo
```python
EMAIL_HOST = 'smtp.mail.yahoo.com'
EMAIL_PORT = 587
EMAIL_USE_TLS = True
EMAIL_HOST_USER = 'votre_email@yahoo.com'
EMAIL_HOST_PASSWORD = 'votre_mot_de_passe_application'  # Nécessite aussi un mot de passe d'application
```

### Serveur SMTP personnalisé
```python
EMAIL_HOST = 'smtp.votre-serveur.com'
EMAIL_PORT = 587  # ou 465 pour SSL
EMAIL_USE_TLS = True  # ou EMAIL_USE_SSL = True pour le port 465
EMAIL_HOST_USER = 'votre_email@domaine.com'
EMAIL_HOST_PASSWORD = 'votre_mot_de_passe'
```

## ⚠️ Important

1. **Ne commitez jamais** le fichier `.env` avec vos mots de passe dans Git
2. **Utilisez un mot de passe d'application** pour Gmail, pas votre mot de passe principal
3. **En production**, utilisez des variables d'environnement sécurisées
4. **Testez toujours** l'envoi d'email avant de déployer

## 🐛 Dépannage

### Erreur : "SMTPAuthenticationError"
- Vérifiez que vous utilisez un **mot de passe d'application** (16 caractères), pas votre mot de passe Gmail
- Vérifiez que la "Validation en 2 étapes" est activée sur votre compte Gmail

### Erreur : "Connection refused"
- Vérifiez votre connexion internet
- Vérifiez que le port 587 n'est pas bloqué par votre firewall

### Les emails ne sont toujours pas envoyés
- Vérifiez les logs Django : `python manage.py runserver` affichera les erreurs
- Vérifiez que `EMAIL_HOST` n'est pas vide
- Vérifiez que `EMAIL_HOST_USER` contient votre email complet

