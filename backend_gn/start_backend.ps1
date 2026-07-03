# Script de démarrage automatique du Backend SGIC
# Garantit que l'environnement virtuel et tous les modules sont corrects

Write-Host "================================" -ForegroundColor Cyan
Write-Host "  Backend SGIC - Démarrage" -ForegroundColor Cyan
Write-Host "================================" -ForegroundColor Cyan
Write-Host ""

# Aller dans le bon dossier
$scriptPath = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $scriptPath

# 1. Arrêter tous les serveurs Python existants
Write-Host "[1/6] Arrêt des serveurs Python existants..." -ForegroundColor Yellow
try {
    taskkill /F /IM python.exe /T 2>$null
    Start-Sleep -Seconds 2
    Write-Host "      OK - Serveurs arrêtés" -ForegroundColor Green
} catch {
    Write-Host "      OK - Aucun serveur à arrêter" -ForegroundColor Green
}
Write-Host ""

# 2. Activer l'environnement virtuel
Write-Host "[2/6] Activation de l'environnement virtuel..." -ForegroundColor Yellow
if (Test-Path ".\venv\Scripts\Activate.ps1") {
    & .\venv\Scripts\Activate.ps1
    Write-Host "      OK - Venv activé" -ForegroundColor Green
} else {
    Write-Host "      ERREUR - venv introuvable!" -ForegroundColor Red
    Write-Host "      Exécutez: python -m venv venv" -ForegroundColor Yellow
    exit 1
}
Write-Host ""

# 3. Vérifier Python
Write-Host "[3/6] Vérification de Python..." -ForegroundColor Yellow
$pythonVersion = python --version 2>&1
$pythonPath = python -c "import sys; print(sys.executable)" 2>&1
Write-Host "      Version: $pythonVersion" -ForegroundColor Cyan
Write-Host "      Chemin: $pythonPath" -ForegroundColor Cyan

if ($pythonPath -notlike "*venv*") {
    Write-Host "      ATTENTION - Python système détecté!" -ForegroundColor Red
    Write-Host "      Tentative de correction..." -ForegroundColor Yellow
    $env:Path = ".\venv\Scripts;$env:Path"
}
Write-Host ""

# 4. Vérifier InsightFace
Write-Host "[4/6] Vérification d'InsightFace..." -ForegroundColor Yellow
$insightfaceCheck = python -c "import insightface; print('OK')" 2>&1

if ($insightfaceCheck -like "*OK*") {
    Write-Host "      OK - InsightFace installé" -ForegroundColor Green
    $insightfaceVersion = python -c "import insightface; print(insightface.__version__)" 2>&1
    Write-Host "      Version: $insightfaceVersion" -ForegroundColor Cyan
} else {
    Write-Host "      ERREUR - InsightFace manquant!" -ForegroundColor Red
    Write-Host "      Installation en cours..." -ForegroundColor Yellow
    pip install insightface onnxruntime --no-cache-dir
    
    if ($LASTEXITCODE -eq 0) {
        Write-Host "      OK - InsightFace installé" -ForegroundColor Green
    } else {
        Write-Host "      ERREUR - Installation échouée" -ForegroundColor Red
        exit 1
    }
}
Write-Host ""

# 5. Vérifier les autres dépendances critiques
Write-Host "[5/6] Vérification des dépendances..." -ForegroundColor Yellow

$dependencies = @{
    "Django" = "django"
    "OpenCV" = "cv2"
    "NumPy" = "numpy"
    "ONNX Runtime" = "onnxruntime"
}

$allOk = $true
foreach ($dep in $dependencies.GetEnumerator()) {
    $check = python -c "import $($dep.Value); print('OK')" 2>&1
    if ($check -like "*OK*") {
        Write-Host "      OK - $($dep.Key)" -ForegroundColor Green
    } else {
        Write-Host "      ERREUR - $($dep.Key) manquant!" -ForegroundColor Red
        $allOk = $false
    }
}

if (-not $allOk) {
    Write-Host ""
    Write-Host "      Installation des dépendances manquantes..." -ForegroundColor Yellow
    pip install -r requirements.txt
}
Write-Host ""

# 6. Démarrer Django
Write-Host "[6/6] Démarrage du serveur Django..." -ForegroundColor Yellow
Write-Host ""
Write-Host "================================" -ForegroundColor Cyan
Write-Host "  Serveur Opérationnel" -ForegroundColor Green
Write-Host "================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "  Backend:  http://localhost:8000" -ForegroundColor Cyan
Write-Host "  Admin:    http://localhost:8000/admin/" -ForegroundColor Cyan
Write-Host "  API:      http://localhost:8000/api/" -ForegroundColor Cyan
Write-Host ""
Write-Host "Appuyez sur Ctrl+C pour arrêter le serveur" -ForegroundColor Gray
Write-Host ""

# Démarrer avec le Python du venv explicitement
python manage.py runserver

# Cleanup
if ($LASTEXITCODE -ne 0) {
    Write-Host ""
    Write-Host "ERREUR lors du démarrage du serveur!" -ForegroundColor Red
    Write-Host "Consultez les messages ci-dessus pour plus de détails." -ForegroundColor Yellow
    exit 1
}

