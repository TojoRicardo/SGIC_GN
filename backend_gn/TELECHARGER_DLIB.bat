@echo off
echo ============================================================
echo    TELECHARGER DLIB pour Python 3.11
echo ============================================================
echo.

cd /d "%~dp0"

echo Verification de Python...
.\venv\Scripts\python.exe --version

echo.
echo Telechargement de dlib depuis un miroir fiable...
echo.

REM Essayer plusieurs sources
.\venv\Scripts\pip.exe install --default-timeout=300 ^
  https://github.com/jloh02/dlib/releases/download/v19.24/dlib-19.24.0-cp311-cp311-win_amd64.whl

if %ERRORLEVEL% NEQ 0 (
    echo.
    echo ECHEC du telechargement automatique.
    echo.
    echo Solution manuelle:
    echo 1. Telecharger manuellement depuis:
    echo    https://github.com/jloh02/dlib/releases/download/v19.24/dlib-19.24.0-cp311-cp311-win_amd64.whl
    echo 2. Sauvegarder dans: %~dp0
    echo 3. Executer: pip install dlib-19.24.0-cp311-cp311-win_amd64.whl
    pause
    exit /b 1
)

echo.
echo ============================================================
echo Installation de face_recognition et opencv-python...
echo ============================================================
echo.

.\venv\Scripts\pip.exe install face_recognition opencv-python pillow numpy

echo.
echo ============================================================
echo VERIFICATION
echo ============================================================
echo.

.\venv\Scripts\python.exe -c "import face_recognition; import cv2; print('SUCCES - Tout est installe !')"

if %ERRORLEVEL% EQU 0 (
    echo.
    echo ============================================================
    echo    INSTALLATION REUSSIE !
    echo ============================================================
    echo.
    echo Prochaines etapes:
    echo 1. Redemarrer le serveur Django
    echo 2. Ajouter des photos dans l'admin
    echo 3. Tester la reconnaissance faciale
    echo.
) else (
    echo.
    echo Une erreur s'est produite.
    echo Consultez GUIDE_INSTALLATION_SIMPLE.md pour les alternatives.
)

pause

