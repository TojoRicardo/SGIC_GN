@echo off
echo ========================================
echo   Demarrage du serveur Django SGIC
echo ========================================
echo.
echo Le serveur va demarrer sur le port 3000.
echo.
echo Appuyez sur CTRL+C pour arreter le serveur.
echo.
cd /d "%~dp0"

REM Verifier si le port 3000 est deja utilise
netstat -ano | findstr :3000 >nul 2>&1
if %errorlevel% == 0 (
    echo ATTENTION: Le port 3000 est deja utilise!
    echo.
    echo Voulez-vous tuer le processus existant? (O/N)
    set /p kill_process=
    if /i "%kill_process%"=="O" (
        for /f "tokens=5" %%a in ('netstat -ano ^| findstr :3000') do (
            echo Arret du processus %%a...
            taskkill /F /PID %%a >nul 2>&1
        )
        timeout /t 2 /nobreak >nul
    )
)

echo.
echo Demarrage du serveur Django...
echo.
python manage.py runserver 3000
pause
