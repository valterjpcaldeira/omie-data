# PowerShell script to set up virtual environment for omie-data

Write-Host "Creating virtual environment..." -ForegroundColor Green
python -m venv venv

Write-Host "`nActivating virtual environment..." -ForegroundColor Green
.\venv\Scripts\Activate.ps1

Write-Host "`nUpgrading pip..." -ForegroundColor Green
python -m pip install --upgrade pip

Write-Host "`nInstalling dependencies..." -ForegroundColor Green
pip install -r requirements.txt

Write-Host "`nInstalling package in development mode..." -ForegroundColor Green
pip install -e .

Write-Host "`n✅ Setup complete!" -ForegroundColor Green
Write-Host "`nTo start Jupyter Notebook, run:" -ForegroundColor Yellow
Write-Host "  jupyter notebook" -ForegroundColor Cyan
