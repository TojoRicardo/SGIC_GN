# Script PowerShell pour corriger et installer les dépendances IA
# Corrige les problèmes d'import des bibliothèques IA

Write-Host "===========================================" -ForegroundColor Cyan
Write-Host "  CORRECTION DES DÉPENDANCES IA" -ForegroundColor Cyan
Write-Host "===========================================" -ForegroundColor Cyan
Write-Host ""

# Activer l'environnement virtuel
$venvPath = Join-Path $PSScriptRoot "venv\Scripts\Activate.ps1"
if (Test-Path $venvPath) {
    Write-Host "🔄 Activation de l'environnement virtuel..." -ForegroundColor Yellow
    . $venvPath
} else {
    Write-Host "❌ ERREUR: L'environnement virtuel n'existe pas!" -ForegroundColor Red
    exit 1
}

# Vérifier que c'est le bon Python
$pythonPath = python -c "import sys; print(sys.executable)" 2>&1
$expectedPath = Join-Path $PSScriptRoot "venv\Scripts\python.exe"
if ($pythonPath -ne $expectedPath) {
    Write-Host "⚠️  ATTENTION: Le Python utilisé n'est pas celui du venv!" -ForegroundColor Yellow
    Write-Host "   Réactivation..." -ForegroundColor Yellow
    deactivate 2>$null
    . $venvPath
}

Write-Host "✅ Python utilisé: $pythonPath" -ForegroundColor Green
Write-Host ""

# Étape 1: Vérifier requirements.txt
Write-Host "📋 ÉTAPE 1: Vérification de requirements.txt" -ForegroundColor Cyan
$requirementsFile = Join-Path $PSScriptRoot "requirements.txt"
if (-Not (Test-Path $requirementsFile)) {
    Write-Host "❌ requirements.txt n'existe pas! Création..." -ForegroundColor Red
    # Les dépendances IA nécessaires
    $requirementsContent = @"
# === Framework Django ===
Django==4.2.7
djangorestframework==3.14.0
djangorestframework-simplejwt==5.3.0
django-cors-headers==4.3.1
django-filter==23.5

# === Analyse de Données ===
pandas>=2.3.0
matplotlib==3.10.7
seaborn>=0.13.0
scikit-learn>=1.7.0
numpy>=1.24.0
scipy>=1.16.0

# === Traitement d'Images ===
pillow>=10.0.0
opencv-python>=4.8.0

# === Utilitaires ===
requests>=2.31.0
python-dateutil>=2.8.2

# === Autres dépendances ===
psycopg2-binary>=2.9.9
"@
    Set-Content -Path $requirementsFile -Value $requirementsContent -Encoding UTF8
    Write-Host "[OK] requirements.txt cree" -ForegroundColor Green
} else {
    Write-Host "[OK] requirements.txt existe" -ForegroundColor Green
}

# Vérifier que les dépendances IA sont présentes
$requirementsContent = Get-Content $requirementsFile -Raw
$requiredPackages = @("pandas", "matplotlib", "seaborn", "scikit-learn", "numpy", "pillow", "requests")
$missingPackages = @()

foreach ($package in $requiredPackages) {
    if ($requirementsContent -notmatch $package) {
        $missingPackages += $package
    }
}

if ($missingPackages.Count -gt 0) {
    Write-Host "⚠️  Packages manquants dans requirements.txt: $($missingPackages -join ', ')" -ForegroundColor Yellow
    Write-Host "   Ajout des packages manquants..." -ForegroundColor Yellow
    $additionalContent = "`n# === Packages IA manquants ===" + "`n"
    foreach ($package in $missingPackages) {
        $additionalContent += "$package>=2.0.0`n"
    }
    Add-Content -Path $requirementsFile -Value $additionalContent
    Write-Host "✅ Packages ajoutés" -ForegroundColor Green
} else {
    Write-Host "✅ Tous les packages IA sont présents dans requirements.txt" -ForegroundColor Green
}

Write-Host ""

# Étape 2: Mettre à jour pip, setuptools et wheel
Write-Host "📦 ÉTAPE 2: Mise à jour de pip, setuptools et wheel" -ForegroundColor Cyan
Write-Host "   Mise à jour de pip..." -ForegroundColor Yellow
python -m pip install --upgrade pip 2>&1 | Out-Null
if ($LASTEXITCODE -eq 0) {
    Write-Host "   ✅ pip mis à jour" -ForegroundColor Green
} else {
    Write-Host "   ⚠️  Erreur lors de la mise à jour de pip" -ForegroundColor Yellow
}

Write-Host "   Mise à jour de setuptools..." -ForegroundColor Yellow
python -m pip install --upgrade setuptools wheel 2>&1 | Out-Null
if ($LASTEXITCODE -eq 0) {
    Write-Host "   ✅ setuptools et wheel mis à jour" -ForegroundColor Green
} else {
    Write-Host "   ⚠️  Erreur lors de la mise à jour de setuptools" -ForegroundColor Yellow
}

Write-Host ""

# Étape 3: Désinstaller matplotlib si corrompu
Write-Host "🗑️  ÉTAPE 3: Nettoyage de matplotlib (si corrompu)" -ForegroundColor Cyan
Write-Host "   Désinstallation de matplotlib..." -ForegroundColor Yellow
pip uninstall matplotlib -y 2>&1 | Out-Null
Write-Host "   ✅ matplotlib désinstallé" -ForegroundColor Green
Write-Host ""

