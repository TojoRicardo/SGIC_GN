# Script PowerShell pour corriger les erreurs CSS Tailwind
# =========================================================

Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan
Write-Host " CORRECTION ERREURS CSS TAILWIND" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Vérifier si le fichier settings.json existe
$settingsPath = ".\.vscode\settings.json"

if (Test-Path $settingsPath) {
    Write-Host "[OK] Fichier .vscode/settings.json trouve" -ForegroundColor Green
} else {
    Write-Host "[INFO] Creation de .vscode/settings.json..." -ForegroundColor Yellow
    
    # Créer le dossier .vscode si nécessaire
    if (!(Test-Path ".\.vscode")) {
        New-Item -ItemType Directory -Path ".\.vscode" | Out-Null
    }
    
    # Créer le fichier settings.json
    $settings = @{
        "css.validate" = $false
        "less.validate" = $false
        "scss.validate" = $false
        "css.lint.unknownAtRules" = "ignore"
        "tailwindCSS.emmetCompletions" = $true
    }
    
    $settings | ConvertTo-Json | Set-Content $settingsPath
    Write-Host "[OK] Fichier cree avec succes" -ForegroundColor Green
}

Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan
Write-Host " VERIFICATION" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

# Vérifier que Tailwind est installé
if (Test-Path ".\node_modules\tailwindcss") {
    Write-Host "[OK] Tailwind CSS installe" -ForegroundColor Green
} else {
    Write-Host "[WARN] Tailwind CSS non trouve" -ForegroundColor Yellow
    Write-Host "       Executez: npm install" -ForegroundColor Yellow
}

# Vérifier tailwind.config.js
if (Test-Path ".\tailwind.config.js") {
    Write-Host "[OK] tailwind.config.js trouve" -ForegroundColor Green
} else {
    Write-Host "[WARN] tailwind.config.js non trouve" -ForegroundColor Yellow
}

# Vérifier postcss.config.js
if (Test-Path ".\postcss.config.js") {
    Write-Host "[OK] postcss.config.js trouve" -ForegroundColor Green
} else {
    Write-Host "[WARN] postcss.config.js non trouve" -ForegroundColor Yellow
}

Write-Host ""
Write-Host "========================================" -ForegroundColor Cyan
Write-Host " PROCHAINE ETAPE" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""
Write-Host "1. Rechargez VSCode/Cursor :" -ForegroundColor White
Write-Host "   - Appuyez sur Ctrl+Shift+P" -ForegroundColor Gray
Write-Host "   - Tapez: Developer: Reload Window" -ForegroundColor Gray
Write-Host "   - Appuyez sur Entree" -ForegroundColor Gray
Write-Host ""
Write-Host "2. Verifiez que l'application fonctionne :" -ForegroundColor White
Write-Host "   npm run dev" -ForegroundColor Gray
Write-Host ""
Write-Host "[OK] Configuration terminee !" -ForegroundColor Green
Write-Host ""

