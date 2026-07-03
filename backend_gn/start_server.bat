@echo off
echo ========================================
echo   Demarrage du serveur Django
echo ========================================
echo.
echo Le serveur va demarrer automatiquement sur un port disponible.
echo Le frontend est configure pour utiliser le port 8080.
echo.
echo Appuyez sur CTRL+C pour arreter le serveur.
echo.
pause
echo.
cd /d "%~dp0"
python manage.py runserver
pause

