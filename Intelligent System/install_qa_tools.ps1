[CmdletBinding()]
param([ValidateSet("Automation","Manual","All")][string]$Engineer="All")
$ErrorActionPreference="Stop"
$SystemRoot=Split-Path -Parent $MyInvocation.MyCommand.Path
$Manifest=Get-Content (Join-Path $SystemRoot "qa_tools_manifest.json") -Raw | ConvertFrom-Json
$Results=@()
function Install-PythonTool($Owner,$Tool,$Packages,$Browser) {
  $folder=Join-Path $SystemRoot (Join-Path $Owner (Join-Path "Tools" $Tool))
  New-Item -ItemType Directory -Force -Path $folder | Out-Null
  $venv=Join-Path $folder ".venv"
  if (!(Test-Path (Join-Path $venv "Scripts/python.exe"))) { python -m venv $venv }
  $py=Join-Path $venv "Scripts/python.exe"
  & $py -m pip install --disable-pip-version-check --upgrade pip
  if ($LASTEXITCODE -ne 0) { throw "pip bootstrap failed for $Owner/$Tool" }
  & $py -m pip install --disable-pip-version-check @Packages
  if ($LASTEXITCODE -ne 0) { throw "Package installation failed for $Owner/$Tool" }
  if ($Browser) {
    $cache=Join-Path $folder ".cache/ms-playwright"
    New-Item -ItemType Directory -Force -Path $cache | Out-Null
    $env:PLAYWRIGHT_BROWSERS_PATH=$cache
    & $py -m playwright install chromium
    if ($LASTEXITCODE -ne 0) { throw "Playwright browser install failed" }
  }
  $version=& $py -m pip freeze
  return [pscustomobject]@{owner=$Owner;tool=$Tool;install_path=$folder;environment=$venv;packages=$Packages;verified=$true;versions=($version -join ";")}
}
function Install-NpmTool($Owner,$Tool,$Packages) {
  if (!(Get-Command node -ErrorAction SilentlyContinue) -or !(Get-Command npm -ErrorAction SilentlyContinue)) { throw "Node.js/npm is required for $Tool. No global install attempted." }
  $folder=Join-Path $SystemRoot (Join-Path $Owner (Join-Path "Tools" $Tool))
  New-Item -ItemType Directory -Force -Path $folder | Out-Null
  $env:npm_config_cache=Join-Path $folder ".npm-cache"
  foreach($pkg in $Packages) { npm install --prefix $folder --no-save $pkg; if($LASTEXITCODE -ne 0){throw "npm install failed for $pkg"} }
  $cli=Join-Path $folder "node_modules/pyright/index.js"
  if (!(Test-Path $cli)) { throw "Pyright local CLI missing after installation" }
  $version=& node $cli --version
  if($LASTEXITCODE -ne 0){throw "Pyright version verification failed"}
  return [pscustomobject]@{owner=$Owner;tool=$Tool;install_path=$folder;packages=$Packages;verified=$true;versions=$version}
}
if ($Engineer -in @("Automation","All")) {
  foreach($t in $Manifest.automation) {
    if($t.kind -eq "python") { $Results+=Install-PythonTool "QA Automation Engineer" $t.tool $t.packages $false }
    elseif($t.kind -eq "playwright") { $Results+=Install-PythonTool "QA Automation Engineer" $t.tool $t.packages $true }
    elseif($t.kind -eq "npm") { $Results+=Install-NpmTool "QA Automation Engineer" $t.tool $t.packages }
  }
  $qt=[pscustomobject]@{tool="CTest + Qt Test";status="DETECT_ONLY";ctest=(Get-Command ctest -ErrorAction SilentlyContinue | Select-Object -ExpandProperty Source -ErrorAction SilentlyContinue);cmake=(Get-Command cmake -ErrorAction SilentlyContinue | Select-Object -ExpandProperty Source -ErrorAction SilentlyContinue);note="Reuse project Qt/CMake installation; not installed by this script."}
  $Results+=$qt
}
if ($Engineer -in @("Manual","All")) {
  foreach($t in $Manifest.manual) { $Results+=Install-PythonTool "QA Testing Engineer" $t.tool $t.packages $false }
}
$statusPath=Join-Path $SystemRoot "tool_installation_status.json"
$report=[pscustomobject]@{updated_at=(Get-Date).ToUniversalTime().ToString("o");engineer=$Engineer;results=$Results}
$report | ConvertTo-Json -Depth 8 | Set-Content -Encoding UTF8 $statusPath
$report | ConvertTo-Json -Depth 8
