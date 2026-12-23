$ErrorActionPreference = "Stop"

$machineDir = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $machineDir

docker compose down
if ($LASTEXITCODE -ne 0) {
    throw "Could not stop the Testing Machine."
}

Write-Host "TESTING MACHINE: STOPPED"
