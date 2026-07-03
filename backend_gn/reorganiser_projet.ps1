# Script de Reorganisation du Projet Django
# ==========================================

$ErrorActionPreference = "Stop"

Write-Host "=====================================" -ForegroundColor Cyan
Write-Host " REORGANISATION PROJET DJANGO" -ForegroundColor Cyan
Write-Host "=====================================" -ForegroundColor Cyan
Write-Host ""

# Chemins
$racine = "D:\Gendarmerie National\backend_gn"
$projetActuel = Join-Path $racine "backend_gn"

Write-Host "[INFO] Racine du projet: $racine" -ForegroundColor Yellow
Write-Host "[INFO] Dossier actuel du projet: $projetActuel" -ForegroundColor Yellow
Write-Host ""

# 1. Creer une sauvegarde
Write-Host "[ETAPE 1] Creation d'une sauvegarde..." -ForegroundColor Green
$timestamp = Get-Date -Format "yyyyMMdd_HHmmss"
$backup = Join-Path $racine "backend_gn_BACKUP_$timestamp"
try {
    Copy-Item -Path $projetActuel -Destination $backup -Recurse -Force
    Write-Host "[OK] Sauvegarde creee: $backup" -ForegroundColor Green
} catch {
    Write-Host "[ERREUR] Erreur lors de la sauvegarde: $_" -ForegroundColor Red
    exit 1
}
Write-Host ""

# 2. Remonter les fichiers de base
Write-Host "[ETAPE 2] Remontee des fichiers de base..." -ForegroundColor Green

$fichiers = @(
    @{Source="manage.py"; Dest="manage.py"},
    @{Source="requirements.txt"; Dest="requirements.txt"},
    @{Source="env_example.txt"; Dest="env_example.txt"}
)

foreach ($fichier in $fichiers) {
    $source = Join-Path $projetActuel $fichier.Source
    $dest = Join-Path $racine $fichier.Dest
    
    if (Test-Path $source) {
        try {
            Move-Item -Path $source -Destination $dest -Force
            Write-Host "  [OK] $($fichier.Source) remonte" -ForegroundColor Gray
        } catch {
            Write-Host "  [WARN] Erreur avec $($fichier.Source): $_" -ForegroundColor Yellow
        }
    } else {
        Write-Host "  [INFO] $($fichier.Source) n'existe pas" -ForegroundColor Gray
    }
}

# Remonter le dossier media
$mediaSource = Join-Path $projetActuel "media"
$mediaDest = Join-Path $racine "media"
if (Test-Path $mediaSource) {
    try {
        Move-Item -Path $mediaSource -Destination $mediaDest -Force
        Write-Host "  [OK] Dossier media/ remonte" -ForegroundColor Gray
    } catch {
        Write-Host "  [WARN] Erreur avec media/: $_" -ForegroundColor Yellow
    }
}

Write-Host ""

# 3. Creer le dossier apps/
Write-Host "[ETAPE 3] Creation du dossier apps/..." -ForegroundColor Green
$appsDir = Join-Path $racine "apps"
if (-not (Test-Path $appsDir)) {
    New-Item -ItemType Directory -Path $appsDir -Force | Out-Null
    New-Item -ItemType File -Path (Join-Path $appsDir "__init__.py") -Force | Out-Null
    Write-Host "  [OK] Dossier apps/ cree" -ForegroundColor Gray
} else {
    Write-Host "  [INFO] Dossier apps/ existe deja" -ForegroundColor Gray
}
Write-Host ""

# 4. Deplacer les applications
Write-Host "[ETAPE 4] Deplacement des applications..." -ForegroundColor Green

$applications = @(
    @{Nom="Biometrie"; Dest="biometrie"},
    @{Nom="Criminel"; Dest="criminel"},
    @{Nom="intelligence_artificielle"; Dest="intelligence_artificielle"},
    @{Nom="Notification"; Dest="notification"},
    @{Nom="Reports"; Dest="reports"},
    @{Nom="Utilisateur"; Dest="utilisateur"}
)

foreach ($app in $applications) {
    $source = Join-Path $projetActuel $app.Nom
    $dest = Join-Path $appsDir $app.Dest
    
    if (Test-Path $source) {
        try {
            Move-Item -Path $source -Destination $dest -Force
            Write-Host "  [OK] $($app.Nom) -> apps/$($app.Dest)" -ForegroundColor Gray
        } catch {
            Write-Host "  [ERREUR] Erreur avec $($app.Nom): $_" -ForegroundColor Red
        }
    } else {
        Write-Host "  [WARN] $($app.Nom) n'existe pas" -ForegroundColor Yellow
    }
}
Write-Host ""

