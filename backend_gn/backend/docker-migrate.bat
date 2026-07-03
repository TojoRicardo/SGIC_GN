@echo off
echo ====================================
echo   Migration PostgreSQL via Docker
echo ====================================
echo.

echo 1. Demarrage des services Docker...
docker-compose up -d db

echo.
echo 2. Attente du demarrage de PostgreSQL (10 secondes)...
timeout /t 10 /nobreak

echo.
echo 3. Application des migrations...
docker-compose run --rm web python manage.py migrate

echo.
echo 4. Peuplement des tables de reference...
docker-compose run --rm web python populate_ref_data.py

echo.
echo 5. Creation du superuser...
docker-compose run --rm web python create_superuser.py

echo.
echo ====================================
echo   Migration terminee !
echo ====================================
echo.
echo Pour demarrer le serveur :
echo   docker-compose up
echo.
echo Admin : http://localhost:8000/admin/
echo Login : admin / admin123
echo.
pause

