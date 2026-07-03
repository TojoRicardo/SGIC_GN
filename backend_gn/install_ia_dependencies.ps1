# Script d'installation des dépendances IA pour ArcFace
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  Installation Dépendances IA (ArcFace)" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

$scriptPath = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $scriptPath

# Activer venv
Write-Host "[1/3] Activation environnement virtuel..." -ForegroundColor Yellow
if (Test-Path ".\venv\Scripts\Activate.ps1") {
    & .\venv\Scripts\Activate.ps1
    Write-Host "      OK - Venv activé" -ForegroundColor Green
} else {
    Write-Host "      ERREUR - Venv introuvable" -ForegroundColor Red
    Write-Host "      Création du venv..." -ForegroundColor Yellow
    python -m venv venv
    & .\venv\Scripts\Activate.ps1
}
Write-Host ""

# Liste des dépendances IA critiques
Write-Host "[2/3] Installation des dépendances IA..." -ForegroundColor Yellow
Write-Host ""

$dependencies = @(
    "insightface",           # Framework de reconnaissance faciale
    "onnxruntime",          # Runtime pour modèles ONNX
    "onnx",                 # Format de modèles
    "opencv-python",        # Traitement d'images
    "opencv-python-headless", # OpenCV sans GUI
    "numpy",                # Calculs matriciels
    "Pillow",              # Manipulation d'images
    "scipy",               # Calculs scientifiques
    "scikit-learn",        # Machine learning
    "scikit-image",        # Traitement d'images
    "matplotlib",          # Graphiques
    "albumentations",      # Augmentation d'images
    "tqdm",                # Barres de progression
    "easydict",            # Dictionnaires faciles
    "cython"               # Optimisations C
)

Write-Host "Installation de $($dependencies.Count) packages..." -ForegroundColor Cyan
Write-Host ""

foreach ($dep in $dependencies) {
    Write-Host "  → Installation de $dep..." -ForegroundColor Yellow
    pip install $dep --no-cache-dir --quiet
    
    if ($LASTEXITCODE -eq 0) {
        Write-Host "    ✅ $dep installé" -ForegroundColor Green
    } else {
        Write-Host "    ❌ Erreur avec $dep" -ForegroundColor Red
    }
}

Write-Host ""
Write-Host "[3/3] Vérification des installations..." -ForegroundColor Yellow
Write-Host ""

# Vérifier chaque module critique
$criticalModules = @{
    "InsightFace" = "insightface"
    "ONNX Runtime" = "onnxruntime"
    "OpenCV" = "cv2"
    "NumPy" = "numpy"
    "Pillow" = "PIL"
    "SciPy" = "scipy"
}

$allOk = $true
foreach ($mod in $criticalModules.GetEnumerator()) {
    $check = python -c "import $($mod.Value); print($($mod.Value).__version__)" 2>&1
    
    if ($check -match "\d+\.\d+") {
        Write-Host "  ✅ $($mod.Key): v$check" -ForegroundColor Green
    } else {
        Write-Host "  ❌ $($mod.Key): ERREUR" -ForegroundColor Red
        $allOk = $false
    }
}

Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan

if ($allOk) {
    Write-Host "  Installation réussie !" -ForegroundColor Green
    Write-Host "========================================" -ForegroundColor Cyan
    Write-Host ""
    Write-Host "Vous pouvez maintenant lancer le serveur :" -ForegroundColor White
    Write-Host "  .\start_backend.ps1" -ForegroundColor Cyan
} else {
    Write-Host "  Des erreurs sont survenues" -ForegroundColor Red
    Write-Host "========================================" -ForegroundColor Cyan
    Write-Host ""
    Write-Host "Réessayez avec :" -ForegroundColor Yellow
    Write-Host "  pip install -r requirements.txt" -ForegroundColor Cyan
}

Write-Host ""

