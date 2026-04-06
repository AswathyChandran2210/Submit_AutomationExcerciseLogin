# =====================================================================
# Script: install_allure.ps1
# Description: Validates and installs Allure Commandline and Java (if needed)
# =====================================================================

$ErrorActionPreference = 'Stop'

Write-Host "--- Checking Allure CLI Requirements ---" -ForegroundColor Cyan

# 1. Check for Java (Allure requires Java 8+)
$javaInstalled = $false
try {
    $javaVersion = java -version 2>&1
    if ($LASTEXITCODE -eq 0) {
        Write-Host "Java is already installed:" -ForegroundColor Green
        Write-Host $javaVersion[0]
        $javaInstalled = $true
    }
} catch {
    Write-Host "Java is NOT installed. Allure requires Java." -ForegroundColor Yellow
}

if (-not $javaInstalled) {
    Write-Host "Please install Java first." -ForegroundColor Yellow
    Write-Host "You can fix this by running: winget install Microsoft.OpenJDK.17" -ForegroundColor Cyan
    Write-Host "Or by downloading it manually from https://adoptium.net/" -ForegroundColor Cyan
    Write-Host "Rerun this script after installing Java." -ForegroundColor Yellow
    exit 1
}

# 2. Check for NPM (Node.js) since it allows easy installation
$npmInstalled = $false
try {
    $npmVersion = npm --version 2>&1
    if ($LASTEXITCODE -eq 0) {
        $npmInstalled = $true
    }
} catch {
    Write-Host "NPM is not installed."
}

# 3. Check for Allure CLI
$allureInstalled = $false
try {
    $allureVersion = allure --version 2>&1
    if ($LASTEXITCODE -eq 0) {
        Write-Host "Allure CLI is already installed: $allureVersion" -ForegroundColor Green
        $allureInstalled = $true
    }
} catch {
    Write-Host "Allure CLI is NOT installed or not in PATH." -ForegroundColor Yellow
}

# Install Allure if not found, using NPM if available
if (-not $allureInstalled) {
    if ($npmInstalled) {
        Write-Host "Installing Allure CLI via NPM..." -ForegroundColor Cyan
        npm install -g allure-commandline
        Write-Host "Allure CLI installed successfully!" -ForegroundColor Green
        Write-Host "You can verify with 'allure --version'" -ForegroundColor Green
    } else {
        Write-Host "NPM not found. Please install Allure CLI manually:" -ForegroundColor Yellow
        Write-Host "1. Download the ZIP from https://github.com/allure-framework/allure2/releases/latest"
        Write-Host "2. Unzip the file."
        Write-Host "3. Add the 'bin' directory to your system PATH."
    }
} else {
    Write-Host "Allure environment is fully set up and ready to go!" -ForegroundColor Green
}

Write-Host "----------------------------------------" -ForegroundColor Cyan
