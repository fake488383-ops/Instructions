[CmdletBinding()]
param(
  [ValidateSet("Automation","Manual","All")]
  [string]$Engineer = "All",
  [string[]]$Tool = @()
)
$ErrorActionPreference = "Stop"
$SystemRoot = Split-Path -Parent (Split-Path -Parent $MyInvocation.MyCommand.Path)
$ManifestPath = Join-Path $SystemRoot "Core Configuration/qa_tools_manifest.json"
$InstallerPath = Join-Path $SystemRoot "Core Configuration/install_qa_tools.ps1"
$Manifest = Get-Content $ManifestPath -Raw | ConvertFrom-Json
if (!$Tool -or $Tool.Count -eq 0) { throw "Explicitly select only the required QA tools with -Tool. Blanket installation is disabled." }
$KnownTools = @()
if ($Engineer -in @("Automation","All")) { $KnownTools += @($Manifest.automation | ForEach-Object { $_.tool }) }
if ($Engineer -in @("Manual","All")) { $KnownTools += @($Manifest.manual | ForEach-Object { $_.tool }) }
$InvalidTools = @($Tool | Where-Object { $_ -notin $KnownTools })
if ($InvalidTools.Count -gt 0) { throw "Selected tool does not belong to the selected engineer scope: $($InvalidTools -join ", ")" }
$Missing = @()

function Test-PythonPackages($Owner, $Tool, $Packages, $Browser) {
  $toolRoot = Join-Path $SystemRoot (Join-Path $Owner (Join-Path "Tools" $Tool))
  $python = Join-Path $toolRoot ".venv/Scripts/python.exe"
  if (!(Test-Path $python)) { $script:Missing += "$Owner/$Tool (venv missing)"; return }
  foreach ($package in $Packages) {
    & $python -m pip show $package *> $null
    if ($LASTEXITCODE -ne 0) { $script:Missing += "$Owner/$Tool ($package missing)" }
  }
  if ($Browser) {
    $browserCache = Join-Path $toolRoot ".cache/ms-playwright"
    $env:PLAYWRIGHT_BROWSERS_PATH = $browserCache
    & $python -m playwright install --list *> $null
    if ($LASTEXITCODE -ne 0 -or !(Test-Path $browserCache)) {
      $script:Missing += "$Owner/$Tool (Chromium browser missing)"
    } else {
      $browserDirs = @(Get-ChildItem $browserCache -Directory -ErrorAction SilentlyContinue)
      if ($browserDirs.Count -eq 0) { $script:Missing += "$Owner/$Tool (Chromium browser missing)" }
    }
  }
}
function Test-NpmPackages($Owner, $Tool, $Packages) {
  $toolRoot = Join-Path $SystemRoot (Join-Path $Owner (Join-Path "Tools" $Tool))
  if (!(Get-Command node -ErrorAction SilentlyContinue) -or !(Get-Command npm -ErrorAction SilentlyContinue)) {
    $script:Missing += "$Owner/$Tool (Node.js/npm unavailable)"
    return
  }
  foreach ($package in $Packages) {
    $packageJson = Join-Path $toolRoot ("node_modules/" + $package + "/package.json")
    if (!(Test-Path $packageJson)) { $script:Missing += "$Owner/$Tool ($package missing)"; continue }
    if ($package -eq "pyright") {
      $cli = Join-Path $toolRoot "node_modules/pyright/index.js"
      if (!(Test-Path $cli)) { $script:Missing += "$Owner/$Tool (Pyright CLI missing)"; continue }
      & node $cli --version *> $null
      if ($LASTEXITCODE -ne 0) { $script:Missing += "$Owner/$Tool (Pyright version check failed)" }
    }
  }
}
if ($Engineer -in @("Automation","All")) {
  foreach ($tool in @($Manifest.automation | Where-Object { $_.tool -in $Tool })) {
    if ($tool.kind -in @("python","playwright")) {
      Test-PythonPackages "QA Automation Engineer" $tool.tool $tool.packages ($tool.kind -eq "playwright")
    } elseif ($tool.kind -eq "npm") {
      Test-NpmPackages "QA Automation Engineer" $tool.tool $tool.packages
    }
  }
}
if ($Engineer -in @("Manual","All")) {
  foreach ($tool in @($Manifest.manual | Where-Object { $_.tool -in $Tool })) {
    Test-PythonPackages "QA Testing Engineer" $tool.tool $tool.packages $false
  }
}
if ($Missing.Count -eq 0) {
  Write-Output "QA_BOOTSTRAP=ALREADY_VERIFIED"
  Write-Output "Selected QA tools are present in their engineer-owned Tools folders. No installation needed."
} else {
  Write-Output "QA_BOOTSTRAP=MISSING_TOOLS"
  $Missing | ForEach-Object { Write-Output "MISSING: $_" }
  if (!(Test-Path $InstallerPath)) { throw "Installer not found: $InstallerPath" }
  Write-Output "Installing/verifying required QA tools..."
  & $InstallerPath -Engineer $Engineer -Tool $Tool
  if ($LASTEXITCODE -ne 0) { throw "QA tool installer failed with exit code $LASTEXITCODE" }
  Write-Output "QA_BOOTSTRAP=INSTALLER_COMPLETED"
}
