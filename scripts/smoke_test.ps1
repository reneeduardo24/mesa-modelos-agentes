$ErrorActionPreference = "Stop"

$Root = Split-Path -Parent $PSScriptRoot
$VenvPython = Join-Path $Root ".venv\Scripts\python.exe"

if (-not (Test-Path $VenvPython)) {
    throw "No existe .venv. Ejecuta scripts\setup.ps1 primero."
}

Push-Location $Root
try {
    & $VenvPython -m modelos_modificados.smoke_test
}
finally {
    Pop-Location
}
