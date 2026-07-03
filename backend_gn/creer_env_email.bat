@echo off
chcp 65001 >nul
echo ============================================================
echo 📧 Configuration Email - Création du fichier .env
echo ============================================================
echo.

REM Vérifier si .env existe déjà
if exist .env (
    echo ⚠️  Le fichier .env existe déjà !
    echo.
    set /p REPLACE="Voulez-vous le remplacer ? (O/N): "
    if /i not "%REPLACE%"=="O" (
        echo ❌ Opération annulée.
        pause
        exit /b
    )
    del .env
    echo ✅ Ancien fichier .env supprimé.
    echo.
)

echo 📝 Veuillez entrer vos informations email :
echo.

set /p EMAIL_USER="📧 Votre email Gmail (ex: tojoricardo@gmail.com): "
set /p EMAIL_PASS="🔑 Mot de passe d'application Gmail (16 caractères): "

echo.
echo ⚠️  IMPORTANT : Utilisez un MOT DE PASSE D'APPLICATION, pas votre mot de passe Gmail !
echo    Créez-en un ici : https://myaccount.google.com/apppasswords
echo.

REM Créer le fichier .env
(
echo # Configuration Email Gmail
echo EMAIL_HOST=smtp.gmail.com
echo EMAIL_PORT=587
echo EMAIL_USE_TLS=True
echo EMAIL_HOST_USER=%EMAIL_USER%
echo EMAIL_HOST_PASSWORD=%EMAIL_PASS%
echo DEFAULT_FROM_EMAIL=%EMAIL_USER%
) > .env

echo ✅ Fichier .env créé avec succès !
echo.
echo 📋 Contenu du fichier .env :
echo ----------------------------------------
type .env
echo ----------------------------------------
echo.
echo ✅ Configuration terminée !
echo.
echo 📝 Prochaines étapes :
echo    1. Redémarrez le serveur Django (Ctrl+C puis python manage.py runserver)
echo    2. Testez avec : python diagnostic_email.py
echo.
pause

