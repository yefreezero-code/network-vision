# Network Vision Windows Build Script
# Run this on Windows with Python 3.11+ and PyInstaller installed

param(
    [switch]$BuildExe = $false,
    [switch]$BuildInstaller = $false,
    [switch]$Verbose = $false
)

$ErrorActionPreference = "Stop"
$ProgressPreference = "SilentlyContinue"

$scriptDir = Split-Path -Parent $MyInvocation.MyCommand.Path
$distDir = Join-Path $scriptDir "dist"
$buildDir = Join-Path $scriptDir "build"

function Write-Status {
    param([string]$Message)
    Write-Host "[$((Get-Date).ToString('HH:mm:ss'))] $Message" -ForegroundColor Cyan
}

function Write-Success {
    param([string]$Message)
    Write-Host "✓ $Message" -ForegroundColor Green
}

function Write-Error {
    param([string]$Message)
    Write-Host "✗ $Message" -ForegroundColor Red
}

# Check Python installation
Write-Status "Checking Python installation..."
try {
    $pythonVersion = python --version 2>&1
    Write-Success "Found: $pythonVersion"
} catch {
    Write-Error "Python not found. Install Python 3.11+ from https://www.python.org/"
    exit 1
}

# Check dependencies
Write-Status "Checking dependencies..."
$packages = @("PyQt6", "PyInstaller", "psutil", "pandas", "openpyxl", "reportlab")
foreach ($package in $packages) {
    python -c "import $package" 2>$null
    if ($?) {
        Write-Success "$package installed"
    } else {
        Write-Status "Installing $package..."
        pip install -q $package
    }
}

# Build executable
if ($BuildExe -or !$BuildInstaller) {
    Write-Status "Building NetworkVision.exe..."
    
    if (Test-Path $distDir) { Remove-Item $distDir -Recurse -Force }
    if (Test-Path $buildDir) { Remove-Item $buildDir -Recurse -Force }
    
    $pyinstallerArgs = @(
        "main.py",
        "--name=NetworkVision",
        "--distpath=$distDir",
        "--workpath=$buildDir",
        "--onefile",
        "--windowed",
        "--hidden-import=PyQt6",
        "--hidden-import=psutil",
        "--hidden-import=scapy",
        "--hidden-import=pandas",
        "--hidden-import=openpyxl",
        "--hidden-import=reportlab",
        "--console"
    )
    
    if (Verbose) {
        Write-Status "PyInstaller arguments: $($pyinstallerArgs -join ' ')"
    }
    
    & pyinstaller $pyinstallerArgs
    
    if ($LASTEXITCODE -eq 0) {
        $exePath = Join-Path $distDir "NetworkVision.exe"
        if (Test-Path $exePath) {
            Write-Success "Executable created: $exePath"
            Get-Item $exePath | ForEach-Object { Write-Success "Size: $([Math]::Round($_.Length / 1MB, 2)) MB" }
        } else {
            Write-Error "Executable not found at $exePath"
            exit 1
        }
    } else {
        Write-Error "PyInstaller build failed"
        exit 1
    }
}

# Build installer
if ($BuildInstaller) {
    Write-Status "Building Windows installer..."
    
    $innoSetupPath = "C:\Program Files (x86)\Inno Setup 6\ISCC.exe"
    if (-not (Test-Path $innoSetupPath)) {
        Write-Error "Inno Setup not found. Install from https://jrsoftware.org/isdl.php"
        exit 1
    }
    
    $issFile = Join-Path $scriptDir "install\network_vision.iss"
    if (-not (Test-Path $issFile)) {
        Write-Error "Installer script not found: $issFile"
        exit 1
    }
    
    & $innoSetupPath $issFile
    
    if ($LASTEXITCODE -eq 0) {
        $installerPath = Join-Path $scriptDir "NetworkVisionSetup.exe"
        if (Test-Path $installerPath) {
            Write-Success "Installer created: $installerPath"
        }
    } else {
        Write-Error "Installer build failed"
        exit 1
    }
}

Write-Status "Build complete!"
Write-Host "
Next steps:
  1. Test the executable: .\dist\NetworkVision.exe
  2. Run installer: .\NetworkVisionSetup.exe
  3. Distribute: share the .exe files with users
"
