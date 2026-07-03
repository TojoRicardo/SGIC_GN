@echo off
echo Démarrage du serveur Django sur le port 8000...
cd /d "%~dp0"

REM Vérifier si le port 8000 est utilisé
netstat -ano | findstr :8000 >nul
if %errorlevel% == 0 (
    echo Le port 8000 est déjà utilisé. Arrêt du processus...
    for /f "tokens=5" %%a in ('netstat -ano ^| findstr :8000 ^| findstr LISTENING') do (
        echo Arrêt du processus PID %%a
        taskkill /F /PID %%a >nul 2>&1
    )
    timeout /t 2 >nul
)

echo Démarrage du serveur...
python manage.py runserver 127.0.0.1:8000
pause

