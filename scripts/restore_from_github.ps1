# Full restore from GitHub origin — run AFTER: gh auth login
# Usage: powershell -ExecutionPolicy Bypass -File scripts\restore_from_github.ps1

$ErrorActionPreference = "Stop"
$RepoRoot = Split-Path -Parent (Split-Path -Parent $MyInvocation.MyCommand.Path)
Set-Location $RepoRoot

Write-Host "=== 1. Verify remote ===" -ForegroundColor Cyan
git remote -v
if (-not (git remote get-url origin 2>$null)) {
    git remote add origin "https://github.com/TojoRicardo/Gendarmerie_Nationale.git"
}

Write-Host "`n=== 2. Fetch from GitHub ===" -ForegroundColor Cyan
git fetch origin --prune --tags
if ($LASTEXITCODE -ne 0) {
    Write-Host "FETCH FAILED. Run: gh auth login" -ForegroundColor Red
    exit 1
}

Write-Host "`n=== 3. Detect production branch ===" -ForegroundColor Cyan
$branch = $null
foreach ($candidate in @("main", "master", "develop")) {
    if (git show-ref --verify --quiet "refs/remotes/origin/$candidate") {
        $branch = $candidate
        break
    }
}
if (-not $branch) {
    Write-Host "No origin/main, origin/master, or origin/develop found." -ForegroundColor Red
    git branch -r
    exit 1
}
Write-Host "Using branch: $branch"

Write-Host "`n=== 4. Hard reset + clean ===" -ForegroundColor Cyan
git checkout -B $branch "origin/$branch" 2>$null
if ($LASTEXITCODE -ne 0) { git checkout -b $branch }
git reset --hard "origin/$branch"
git clean -fd

$hash = git rev-parse HEAD
Write-Host "`n=== RESTORED ===" -ForegroundColor Green
Write-Host "Branch: $branch"
Write-Host "Commit: $hash"
git status -sb
git log -1 --oneline

Write-Host "`n=== 5. Dependencies (optional) ===" -ForegroundColor Cyan
if (Test-Path "backend_gn\requirements\base.txt") {
    pip install -r backend_gn\requirements\base.txt
}
if (Test-Path "frontend_gn\package.json") {
    Push-Location frontend_gn; npm install; Pop-Location
}

Write-Host "`nDone. Configure backend_gn\.env then run manage.py check." -ForegroundColor Green
