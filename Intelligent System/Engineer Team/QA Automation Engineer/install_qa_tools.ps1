# Installs QA tools into an isolated project-local Python environment.
# No administrator elevation, global package installation, or security-policy changes.
[CmdletBinding()]
param(
    [string]$ProjectRoot = (Get-Location).Path,
    [string[]]$Packages = @("pytest", "pytest-cov", "ruff", "pyright"),
    [switch]$InstallPlaywright
)

$ErrorActionPreference = "Stop"
$ToolsRoot = Join-Path $PSScriptRoot "Tools"
$RuntimeRoot = Join-Path $ToolsRoot ".runtime"
$VenvPath = Join-Path $RuntimeRoot "venv"
$Python = Get-Command python -ErrorAction SilentlyContinue
$PythonArgs = @()
if (-not $Python) {
    $Python = Get-Command py -ErrorAction SilentlyContinue
    if ($Python) { $PythonArgs = @("-3") }
}
if (-not $Python) {
    throw "Python 3 is required but was not found. Install Python or expose it to the connected Agent, then retry."
}

New-Item -ItemType Directory -Force -Path $RuntimeRoot | Out-Null
if (-not (Test-Path (Join-Path $VenvPath "Scripts/python.exe"))) {
    & $Python.Source @PythonArgs -m venv $VenvPath
    if ($LASTEXITCODE -ne 0) { throw "Failed to create the project-local QA virtual environment." }
}
$VenvPython = Join-Path $VenvPath "Scripts/python.exe"
& $VenvPython -m pip install --upgrade pip
if ($LASTEXITCODE -ne 0) { throw "Failed to prepare pip in the QA virtual environment." }

$SelectedPackages = @($Packages | Where-Object { $_ -and $_.Trim() } | Select-Object -Unique)
if ($InstallPlaywright -and ($SelectedPackages -notcontains "playwright")) {
    $SelectedPackages += "playwright"
}
if ($SelectedPackages.Count -gt 0) {
    & $VenvPython -m pip install @SelectedPackages
    if ($LASTEXITCODE -ne 0) { throw "One or more QA packages failed to install." }
}
if ($InstallPlaywright) {
    & $VenvPython -m playwright install chromium
    if ($LASTEXITCODE -ne 0) { throw "Playwright Chromium installation failed." }
}

& $VenvPython -m pytest --version
if ($LASTEXITCODE -ne 0) { throw "pytest smoke check failed." }
& $VenvPython -m ruff --version
if ($LASTEXITCODE -ne 0) { throw "ruff smoke check failed." }
& $VenvPython -m pyright --version
if ($LASTEXITCODE -ne 0) { throw "pyright smoke check failed." }

Write-Output "QA tool installation and smoke checks completed."
Write-Output "Python: $VenvPython"
Write-Output "Installed packages: $($SelectedPackages -join ', ')"
