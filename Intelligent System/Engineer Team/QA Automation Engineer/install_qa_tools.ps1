# Installs QA tools into an isolated project-local environment owned by this Engineer.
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
$ManifestPath = Join-Path $ToolsRoot "manifest.json"
$Python = Get-Command python -ErrorAction SilentlyContinue
$PythonArgs = @()
if (-not $Python) {
    $Python = Get-Command py -ErrorAction SilentlyContinue
    if ($Python) { $PythonArgs = @("-3") }
}
if (-not $Python) {
    throw "Python 3 is required but was not found. Install Python or expose it to the connected Agent, then retry."
}
if (-not (Test-Path -LiteralPath $ManifestPath -PathType Leaf)) {
    throw "Owned tool manifest is missing: $ManifestPath"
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
if ($SelectedPackages.Count -eq 0) { throw "No QA Automation baseline packages were selected." }
& $VenvPython -m pip install @SelectedPackages
if ($LASTEXITCODE -ne 0) { throw "One or more QA packages failed to install." }

# Verify every selected package using the exact isolated interpreter.
$Records = @()
foreach ($Package in $SelectedPackages) {
    $Show = @(& $VenvPython -m pip show $Package)
    if ($LASTEXITCODE -ne 0) { throw "Package verification failed: $Package" }
    $VersionLine = $Show | Where-Object { $_ -match '^Version:\s*' } | Select-Object -First 1
    if (-not $VersionLine) { throw "Installed version could not be verified: $Package" }
    $Version = ($VersionLine -replace '^Version:\s*', '').Trim()
    $Records += [pscustomobject]@{
        name = $Package; version = $Version; purpose = "QA Automation"
        install_location = $RuntimeRoot; status = "ready"
        installed_at = [DateTime]::UtcNow.ToString("o")
        last_used_at = [DateTime]::UtcNow.ToString("o")
        required_by = "QA Automation Engineer baseline"
        last_verified_at = [DateTime]::UtcNow.ToString("o")
    }
}
& $VenvPython -m pytest --version
if ($LASTEXITCODE -ne 0) { throw "pytest smoke check failed." }
if ($SelectedPackages -contains "ruff") {
    & $VenvPython -m ruff --version
    if ($LASTEXITCODE -ne 0) { throw "ruff smoke check failed." }
}
if ($SelectedPackages -contains "pyright") {
    & $VenvPython -m pyright --version
    if ($LASTEXITCODE -ne 0) { throw "pyright smoke check failed." }
}
if ($InstallPlaywright) {
    & $VenvPython -m playwright install chromium
    if ($LASTEXITCODE -ne 0) { throw "Playwright Chromium installation failed." }
    & $VenvPython -m playwright --version
    if ($LASTEXITCODE -ne 0) { throw "Playwright smoke check failed." }
}

$Manifest = Get-Content -LiteralPath $ManifestPath -Raw | ConvertFrom-Json
$Manifest.tools = @($Records)
$Manifest | ConvertTo-Json -Depth 30 | Set-Content -LiteralPath $ManifestPath -Encoding UTF8
Write-Output "QA Automation tools installed, version-verified and recorded in Tools/manifest.json."
Write-Output "Python: $VenvPython"
Write-Output "Installed packages: $($SelectedPackages -join ', ')"
