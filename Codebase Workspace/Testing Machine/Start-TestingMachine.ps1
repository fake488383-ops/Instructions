$ErrorActionPreference = "Stop"

$machineDir = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $machineDir

Write-Host "Checking Docker..."
docker info *> $null
if ($LASTEXITCODE -ne 0) {
    throw "Docker Desktop is not running. Start Docker Desktop, then run this script again."
}

Write-Host "Building and starting the isolated Testing Machine..."
docker compose up -d --build
if ($LASTEXITCODE -ne 0) {
    throw "Docker Compose could not start the Testing Machine."
}

Write-Host "Verifying container..."
$running = docker compose ps --status running --services
if ($LASTEXITCODE -ne 0 -or $running -notcontains "testing-machine") {
    throw "Testing Machine did not reach running state."
}

$pythonVersion = docker compose exec -T testing-machine python --version
if ($LASTEXITCODE -ne 0) {
    throw "Python verification failed inside the Testing Machine."
}

Write-Host ""
Write-Host "TESTING MACHINE: RUNNING"
Write-Host $pythonVersion
Write-Host "Workspace: $machineDir\Workspace"
Write-Host "Test projects: $machineDir\Test Projects"
Write-Host "Test results: $machineDir\Test Results"
