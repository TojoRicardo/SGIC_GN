@echo off
echo Démarrage du serveur Django avec détection automatique du port...
cd /d "%~dp0"
python manage.py runserver
pause

