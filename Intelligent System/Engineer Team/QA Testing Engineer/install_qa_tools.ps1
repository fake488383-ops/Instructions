# Install manual desktop QA support packages into an isolated environment owned by this Engineer.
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

$Python = Get-Command python -ErrorAction SilentlyContinue
$PythonArgs = @()
if (-not $Python) {
    $Python = Get-Command py -ErrorAction SilentlyContinue
    if ($Python) { $PythonArgs = @("-3") }
}
if (-not $Python) {
    throw "Python 3 is required but was not found or is not exposed to the connected Agent."
}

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

$Verification = @'
import importlib
checks = {
    "pywinauto": "pywinauto",
    "uiautomation": "uiautomation",
    "Pillow": "PIL",
    "psutil": "psutil",
}
failed = []
for package, module in checks.items():
    try:
        imported = importlib.import_module(module)
        version = getattr(imported, "__version__", "import-ok")
        print(f"{package}: READY ({version})")
    except Exception as exc:
        print(f"{package}: FAILED ({exc})")
        failed.append(package)
if failed:
    raise SystemExit("Verification failed: " + ", ".join(failed))
'@
& $VenvPython -c $Verification
if ($LASTEXITCODE -ne 0) { throw "QA Testing package import verification failed." }

Write-Output "QA Testing tools installed and import-verified."
Write-Output "Project: $ProjectRoot"
Write-Output "Python: $VenvPython"
Write-Output "Packages: $($SelectedPackages -join ', ')"
Write-Output "Note: UI access still depends on the connected Agent, Windows session, application and host permissions."