# 5. Reorganiser la configuration Django
Write-Host "[ETAPE 5] Reorganisation de la configuration Django..." -ForegroundColor Green

$configSource = Join-Path $projetActuel "backend_gn"
$configTemp = Join-Path $racine "config_temp"
$configFinal = Join-Path $racine "backend_gn"

if (Test-Path $configSource) {
    try {
        # Deplacer la config temporairement
        Move-Item -Path $configSource -Destination $configTemp -Force
        Write-Host "  [OK] Configuration sauvegardee temporairement" -ForegroundColor Gray
        
        # Supprimer l'ancien dossier backend_gn (maintenant vide ou presque)
        if (Test-Path $projetActuel) {
            # Verifier qu'il ne reste que __pycache__ ou des fichiers vides
            $items = Get-ChildItem -Path $projetActuel -Force
            if ($items.Count -le 2) {  # Seulement __pycache__ ou vide
                Remove-Item -Path $projetActuel -Recurse -Force
                Write-Host "  [OK] Ancien dossier backend_gn/ supprime" -ForegroundColor Gray
            } else {
                Write-Host "  [WARN] Le dossier backend_gn/ n'est pas vide, contient: $($items.Name -join ', ')" -ForegroundColor Yellow
            }
        }
        
        # Renommer config_temp en backend_gn
        Move-Item -Path $configTemp -Destination $configFinal -Force
        Write-Host "  [OK] Configuration Django en place" -ForegroundColor Gray
    } catch {
        Write-Host "  [ERREUR] Erreur lors de la reorganisation de la config: $_" -ForegroundColor Red
    }
}
Write-Host ""

# 6. Nettoyer les caches Python
Write-Host "[ETAPE 6] Nettoyage des caches Python..." -ForegroundColor Green
try {
    Get-ChildItem -Path $racine -Include __pycache__ -Recurse -Directory -Force -ErrorAction SilentlyContinue | 
        Where-Object { $_.FullName -notlike "*\venv\*" -and $_.FullName -notlike "*\arcface_env\*" } | 
        Remove-Item -Recurse -Force -ErrorAction SilentlyContinue
    
    Get-ChildItem -Path $racine -Filter "*.pyc" -Recurse -File -Force -ErrorAction SilentlyContinue | 
        Where-Object { $_.FullName -notlike "*\venv\*" -and $_.FullName -notlike "*\arcface_env\*" } | 
        Remove-Item -Force -ErrorAction SilentlyContinue
    
    Write-Host "  [OK] Caches Python nettoyes" -ForegroundColor Gray
} catch {
    Write-Host "  [WARN] Erreur lors du nettoyage (non critique): $_" -ForegroundColor Yellow
}
Write-Host ""

# 7. Resume
Write-Host "=====================================" -ForegroundColor Cyan
Write-Host " REORGANISATION TERMINEE" -ForegroundColor Cyan
Write-Host "=====================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "[INFO] Prochaines etapes MANUELLES:" -ForegroundColor Yellow
Write-Host ""
Write-Host "1. Mettre a jour INSTALLED_APPS dans settings.py" -ForegroundColor White
Write-Host "   'Utilisateur' -> 'apps.utilisateur'" -ForegroundColor Gray
Write-Host "   'Criminel' -> 'apps.criminel'" -ForegroundColor Gray
Write-Host "   etc..." -ForegroundColor Gray
Write-Host ""
Write-Host "2. Mettre a jour AUTH_USER_MODEL dans settings.py" -ForegroundColor White
Write-Host "   'Utilisateur.UtilisateurModel' -> 'utilisateur.UtilisateurModel'" -ForegroundColor Gray
Write-Host ""
Write-Host "3. Mettre a jour les includes dans urls.py" -ForegroundColor White
Write-Host "   'Criminel.urls' -> 'apps.criminel.urls'" -ForegroundColor Gray
Write-Host ""
Write-Host "4. Mettre a jour les apps.py de chaque application" -ForegroundColor White
Write-Host "   name = 'apps.biometrie' au lieu de 'Biometrie'" -ForegroundColor Gray
Write-Host ""
Write-Host "5. Mettre a jour les imports inter-applications" -ForegroundColor White
Write-Host "   from Criminel.models -> from apps.criminel.models" -ForegroundColor Gray
Write-Host ""
Write-Host "[INFO] Consultez PLAN_REORGANISATION.md pour les details" -ForegroundColor Cyan
Write-Host ""
Write-Host "[INFO] Sauvegarde disponible: $backup" -ForegroundColor Green
Write-Host ""