# Étape 4: Réinstaller toutes les dépendances
Write-Host "📥 ÉTAPE 4: Réinstallation de toutes les dépendances" -ForegroundColor Cyan
Write-Host "   Installation depuis requirements.txt..." -ForegroundColor Yellow
Write-Host "   (Cela peut prendre plusieurs minutes...)" -ForegroundColor Gray
pip install -r requirements.txt --no-cache-dir 2>&1 | Tee-Object -Variable installOutput

if ($LASTEXITCODE -eq 0) {
    Write-Host "   ✅ Dépendances installées avec succès" -ForegroundColor Green
} else {
    Write-Host "   ❌ ERREUR lors de l'installation des dépendances" -ForegroundColor Red
    Write-Host "   Afficher les erreurs..." -ForegroundColor Yellow
    $installOutput | Where-Object { $_ -match "ERROR|error|Error" } | ForEach-Object { Write-Host "      $_" -ForegroundColor Red }
}

Write-Host ""

# Étape 5: Réinstaller matplotlib proprement
Write-Host "🔧 ÉTAPE 5: Réinstallation propre de matplotlib" -ForegroundColor Cyan
Write-Host "   Installation de matplotlib..." -ForegroundColor Yellow
pip install matplotlib --no-cache-dir 2>&1 | Out-Null
if ($LASTEXITCODE -eq 0) {
    Write-Host "   ✅ matplotlib installé" -ForegroundColor Green
} else {
    Write-Host "   ❌ ERREUR lors de l'installation de matplotlib" -ForegroundColor Red
}

Write-Host ""

# Étape 6: Test des imports
Write-Host "🧪 ÉTAPE 6: Test des imports IA" -ForegroundColor Cyan
$testImports = @(
    @{Name="matplotlib"; Alias="matplotlib"},
    @{Name="pandas"; Alias="pandas"},
    @{Name="sklearn"; Alias="scikit-learn"},
    @{Name="numpy"; Alias="numpy"},
    @{Name="PIL"; Alias="pillow"},
    @{Name="seaborn"; Alias="seaborn"},
    @{Name="requests"; Alias="requests"}
)

$failedImports = @()

foreach ($module in $testImports) {
    Write-Host "   Test: $($module.Name)..." -ForegroundColor Yellow -NoNewline
    $testResult = python -c "import $($module.Name); print('OK')" 2>&1
    if ($LASTEXITCODE -eq 0 -and $testResult -match "OK") {
        Write-Host " ✅" -ForegroundColor Green
    } else {
        Write-Host " ❌" -ForegroundColor Red
        $failedImports += $module
        Write-Host "      Erreur: $testResult" -ForegroundColor Red
    }
}

Write-Host ""

if ($failedImports.Count -eq 0) {
    Write-Host "✅ TOUS LES MODULES IA SONT FONCTIONNELS!" -ForegroundColor Green
    Write-Host ""
    
    # Test final combiné
    Write-Host "🧪 Test final combiné..." -ForegroundColor Cyan
    $finalTest = python -c "import matplotlib; import pandas; import sklearn; import numpy; import PIL; import seaborn; import requests; print('✅ IA modules OK')" 2>&1
    if ($LASTEXITCODE -eq 0 -and $finalTest -match "OK") {
        Write-Host $finalTest -ForegroundColor Green
        Write-Host ""
        Write-Host "🚀 PRÊT POUR LE DÉMARRAGE DU SERVEUR!" -ForegroundColor Green
        Write-Host ""
        Write-Host "   Pour démarrer le serveur, exécutez:" -ForegroundColor Cyan
        Write-Host "   python manage.py runserver" -ForegroundColor Yellow
    } else {
        Write-Host "❌ Erreur lors du test final: $finalTest" -ForegroundColor Red
    }
} else {
    Write-Host "❌ CERTAINS MODULES ONT ÉCHOUÉ:" -ForegroundColor Red
    foreach ($module in $failedImports) {
        Write-Host "   - $($module.Name) ($($module.Alias))" -ForegroundColor Red
        Write-Host "     Commande pour réinstaller: pip install $($module.Alias) --no-cache-dir" -ForegroundColor Yellow
    }
    Write-Host ""
    Write-Host "💡 CAUSE PROBABLE:" -ForegroundColor Yellow
    Write-Host "   - Conflit de versions entre packages" -ForegroundColor Gray
    Write-Host "   - Environnement virtuel corrompu" -ForegroundColor Gray
    Write-Host "   - Incompatibilité avec Python 3.11" -ForegroundColor Gray
    Write-Host ""
    Write-Host "🔧 SOLUTION:" -ForegroundColor Yellow
    Write-Host "   1. Réinstaller manuellement chaque module échoué:" -ForegroundColor Cyan
    foreach ($module in $failedImports) {
        Write-Host "      pip install $($module.Alias) --no-cache-dir" -ForegroundColor White
    }
    Write-Host "   2. Ou recréer l'environnement virtuel:" -ForegroundColor Cyan
    Write-Host "      deactivate" -ForegroundColor White
    Write-Host "      Remove-Item -Recurse -Force venv" -ForegroundColor White
    Write-Host "      python -m venv venv" -ForegroundColor White
    Write-Host "      .\venv\Scripts\Activate.ps1" -ForegroundColor White
    Write-Host "      pip install -r requirements.txt" -ForegroundColor White
}

Write-Host ""
Write-Host "===========================================" -ForegroundColor Cyan
Write-Host "  CORRECTION TERMINÉE" -ForegroundColor Cyan
Write-Host "===========================================" -ForegroundColor Cyan

