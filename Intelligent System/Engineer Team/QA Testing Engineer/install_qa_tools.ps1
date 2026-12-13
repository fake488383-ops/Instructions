# Install manual desktop QA support packages into this Engineer's isolated environment.
# No administrator elevation, global Python package installation, or security-policy changes.
[CmdletBinding()]
param(
    [string]$ProjectRoot = (Get-Location).Path,
    [string[]]$Packages = @("pywinauto", "uiautomation", "Pillow", "psutil")
)

$ErrorActionPreference = "Stop"
$ProjectRoot = (Resolve-Path $ProjectRoot).Path
$ToolsRoot = Join-Path $PSScriptRoot "Tools"
$RuntimeRoot = Join-Path $ToolsRoot ".runtime"
$VenvPath = Join-Path $RuntimeRoot "venv"
$ManifestPath = Join-Path $ToolsRoot "manifest.json"
if (-not (Test-Path -LiteralPath $ManifestPath -PathType Leaf)) {
    throw "Owned tool manifest is missing: $ManifestPath"
}

$Python = Get-Command python -ErrorAction SilentlyContinue
$PythonArgs = @()
if (-not $Python) {
    $Python = Get-Command py -ErrorAction SilentlyContinue
    if ($Python) { $PythonArgs = @("-3") }
}
if (-not $Python) { throw "Python 3 was not found or is not exposed to the connected Agent." }

New-Item -ItemType Directory -Force -Path $RuntimeRoot | Out-Null
$VenvPython = Join-Path $VenvPath "Scripts/python.exe"
if (-not (Test-Path -LiteralPath $VenvPython -PathType Leaf)) {
    & $Python.Source @PythonArgs -m venv $VenvPath
    if ($LASTEXITCODE -ne 0) { throw "Failed to create the isolated QA Testing virtual environment." }
}
if (-not (Test-Path -LiteralPath $VenvPython -PathType Leaf)) {
    throw "Virtual environment Python was not created: $VenvPython"
}
& $VenvPython -m pip install --upgrade pip
if ($LASTEXITCODE -ne 0) { throw "Failed to prepare pip in the isolated QA environment." }

$SelectedPackages = @($Packages | Where-Object { $_ -and $_.Trim() } | Select-Object -Unique)
if ($SelectedPackages.Count -eq 0) { throw "No applicable QA Testing packages were selected." }
& $VenvPython -m pip install @SelectedPackages
if ($LASTEXITCODE -ne 0) { throw "One or more QA Testing packages failed to install." }

$ImportChecks = @{
    "pywinauto" = "pywinauto"
    "uiautomation" = "uiautomation"
    "Pillow" = "PIL"
    "psutil" = "psutil"
}
$Records = @()
foreach ($Package in $SelectedPackages) {
    if (-not $ImportChecks.ContainsKey($Package)) { throw "No import verification is defined for package: $Package" }
    $Module = $ImportChecks[$Package]
    & $VenvPython -c "import importlib; importlib.import_module('$Module')"
    if ($LASTEXITCODE -ne 0) { throw "Import verification failed for $Package ($Module)." }
    $Show = @(& $VenvPython -m pip show $Package)
    if ($LASTEXITCODE -ne 0) { throw "Version verification failed for $Package." }
    $VersionLine = $Show | Where-Object { $_ -match '^Version:\s*' } | Select-Object -First 1
    if (-not $VersionLine) { throw "Installed version could not be verified: $Package" }
    $Version = ($VersionLine -replace '^Version:\s*', '').Trim()
    $Records += [pscustomobject]@{
        name = $Package; version = $Version; purpose = "Manual desktop QA"
        install_location = $RuntimeRoot; status = "ready"
        installed_at = [DateTime]::UtcNow.ToString("o")
        last_used_at = [DateTime]::UtcNow.ToString("o")
        required_by = "QA Testing Engineer Windows desktop baseline"
        last_verified_at = [DateTime]::UtcNow.ToString("o")
    }
}

$Manifest = Get-Content -LiteralPath $ManifestPath -Raw | ConvertFrom-Json
$Manifest.tools = @($Records)
$Manifest | ConvertTo-Json -Depth 30 | Set-Content -LiteralPath $ManifestPath -Encoding UTF8
Write-Output "QA Testing tools installed, import/version-verified and recorded in Tools/manifest.json."
Write-Output "Project: $ProjectRoot"
Write-Output "Python: $VenvPython"
Write-Output "Packages: $($SelectedPackages -join ', ')"
Write-Output "Note: UI access still depends on the connected Agent, Windows session, application and host permissions."
