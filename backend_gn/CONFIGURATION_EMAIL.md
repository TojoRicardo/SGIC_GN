# Configuration Email pour MFA/OTP

## Pourquoi le code OTP s'affiche en mode développement ?

Le code OTP est affiché dans l'interface car **l'email n'est pas configuré**. C'est une fonctionnalité de développement qui permet de tester le système MFA sans avoir besoin d'un serveur email.

## Comment configurer l'email pour la production ?

### Option 1 : Gmail (Recommandé pour le développement)

1. **Créer un mot de passe d'application Gmail** :
   - Allez sur : https://myaccount.google.com/apppasswords
   - Créez un mot de passe d'application pour "Mail"
   - Copiez le mot de passe généré (16 caractères)

2. **Configurer dans `settings.py`** :

```python
# Dans backend_gn/backend_gn/settings.py

EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
EMAIL_HOST = 'smtp.gmail.com'
EMAIL_PORT = 587
EMAIL_USE_TLS = True
EMAIL_HOST_USER = 'votre_email@gmail.com'
EMAIL_HOST_PASSWORD = 'votre_mot_de_passe_application'  # Le mot de passe d'application (16 caractères)
DEFAULT_FROM_EMAIL = 'votre_email@gmail.com'
```

### Option 2 : Utiliser des variables d'environnement (Recommandé)

Créez un fichier `.env` dans `backend_gn/` :

```env
DEBUG=False
EMAIL_BACKEND=django.core.mail.backends.smtp.EmailBackend
EMAIL_HOST=smtp.gmail.com
EMAIL_PORT=587
EMAIL_USE_TLS=True
EMAIL_HOST_USER=votre_email@gmail.com
EMAIL_HOST_PASSWORD=votre_mot_de_passe_application
DEFAULT_FROM_EMAIL=votre_email@gmail.com
```

Puis installez `python-dotenv` :
```bash
pip install python-dotenv
```

Et dans `settings.py`, ajoutez au début :
```python
from dotenv import load_dotenv
load_dotenv()
```

### Option 3 : Autres serveurs SMTP

#### Outlook/Office 365
```python
EMAIL_HOST = 'smtp.office365.com'
EMAIL_PORT = 587
EMAIL_USE_TLS = True
```

#### Yahoo
```python
EMAIL_HOST = 'smtp.mail.yahoo.com'
EMAIL_PORT = 587
EMAIL_USE_TLS = True
```

#### Serveur SMTP personnalisé
```python
EMAIL_HOST = 'smtp.votre-serveur.com'
EMAIL_PORT = 587  # ou 465 pour SSL
EMAIL_USE_TLS = True  # ou EMAIL_USE_SSL = True pour le port 465
```

## Tester la configuration email

### Méthode 1 : Test rapide dans Django shell

```bash
python manage.py shell
```

```python
from django.core.mail import send_mail
send_mail(
    'Test Email',
    'Ceci est un test',
    'votre_email@gmail.com',
    ['destinataire@example.com'],
    fail_silently=False,
)
```

### Méthode 2 : Vérifier les logs

Après avoir configuré l'email, redémarrez le serveur Django et essayez de vous connecter. Si l'email est bien configuré :
- Le code OTP **ne sera plus affiché** dans l'interface
- Le code sera **envoyé par email** à l'utilisateur
- Vous verrez dans les logs Django : `OTP envoyé par email à ...`

## Mode Développement vs Production

### Mode Développement (Email non configuré)
- ✅ Code OTP affiché dans l'interface (zone jaune)
- ✅ Code OTP affiché dans la console Django
- ✅ Code OTP inclus dans la réponse API
- ⚠️ Pas d'envoi d'email réel

### Mode Production (Email configuré)
- ❌ Code OTP **non affiché** dans l'interface
- ❌ Code OTP **non affiché** dans la console
- ❌ Code OTP **non inclus** dans la réponse API
- ✅ Code OTP **envoyé par email** uniquement

## Sécurité

⚠️ **IMPORTANT** : En production, ne jamais afficher le code OTP dans l'interface ou les logs. Le code doit être envoyé uniquement par email.

## Désactiver l'affichage du code (même en développement)

Si vous voulez tester comme en production même en développement, configurez l'email avec le backend console :

```python
EMAIL_BACKEND = 'django.core.mail.backends.console.EmailBackend'
```

Les emails s'afficheront dans la console Django au lieu d'être envoyés, mais le code ne sera plus affiché dans l'interface.

