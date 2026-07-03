# Script de verification de la configuration CSS/Tailwind
# Auteur: Assistant IA
# Date: 2025-10-27

Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  VERIFICATION CONFIGURATION CSS/TAILWIND" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

$erreurs = 0
$warnings = 0

# Fonction pour verifier l'existence d'un fichier
function Test-FileExists {
    param([string]$Path, [string]$Description)
    
    if (Test-Path $Path) {
        Write-Host "[OK] $Description" -ForegroundColor Green
        return $true
    } else {
        Write-Host "[ERREUR] $Description - Fichier manquant: $Path" -ForegroundColor Red
        $script:erreurs++
        return $false
    }
}

# Fonction pour verifier le contenu d'un fichier
function Test-FileContent {
    param([string]$Path, [string]$Pattern, [string]$Description)
    
    if (Test-Path $Path) {
        $content = Get-Content $Path -Raw
        if ($content -match $Pattern) {
            Write-Host "[OK] $Description" -ForegroundColor Green
            return $true
        } else {
            Write-Host "[WARNING] $Description - Pattern non trouve" -ForegroundColor Yellow
            $script:warnings++
            return $false
        }
    } else {
        Write-Host "[ERREUR] $Description - Fichier manquant: $Path" -ForegroundColor Red
        $script:erreurs++
        return $false
    }
}

Write-Host "1. Verification des fichiers de configuration..." -ForegroundColor Cyan
Write-Host ""

# Verifier les fichiers essentiels
Test-FileExists -Path ".vscode/settings.json" -Description "VSCode Settings"
Test-FileExists -Path ".vscode/css.customData.json" -Description "CSS Custom Data (NOUVEAU)"
Test-FileExists -Path ".vscode/extensions.json" -Description "Extensions recommandees"
Test-FileExists -Path ".stylelintrc.json" -Description "Stylelint Config"
Test-FileExists -Path "postcss.config.js" -Description "PostCSS Config"
Test-FileExists -Path "tailwind.config.js" -Description "Tailwind Config"
Test-FileExists -Path "src/index.css" -Description "Fichier CSS principal"

Write-Host ""
Write-Host "2. Verification du contenu des fichiers..." -ForegroundColor Cyan
Write-Host ""

# Verifier les configurations importantes
Test-FileContent -Path ".vscode/settings.json" -Pattern '"css.validate":\s*false' -Description "CSS validation desactivee"
Test-FileContent -Path ".vscode/settings.json" -Pattern '"css.customData"' -Description "CSS Custom Data reference"
Test-FileContent -Path ".vscode/settings.json" -Pattern '"stylelint.enable":\s*false' -Description "Stylelint desactive"

Test-FileContent -Path ".vscode/css.customData.json" -Pattern '"@apply"' -Description "Directive @apply definie"
Test-FileContent -Path ".vscode/css.customData.json" -Pattern '"@tailwind"' -Description "Directive @tailwind definie"
Test-FileContent -Path ".vscode/css.customData.json" -Pattern '"@layer"' -Description "Directive @layer definie"

Test-FileContent -Path ".stylelintrc.json" -Pattern '"apply"' -Description "Stylelint ignore @apply"
Test-FileContent -Path ".stylelintrc.json" -Pattern '"tailwind"' -Description "Stylelint ignore @tailwind"

Test-FileContent -Path "postcss.config.js" -Pattern 'tailwindcss' -Description "PostCSS utilise Tailwind"
Test-FileContent -Path "tailwind.config.js" -Pattern 'content:' -Description "Tailwind content configure"

Test-FileContent -Path "src/index.css" -Pattern '@tailwind base' -Description "Tailwind base importe"
Test-FileContent -Path "src/index.css" -Pattern '@apply' -Description "Utilisation de @apply"

Write-Host ""
Write-Host "3. Verification de node_modules..." -ForegroundColor Cyan
Write-Host ""

if (Test-Path "node_modules/tailwindcss") {
    Write-Host "[OK] Tailwind CSS installe" -ForegroundColor Green
} else {
    Write-Host "[WARNING] Tailwind CSS non installe - Executez: npm install" -ForegroundColor Yellow
    $warnings++
}

if (Test-Path "node_modules/postcss") {
    Write-Host "[OK] PostCSS installe" -ForegroundColor Green
} else {
    Write-Host "[WARNING] PostCSS non installe - Executez: npm install" -ForegroundColor Yellow
    $warnings++
}

Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan
Write-Host "  RESULTAT DE LA VERIFICATION" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan

if ($erreurs -eq 0 -and $warnings -eq 0) {
    Write-Host ""
    Write-Host "TOUT EST PARFAIT!" -ForegroundColor Green
    Write-Host "La configuration CSS/Tailwind est complete et correcte." -ForegroundColor Green
    Write-Host ""
    Write-Host "PROCHAINE ETAPE:" -ForegroundColor Yellow
    Write-Host "1. Rechargez VSCode (Ctrl+Shift+P > 'Reload Window')" -ForegroundColor White
    Write-Host "2. Ouvrez src/index.css" -ForegroundColor White
    Write-Host "3. Verifiez qu'il n'y a plus de warnings sur @apply" -ForegroundColor White
} elseif ($erreurs -gt 0) {
    Write-Host ""
    Write-Host "ERREURS DETECTEES: $erreurs" -ForegroundColor Red
    Write-Host "WARNINGS: $warnings" -ForegroundColor Yellow
    Write-Host ""
    Write-Host "Veuillez corriger les erreurs ci-dessus avant de continuer." -ForegroundColor Red
} else {
    Write-Host ""
    Write-Host "WARNINGS DETECTEES: $warnings" -ForegroundColor Yellow
    Write-Host ""
    Write-Host "La configuration de base est OK, mais certains elements pourraient etre ameliores." -ForegroundColor Yellow
}

Write-Host ""
Write-Host "Pour plus d'informations, consultez:" -ForegroundColor Cyan
Write-Host "- SOLUTION_FINALE_CSS.md" -ForegroundColor White
Write-Host "- APPLIQUER_CORRECTIONS.md" -ForegroundColor White
Write-Host ""

