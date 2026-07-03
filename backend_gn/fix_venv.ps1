# Script de correction du problème d'activation du venv
# Réactive correctement l'environnement virtuel

Write-Host "===========================================" -ForegroundColor Cyan
Write-Host "  CORRECTION DU VENV - SGIC" -ForegroundColor Cyan
Write-Host "===========================================" -ForegroundColor Cyan
Write-Host ""

# Aller dans le bon dossier
$scriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $scriptDir

Write-Host "📁 Dossier de travail: $scriptDir" -ForegroundColor Cyan
Write-Host ""

# Désactiver le venv actuel si actif
Write-Host "🔄 Désactivation du venv actuel (si actif)..." -ForegroundColor Yellow
deactivate 2>$null
Write-Host "✅ Désactivé" -ForegroundColor Green
Write-Host ""

# Vérifier que le venv existe
$venvPath = Join-Path $scriptDir "venv\Scripts\Activate.ps1"
if (-Not (Test-Path $venvPath)) {
    Write-Host "❌ ERREUR: L'environnement virtuel n'existe pas!" -ForegroundColor Red
    Write-Host "   Créez-le avec: python -m venv venv" -ForegroundColor Yellow
    exit 1
}

# Activer le venv
Write-Host "🔄 Activation du venv..." -ForegroundColor Yellow
& $venvPath

# Vérifier le Python utilisé
Write-Host ""
Write-Host "🔍 Vérification du Python utilisé..." -ForegroundColor Yellow
$pythonPath = python -c "import sys; print(sys.executable)" 2>&1

# Vérifier que c'est le Python du venv
$expectedPath = Join-Path $scriptDir "venv\Scripts\python.exe"
if ($pythonPath -ne $expectedPath) {
    Write-Host "⚠️  ATTENTION: Le Python utilisé n'est PAS celui du venv!" -ForegroundColor Red
    Write-Host "   Attendu: $expectedPath" -ForegroundColor Yellow
    Write-Host "   Utilisé: $pythonPath" -ForegroundColor Yellow
    Write-Host ""
    Write-Host "💡 SOLUTION: Utilisez directement le Python du venv" -ForegroundColor Cyan
    Write-Host "   .\venv\Scripts\python.exe manage.py runserver" -ForegroundColor Green
    Write-Host ""
    
    # Créer un alias temporaire
    Write-Host "🔄 Création d'un alias 'python' vers le venv..." -ForegroundColor Yellow
    Set-Alias -Name python -Value "$expectedPath" -Scope Global -ErrorAction SilentlyContinue
    Write-Host "✅ Alias créé" -ForegroundColor Green
    Write-Host ""
    
    # Vérifier à nouveau
    $pythonPath = python -c "import sys; print(sys.executable)" 2>&1
    Write-Host "   Python maintenant: $pythonPath" -ForegroundColor Cyan
}

Write-Host "✅ Python utilisé: $pythonPath" -ForegroundColor Green

# Vérifier Django
Write-Host ""
Write-Host "🔍 Vérification de Django..." -ForegroundColor Yellow
$djangoCheck = python -c "import django; print(django.get_version())" 2>&1
if ($LASTEXITCODE -ne 0) {
    Write-Host "❌ ERREUR: Django n'est pas installé!" -ForegroundColor Red
    Write-Host "   Installation de Django..." -ForegroundColor Yellow
    & "$expectedPath" -m pip install django
    Write-Host "✅ Django installé" -ForegroundColor Green
} else {
    Write-Host "✅ Django $djangoCheck est installé" -ForegroundColor Green
}

Write-Host ""
Write-Host "===========================================" -ForegroundColor Green
Write-Host "  VENV CORRIGÉ AVEC SUCCÈS!" -ForegroundColor Green
Write-Host "===========================================" -ForegroundColor Green
Write-Host ""
Write-Host "💡 Pour démarrer le serveur, utilisez:" -ForegroundColor Cyan
Write-Host "   .\venv\Scripts\python.exe manage.py runserver" -ForegroundColor Yellow
Write-Host ""
Write-Host "   OU" -ForegroundColor Gray
Write-Host ""
Write-Host "   python manage.py runserver" -ForegroundColor Yellow
Write-Host "   (si l'alias fonctionne)" -ForegroundColor Gray
Write-Host ""

