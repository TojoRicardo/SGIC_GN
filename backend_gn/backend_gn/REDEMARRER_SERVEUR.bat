@echo off
echo ========================================
echo   REDEMARRAGE DU SERVEUR DJANGO
echo ========================================
echo.

cd /d "D:\Gendarmerie National\backend_gn\backend_gn"

echo 1. Verification des migrations...
python manage.py showmigrations Biometrie

echo.
echo 2. Application des migrations si necessaire...
python manage.py migrate

echo.
echo 3. Demarrage du serveur Django...
echo.
echo ========================================
echo   SERVEUR EN COURS D'EXECUTION
echo   URL: http://localhost:8000
echo   
echo   Pour arreter: Ctrl+C
echo ========================================
echo.

python manage.py runserver

pause

