# Detect the host and project, then prepare applicable manual QA support tools.
# Run through the connected Agent using only permissions already granted by the host.
[CmdletBinding()]
param(
    [string]$ProjectRoot = (Get-Location).Path
)

$ErrorActionPreference = "Stop"
$ProjectRoot = (Resolve-Path $ProjectRoot).Path
$Installer = Join-Path $PSScriptRoot "install_qa_tools.ps1"
if (-not (Test-Path -LiteralPath $Installer -PathType Leaf)) {
    throw "QA Testing installer not found: $Installer"
}

if ($env:OS -ne "Windows_NT") {
    Write-Output "Windows desktop defaults are not applicable on this host."
    Write-Output "Select and verify native tools for this platform before manual QA."
    exit 0
}

$DesktopSignals = @(
    "CMakeLists.txt", "*.sln", "*.slnx", "*.vcxproj", "*.csproj",
    "*.wixproj", "*.pro", "*.qmlproject"
)
$DesktopProjectDetected = $false
foreach ($pattern in $DesktopSignals) {
    if (Get-ChildItem -Path $ProjectRoot -Filter $pattern -File -Recurse -ErrorAction SilentlyContinue |
        Where-Object { $_.FullName -notmatch '[\\/](\.git|\.venv|venv|node_modules|build|dist|\.runtime)[\\/]' } |
        Select-Object -First 1) {
        $DesktopProjectDetected = $true
        break
    }
}

$BuildRoots = @("builds", "build", "bin", "dist")
foreach ($name in $BuildRoots) {
    $candidate = Join-Path $ProjectRoot $name
    if (Test-Path -LiteralPath $candidate -PathType Container) {
        if (Get-ChildItem -Path $candidate -Filter "*.exe" -File -Recurse -ErrorAction SilentlyContinue |
            Select-Object -First 1) {
            $DesktopProjectDetected = $true
            break
        }
    }
}

if (-not $DesktopProjectDetected) {
    Write-Output "No clear Windows desktop application/build signal detected."
    Write-Output "Do not install desktop-specific defaults speculatively; inspect the application and select tools when its manual QA needs are known."
    exit 0
}

$Python = Get-Command python -ErrorAction SilentlyContinue
if (-not $Python) {
    $Python = Get-Command py -ErrorAction SilentlyContinue
}
if (-not $Python) {
    throw "A usable Python installation was not found. Report this prerequisite; do not attempt administrator installation or bypass host controls."
}

& $Installer -ProjectRoot $ProjectRoot
if ($LASTEXITCODE -ne 0) {
    throw "QA Testing tool installation or verification failed."
}

Write-Output "QA Testing bootstrap completed."
Write-Output "Windows desktop project detected: $DesktopProjectDetected"
