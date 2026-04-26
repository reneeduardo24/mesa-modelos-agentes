$ErrorActionPreference = "Stop"

$Root = Split-Path -Parent $PSScriptRoot
$Venv = Join-Path $Root ".venv"
$VenvPython = Join-Path $Venv "Scripts\python.exe"
$Requirements = Join-Path $Root "requirements.txt"

if (-not (Get-Command git -ErrorAction SilentlyContinue)) {
    throw "Git es requerido para instalar Mesa desde GitHub."
}

if (-not (Test-Path $VenvPython)) {
    python -m venv $Venv
}

& $VenvPython -m pip install -U pip
& $VenvPython -m pip install -r $Requirements
& $VenvPython -m modelos_modificados.smoke_test

Write-Host "Instalacion lista. Usa scripts\run_wolf_sheep.ps1 o scripts\run_schelling.ps1."
