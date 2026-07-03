# Script de diagnostic de l'environnement
Write-Host "================================" -ForegroundColor Cyan
Write-Host "  Diagnostic Environnement" -ForegroundColor Cyan
Write-Host "================================" -ForegroundColor Cyan
Write-Host ""

$scriptPath = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $scriptPath

# Activer venv
if (Test-Path ".\venv\Scripts\Activate.ps1") {
    & .\venv\Scripts\Activate.ps1
}

Write-Host "1. Python" -ForegroundColor Yellow
$pythonVersion = python --version 2>&1
$pythonPath = python -c "import sys; print(sys.executable)" 2>&1
Write-Host "   Version: $pythonVersion" -ForegroundColor White
Write-Host "   Chemin:  $pythonPath" -ForegroundColor White

if ($pythonPath -like "*venv*") {
    Write-Host "   Status:  OK - Utilise le venv" -ForegroundColor Green
} else {
    Write-Host "   Status:  ERREUR - Python système" -ForegroundColor Red
}
Write-Host ""

Write-Host "2. Modules Python" -ForegroundColor Yellow

$modules = @{
    "Django" = "django"
    "InsightFace" = "insightface"
    "ONNX Runtime" = "onnxruntime"
    "OpenCV" = "cv2"
    "NumPy" = "numpy"
    "Pillow" = "PIL"
    "Requests" = "requests"
}

foreach ($mod in $modules.GetEnumerator()) {
    $check = python -c "import $($mod.Value); print('OK')" 2>&1
    if ($check -like "*OK*") {
        $version = python -c "import $($mod.Value); print($($mod.Value).__version__)" 2>&1
        Write-Host "   $($mod.Key): OK ($version)" -ForegroundColor Green
    } else {
        Write-Host "   $($mod.Key): MANQUANT" -ForegroundColor Red
    }
}

Write-Host ""
Write-Host "3. Ports réseau" -ForegroundColor Yellow
$port8000 = netstat -ano | findstr ":8000"
if ($port8000) {
    Write-Host "   Port 8000: OCCUPÉ" -ForegroundColor Yellow
    Write-Host "   $port8000" -ForegroundColor Gray
} else {
    Write-Host "   Port 8000: LIBRE" -ForegroundColor Green
}

Write-Host ""
Write-Host "4. Processus Python actifs" -ForegroundColor Yellow
$pythonProcesses = Get-Process -Name python -ErrorAction SilentlyContinue
if ($pythonProcesses) {
    Write-Host "   Processus trouvés: $($pythonProcesses.Count)" -ForegroundColor Yellow
    foreach ($proc in $pythonProcesses) {
        Write-Host "   PID: $($proc.Id) - Path: $($proc.Path)" -ForegroundColor Gray
    }
} else {
    Write-Host "   Aucun processus Python actif" -ForegroundColor Green
}

Write-Host ""
Write-Host "================================" -ForegroundColor Cyan
Write-Host "  Diagnostic terminé" -ForegroundColor Cyan
Write-Host "================================" -ForegroundColor Cyan

