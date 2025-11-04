# PowerShell script to run the House Price Predictor app
Write-Host "========================================" -ForegroundColor Cyan
Write-Host " House Price Predictor" -ForegroundColor Cyan
Write-Host "========================================" -ForegroundColor Cyan
Write-Host ""

Set-Location $PSScriptRoot

# Check for virtual environment and use Python directly
$venvPython = "..\.venv\Scripts\python.exe"
$localVenvPython = ".venv\Scripts\python.exe"

if (Test-Path $venvPython) {
    Write-Host "Using virtual environment..." -ForegroundColor Green
    & $venvPython -m streamlit run app.py
} elseif (Test-Path $localVenvPython) {
    Write-Host "Using local virtual environment..." -ForegroundColor Green
    & $localVenvPython -m streamlit run app.py
} else {
    Write-Host "Using system Python..." -ForegroundColor Yellow
    python -m streamlit run app.py
}

