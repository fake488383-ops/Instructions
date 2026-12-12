# Detects project signals and prepares the smallest useful local QA tool baseline.
# Run from the connected Agent with the project's already-granted permissions.
[CmdletBinding()]
param(
    [string]$ProjectRoot = (Get-Location).Path
)

$ErrorActionPreference = "Stop"
$ProjectRoot = (Resolve-Path $ProjectRoot).Path
$Installer = Join-Path $PSScriptRoot "install_qa_tools.ps1"
if (-not (Test-Path $Installer)) { throw "QA installer not found: $Installer" }

$Packages = [System.Collections.Generic.List[string]]::new()
$Packages.Add("pytest")
$Packages.Add("pytest-cov")

$PythonProject = (Test-Path (Join-Path $ProjectRoot "pyproject.toml")) -or
                 (Test-Path (Join-Path $ProjectRoot "requirements.txt")) -or
                 (Test-Path (Join-Path $ProjectRoot "setup.py"))
$HasPythonFiles = @(Get-ChildItem -Path $ProjectRoot -Filter "*.py" -File -Recurse -ErrorAction SilentlyContinue |
    Where-Object { $_.FullName -notmatch '[\\/](\.git|\.venv|venv|build|dist|\.runtime)[\\/]' } |
    Select-Object -First 1).Count -gt 0

if ($PythonProject -or $HasPythonFiles) {
    $Packages.Add("ruff")
    $Packages.Add("pyright")
}

$HasWebProject = (Test-Path (Join-Path $ProjectRoot "package.json")) -or
                 (Test-Path (Join-Path $ProjectRoot "playwright.config.ts")) -or
                 (Test-Path (Join-Path $ProjectRoot "playwright.config.js"))
$InstallPlaywright = $HasWebProject

& $Installer -ProjectRoot $ProjectRoot -Packages @($Packages.ToArray()) -InstallPlaywright:$InstallPlaywright
if ($LASTEXITCODE -ne 0) { throw "QA tool bootstrap failed." }

Write-Output "QA bootstrap completed for: $ProjectRoot"
Write-Output "Python project detected: $PythonProject"
Write-Output "Python source detected: $HasPythonFiles"
Write-Output "Web project detected: $HasWebProject"
Write-Output "Playwright requested: $InstallPlaywright"
