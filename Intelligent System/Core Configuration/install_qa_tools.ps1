[CmdletBinding()]
param([ValidateSet("Automation","Manual","All")][string]$Engineer="All",[string[]]$Tool=@())
$ErrorActionPreference="Stop"
$SystemRoot=Split-Path -Parent (Split-Path -Parent $MyInvocation.MyCommand.Path)
$Manifest=Get-Content (Join-Path $SystemRoot "Core Configuration/qa_tools_manifest.json") -Raw | ConvertFrom-Json
if (!$Tool -or $Tool.Count -eq 0) { throw "Explicitly select only the required QA tools with -Tool. Blanket installation is disabled." }
$KnownTools = @()
if ($Engineer -in @("Automation","All")) { $KnownTools += @($Manifest.automation | ForEach-Object { $_.tool }) }
if ($Engineer -in @("Manual","All")) { $KnownTools += @($Manifest.manual | ForEach-Object { $_.tool }) }
$InvalidTools = @($Tool | Where-Object { $_ -notin $KnownTools })
if ($InvalidTools.Count -gt 0) { throw "Selected tool does not belong to the selected engineer scope: $($InvalidTools -join ", ")" }
$Results=@()
function Install-PythonTool($Owner,$Tool,$Packages,$Browser) {
  $folder=Join-Path $SystemRoot (Join-Path $Owner (Join-Path "Tools" $Tool))
  New-Item -ItemType Directory -Force -Path $folder | Out-Null
  $venv=Join-Path $folder ".venv"
  if (!(Test-Path (Join-Path $venv "Scripts/python.exe"))) { python -m venv $venv }
  $py=Join-Path $venv "Scripts/python.exe"
  & $py -m pip install --disable-pip-version-check --index-url https://pypi.org/simple --upgrade pip
  if ($LASTEXITCODE -ne 0) { throw "pip bootstrap failed for $Owner/$Tool" }
  & $py -m pip install --disable-pip-version-check --index-url https://pypi.org/simple @Packages
  if ($LASTEXITCODE -ne 0) { throw "Package installation failed for $Owner/$Tool" }
  if ($Browser) {
    $cache=Join-Path $folder ".cache/ms-playwright"
    New-Item -ItemType Directory -Force -Path $cache | Out-Null
    $env:PLAYWRIGHT_BROWSERS_PATH=$cache
    & $py -m playwright install chromium
    if ($LASTEXITCODE -ne 0) { throw "Playwright browser install failed" }
  }
  $versionLines=@()
  foreach($pkg in $Packages) {
    $show=& $py -m pip show $pkg
    if($LASTEXITCODE -ne 0) { throw "Installed package verification failed: $pkg" }
    $versionLine=$show | Where-Object { $_ -like "Version:*" } | Select-Object -First 1
    if(!$versionLine) { throw "Version metadata missing for $pkg" }
    $versionLines+=("$pkg==$($versionLine -replace '^Version:\\s*','')")
  }
  return [pscustomobject]@{owner=$Owner;tool=$Tool;install_path=$folder;environment=$venv;packages=$Packages;verified=$true;versions=($versionLines -join ";")}
}
function Install-NpmTool($Owner,$Tool,$Packages) {
  if (!(Get-Command node -ErrorAction SilentlyContinue) -or !(Get-Command npm -ErrorAction SilentlyContinue)) { throw "Node.js/npm is required for $Tool. No global install attempted." }
  $folder=Join-Path $SystemRoot (Join-Path $Owner (Join-Path "Tools" $Tool))
  New-Item -ItemType Directory -Force -Path $folder | Out-Null
  $env:npm_config_cache=Join-Path $folder ".npm-cache"
  foreach($pkg in $Packages) { npm install --registry=https://registry.npmjs.org --prefix $folder --no-save $pkg; if($LASTEXITCODE -ne 0){throw "npm install failed for $pkg"} }
  $cli=Join-Path $folder "node_modules/pyright/index.js"
  if (!(Test-Path $cli)) { throw "Pyright local CLI missing after installation" }
  $versionOutput=& node $cli --version
  if($LASTEXITCODE -ne 0){throw "Pyright version verification failed"}
  $versionMatch=[regex]::Match([string]$versionOutput,'([0-9]+\.[0-9]+\.[0-9]+)')
  if(!$versionMatch.Success){throw "Pyright semantic version could not be verified"}
  return [pscustomobject]@{owner=$Owner;tool=$Tool;install_path=$folder;packages=$Packages;verified=$true;versions=("pyright=="+$versionMatch.Groups[1].Value)}
}
if ($Engineer -in @("Automation","All") -and @($Tool | Where-Object { $_ -in @($Manifest.automation | ForEach-Object { $_.tool }) }).Count -gt 0) {
  foreach($t in @($Manifest.automation | Where-Object { $_.tool -in $Tool })) {
    if($t.kind -eq "python") { $Results+=Install-PythonTool "QA Automation Engineer" $t.tool $t.packages $false }
    elseif($t.kind -eq "playwright") { $Results+=Install-PythonTool "QA Automation Engineer" $t.tool $t.packages $true }
    elseif($t.kind -eq "npm") { $Results+=Install-NpmTool "QA Automation Engineer" $t.tool $t.packages }
  }
  $qt=[pscustomobject]@{tool="CTest + Qt Test";status="DETECT_ONLY";ctest=(Get-Command ctest -ErrorAction SilentlyContinue | Select-Object -ExpandProperty Source -ErrorAction SilentlyContinue);cmake=(Get-Command cmake -ErrorAction SilentlyContinue | Select-Object -ExpandProperty Source -ErrorAction SilentlyContinue);note="Reuse project Qt/CMake installation; not installed by this script."}
  $Results+=$qt
}
if ($Engineer -in @("Manual","All") -and @($Tool | Where-Object { $_ -in @($Manifest.manual | ForEach-Object { $_.tool }) }).Count -gt 0) {
  foreach($t in @($Manifest.manual | Where-Object { $_.tool -in $Tool })) { $Results+=Install-PythonTool "QA Testing Engineer" $t.tool $t.packages $false }
}
# Register only packages whose isolated installation and version check succeeded.
$autoResults=@($Results | Where-Object { $_.owner -eq "QA Automation Engineer" -and $_.verified -eq $true -and $_.tool })
if ($autoResults.Count -gt 0) {
  $inventoryPath=Join-Path $SystemRoot "QA Automation Engineer/qa_tool_inventory.json"
  $inventory=Get-Content $inventoryPath -Raw | ConvertFrom-Json
  $records=@($inventory.tools)
  foreach($item in $autoResults) {
    if($item.tool -eq "CTest + Qt Test") { continue }
    $packageLines=@()
    if($item.versions) { $packageLines=@(([string]$item.versions) -split ";") }
    foreach($line in $packageLines) {
      if($line -match "^([A-Za-z0-9_.-]+)==(.+)$") {
        $pkg=$Matches[1]; $ver=$Matches[2]
        $isPyright=($item.tool -eq "pyright")
        $ecosystem=if($isPyright){"npm"}else{"python"}
        $source=if($isPyright){"npm registry"}else{"PyPI"}
        $manager=if($isPyright){"npm"}else{"pip"}
        $existing=@($records | Where-Object { $_.package_name -eq $pkg -and $_.install_path -eq $item.install_path })
        if($existing.Count -gt 0) {
          $existing[0].version=$ver
          $existing[0].install_date=(Get-Date).ToUniversalTime().ToString("o")
          $existing[0].pinned=$true; $existing[0].core=$true; $existing[0].active=$false
        } else {
          $records+=@([pscustomobject]@{
            ecosystem=$ecosystem; package_name=$pkg; version=$ver
            purpose="QA tool: $($item.tool)"; source=$source
            install_date=(Get-Date).ToUniversalTime().ToString("o"); last_used=$null
            dependent_tests=@(); install_scope="engineer_owned_tools_subfolder"
            owner="QA Automation Engineer"; pinned=$true; core=$true; active=$false
            usage_count=0; lifecycle_class="CORE"; used_by_tasks=@()
            install_path=$item.install_path; package_manager=$manager
            environment_path=$item.environment
          })
        }
      }
    }
  }
  $inventory.tools=@($records)
  $inventory.count=$inventory.tools.Count
  $inventory | ConvertTo-Json -Depth 10 | Set-Content -Encoding UTF8 $inventoryPath
}
$statusPath=Join-Path $SystemRoot "tool_installation_status.json"
$report=[pscustomobject]@{updated_at=(Get-Date).ToUniversalTime().ToString("o");engineer=$Engineer;selected_tools=$Tool;results=$Results}
$report | ConvertTo-Json -Depth 8 | Set-Content -Encoding UTF8 $statusPath
$report | ConvertTo-Json -Depth 8
