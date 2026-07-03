# Guide de Dépannage MFA

## Problème : Erreur 400 lors de la vérification OTP

### Causes possibles :

1. **Code OTP expiré** (30 secondes)
   - Solution : Demander un nouveau code avec "Renvoyer"

2. **Code OTP incorrect**
   - Vérifier que vous avez entré exactement 6 chiffres
   - Vérifier que le code n'a pas d'espaces

3. **Code déjà utilisé**
   - Un code OTP ne peut être utilisé qu'une seule fois
   - Solution : Demander un nouveau code

4. **Compte temporairement bloqué**
   - Après 5 tentatives incorrectes, le compte est bloqué 5 minutes
   - Solution : Attendre la fin du blocage ou contacter l'administrateur

### Vérifications à faire :

1. **Vérifier les logs Django** :
   ```bash
   # Les erreurs sont loggées dans la console Django
   # Cherchez les messages avec "OTP" ou "MFA"
   ```

2. **Vérifier le code OTP dans la console** :
   - En mode développement, le code est affiché dans la console Django
   - Le code est aussi dans la console du navigateur (F12)

3. **Vérifier que le code n'a pas expiré** :
   - Les codes OTP sont valides 30 secondes seulement
   - Le timer dans l'interface montre le temps restant

4. **Vérifier le format du code** :
   - Le code doit contenir exactement 6 chiffres
   - Pas d'espaces, pas de lettres

### Solutions :

1. **Demander un nouveau code** :
   - Cliquer sur "Renvoyer" dans le modal
   - Ou se reconnecter pour générer un nouveau code

2. **Vérifier la configuration email** :
   - Si l'email n'est pas configuré, le code est affiché dans l'interface
   - Vérifier la console Django pour voir le code

3. **Vérifier les logs** :
   - Les erreurs détaillées sont dans les logs Django
   - Chercher les messages d'erreur avec "OTP" ou "verify_otp"

## Problème : Code OTP non reçu par email

### Causes possibles :

1. **Email non configuré**
   - En mode développement, le code est affiché dans la console
   - Solution : Configurer l'email dans `settings.py`

2. **Erreur d'envoi email**
   - Vérifier les logs Django pour les erreurs SMTP
   - Vérifier les identifiants email

3. **Email dans les spams**
   - Vérifier le dossier spam/courrier indésirable

### Solutions :

1. **Configurer l'email** :
   ```python
   EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
   EMAIL_HOST = 'smtp.gmail.com'
   EMAIL_PORT = 587
   EMAIL_USE_TLS = True
   EMAIL_HOST_USER = 'votre_email@gmail.com'
   EMAIL_HOST_PASSWORD = 'mot_de_passe_application'
   ```

2. **Utiliser le backend console en développement** :
   ```python
   EMAIL_BACKEND = 'django.core.mail.backends.console.EmailBackend'
   ```
   Les emails s'afficheront dans la console Django.

## Problème : Erreur "Aucun code OTP en attente"

### Causes possibles :

1. **Code déjà utilisé**
   - Un code OTP ne peut être utilisé qu'une seule fois
   - Solution : Demander un nouveau code

2. **Code expiré et supprimé**
   - Les codes expirés sont automatiquement nettoyés
   - Solution : Demander un nouveau code

3. **Trop de temps entre la génération et la vérification**
   - Les codes expirent après 30 secondes
   - Solution : Entrer le code rapidement

## Commandes utiles pour le débogage

### Vérifier les codes OTP en base :

```python
python manage.py shell
>>> from utilisateur.models_otp import OTPVerification
>>> OTPVerification.objects.filter(is_verified=False).order_by('-created_at')[:5]
```

### Vérifier les secrets MFA :

```python
python manage.py shell
>>> from utilisateur.models_otp import MFASecret
>>> MFASecret.objects.all()
```

### Nettoyer les codes expirés :

```python
python manage.py shell
>>> from utilisateur.mfa_otp import cleanup_expired_otps
>>> cleanup_expired_otps()
```

