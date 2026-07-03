@echo off
echo ========================================
echo SUPPRESSION DU VENV IA
echo ========================================
echo.

echo Fermeture des processus Python...
taskkill /F /IM python.exe 2>nul
taskkill /F /IM pythonw.exe 2>nul
timeout /t 2 /nobreak >nul

echo.
echo Suppression du venv IA...
rd /s /q "D:\Gendarmerie National\backend_gn\venv"

if exist "D:\Gendarmerie National\backend_gn\venv" (
    echo.
    echo ERREUR: Le dossier existe toujours!
    echo Veuillez fermer TOUS les programmes Python et VSCode/Cursor
    echo puis reexecuter ce script.
    pause
) else (
    echo.
    echo ==================================
    echo SUCCES! Le venv IA a ete supprime
    echo ==================================
    echo.
    echo Le venv Python restant se trouve dans:
    echo D:\Gendarmerie National\backend_gn\backend_gn\venv
    echo.
    echo Suppression de ce script...
    timeout /t 3 /nobreak >nul
    del "%~f0"
)

