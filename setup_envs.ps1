$ErrorActionPreference = "Stop"
$root = $PSScriptRoot
$commonPackage = Join-Path $root "common_calculator"

Write-Host "Creating five independent virtual environments..."
1..5 | ForEach-Object {
    $app = "app$_"
    $appPath = Join-Path $root "apps\$app"
    $venvPath = Join-Path $appPath ".venv"
    $python = Join-Path $venvPath "Scripts\python.exe"

    if (-not (Test-Path $venvPath)) {
        py -m venv $venvPath
    }

    & $python -m pip install --upgrade pip
    & $python -m pip install fastapi "uvicorn[standard]" requests pydantic
    & $python -m pip install -e $commonPackage

    Write-Host "Ready: $app"
}
Write-Host "All five environments are ready."
