$ErrorActionPreference = "Stop"

$Root = Split-Path -Parent $PSScriptRoot
$Solara = Join-Path $Root ".venv\Scripts\solara.exe"
$App = Join-Path $Root "modelos_modificados\wolf_sheep\app.py"

if (-not (Test-Path $Solara)) {
    throw "No existe Solara en .venv. Ejecuta scripts\setup.ps1 primero."
}

Push-Location $Root
try {
    & $Solara run $App
}
finally {
    Pop-Location
}
