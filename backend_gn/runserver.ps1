# Script simple pour démarrer le serveur en utilisant directement le Python du venv
# Évite les problèmes d'activation du venv

$scriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$venvPython = Join-Path $scriptDir "venv\Scripts\python.exe"

if (-Not (Test-Path $venvPython)) {
    Write-Host "❌ ERREUR: Le Python du venv n'existe pas!" -ForegroundColor Red
    Write-Host "   Chemin attendu: $venvPython" -ForegroundColor Yellow
    exit 1
}

Write-Host "🚀 Démarrage du serveur Django..." -ForegroundColor Green
Write-Host "   Utilisation de: $venvPython" -ForegroundColor Cyan
Write-Host ""

# Changer vers le dossier du script
Set-Location $scriptDir

# Démarrer le serveur avec le Python du venv directement
& $venvPython manage.py runserver

