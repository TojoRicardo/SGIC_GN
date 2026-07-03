@echo off
echo ========================================
echo Configuration Email pour OTP/MFA
echo ========================================
echo.
echo Ce script va vous aider a configurer l'envoi d'emails pour les codes OTP.
echo.
echo ETAPE 1: Creer un mot de passe d'application Gmail
echo.
echo 1. Allez sur: https://myaccount.google.com/apppasswords
echo 2. Connectez-vous avec votre compte Gmail
echo 3. Selectionnez "Mail" et "Autre (nom personnalise)"
echo 4. Entrez "SGIC Django" comme nom
echo 5. Cliquez sur "Generer"
echo 6. COPIEZ le mot de passe de 16 caracteres (ex: abcd efgh ijkl mnop)
echo.
pause
echo.
echo ========================================
echo ETAPE 2: Entrer vos informations
echo ========================================
echo.

set /p EMAIL_USER="Entrez votre email Gmail (ex: votre_email@gmail.com): "
set /p EMAIL_PASSWORD="Entrez le mot de passe d'application (16 caracteres): "

echo.
echo ========================================
echo Configuration en cours...
echo ========================================
echo.

REM Creer le fichier .env s'il n'existe pas
if not exist .env (
    echo # Configuration Email pour MFA/OTP > .env
    echo EMAIL_HOST=smtp.gmail.com >> .env
    echo EMAIL_PORT=587 >> .env
    echo EMAIL_USE_TLS=True >> .env
    echo EMAIL_HOST_USER=%EMAIL_USER% >> .env
    echo EMAIL_HOST_PASSWORD=%EMAIL_PASSWORD% >> .env
    echo DEFAULT_FROM_EMAIL=%EMAIL_USER% >> .env
    echo Configuration sauvegardee dans .env
) else (
    echo Le fichier .env existe deja.
    echo Voulez-vous le mettre a jour? (O/N)
    set /p UPDATE="> "
    if /i "%UPDATE%"=="O" (
        REM Mettre a jour les variables email dans .env
        findstr /v "EMAIL_HOST EMAIL_PORT EMAIL_USE_TLS EMAIL_HOST_USER EMAIL_HOST_PASSWORD DEFAULT_FROM_EMAIL" .env > .env.tmp
        echo EMAIL_HOST=smtp.gmail.com >> .env.tmp
        echo EMAIL_PORT=587 >> .env.tmp
        echo EMAIL_USE_TLS=True >> .env.tmp
        echo EMAIL_HOST_USER=%EMAIL_USER% >> .env.tmp
        echo EMAIL_HOST_PASSWORD=%EMAIL_PASSWORD% >> .env.tmp
        echo DEFAULT_FROM_EMAIL=%EMAIL_USER% >> .env.tmp
        move /y .env.tmp .env
        echo Configuration mise a jour dans .env
    )
)

echo.
echo ========================================
echo Configuration terminee!
echo ========================================
echo.
echo Vos parametres email:
echo   - EMAIL_HOST: smtp.gmail.com
echo   - EMAIL_PORT: 587
echo   - EMAIL_HOST_USER: %EMAIL_USER%
echo   - EMAIL_HOST_PASSWORD: (configure)
echo.
echo IMPORTANT: Redemarrez le serveur Django pour appliquer les changements.
echo.
echo Pour tester, executez:
echo   python manage.py shell
echo.
echo Puis dans le shell:
echo   from django.core.mail import send_mail
echo   send_mail('Test', 'Test email', '%EMAIL_USER%', ['%EMAIL_USER%'], fail_silently=False)
echo.
pause

