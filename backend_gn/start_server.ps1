# Script PowerShell pour démarrer le serveur Django
# Usage: .\start_server.ps1

Write-Host "Démarrage du serveur Django..." -ForegroundColor Green

# Vérifier si le répertoire existe
if (-Not (Test-Path "manage.py")) {
    Write-Host "Erreur : manage.py introuvable. Assurez-vous d'être dans le répertoire backend_gn." -ForegroundColor Red
    exit 1
}

# Activer l'environnement virtuel si il existe
if (Test-Path "..\venv\Scripts\Activate.ps1") {
    Write-Host "Activation de l'environnement virtuel..." -ForegroundColor Cyan
    & "..\venv\Scripts\Activate.ps1"
} elseif (Test-Path "venv\Scripts\Activate.ps1") {
    Write-Host "Activation de l'environnement virtuel..." -ForegroundColor Cyan
    & "venv\Scripts\Activate.ps1"
} else {
    Write-Host "Avertissement : environnement virtuel non trouvé, utilisation de Python système" -ForegroundColor Yellow
}

# Démarrer le serveur
Write-Host "Démarrage sur http://localhost:8000..." -ForegroundColor Green
python manage.py runserver

