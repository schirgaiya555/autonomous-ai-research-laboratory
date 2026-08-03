param()

Set-StrictMode -Version Latest

$projectRoot = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $projectRoot

if (-Not (Test-Path -Path .env -PathType Leaf)) {
    Copy-Item -Path .env.example -Destination .env -Force
    Write-Host ".env created from .env.example"
}

Write-Host "Starting development containers..."
docker compose up -d --build

Write-Host "Development environment is running. Use './scripts/stop.ps1' to stop containers."