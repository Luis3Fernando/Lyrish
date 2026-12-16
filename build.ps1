$ErrorActionPreference = "Stop"
Set-Location $PSScriptRoot

$environmentPython = Join-Path $PSScriptRoot "env\Scripts\python.exe"
$python = if (Test-Path $environmentPython) { $environmentPython } else { "python" }

& $python -m pip install --quiet -e ".[build]"
if ($LASTEXITCODE -ne 0) { throw "No se pudieron instalar las dependencias de compilación." }

& $python -m PyInstaller --noconfirm --clean --onefile --console --name Lyrish --icon assets/logo.png lyrish/__main__.py
if ($LASTEXITCODE -ne 0) { throw "PyInstaller no pudo crear el ejecutable." }

Write-Host ""
Write-Host "Listo: dist\Lyrish.exe" -ForegroundColor Green
