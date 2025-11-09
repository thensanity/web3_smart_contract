# Web3 Smart Contract Project - Python Environment Setup
# PowerShell script to set up the correct Python environment

Write-Host "Setting up Python environment for Web3 Smart Contract Project..." -ForegroundColor Green
Write-Host ""

# Set Python path to the stable 3.12.10 version
$PythonPath = "C:\Users\ASUS\AppData\Local\Programs\Python\Python312"
$PythonExe = "$PythonPath\python.exe"
$PipExe = "$PythonPath\Scripts\pip.exe"

Write-Host "Python executable: $PythonExe" -ForegroundColor Cyan
Write-Host "Pip executable: $PipExe" -ForegroundColor Cyan
Write-Host ""

# Check if Python is accessible
try {
    $pythonVersion = & $PythonExe --version 2>&1
    Write-Host "✅ Python found: $pythonVersion" -ForegroundColor Green
} catch {
    Write-Host "❌ ERROR: Python not found at $PythonExe" -ForegroundColor Red
    Write-Host "Please ensure Python 3.12.10 is installed correctly." -ForegroundColor Yellow
    Read-Host "Press Enter to exit"
    exit 1
}

# Check if pip is accessible
try {
    $pipVersion = & $PipExe --version 2>&1
    Write-Host "✅ Pip found: $pipVersion" -ForegroundColor Green
} catch {
    Write-Host "❌ ERROR: Pip not found at $PipExe" -ForegroundColor Red
    Write-Host "Please ensure pip is installed correctly." -ForegroundColor Yellow
    Read-Host "Press Enter to exit"
    exit 1
}

Write-Host ""
Write-Host "✅ Python environment is properly configured!" -ForegroundColor Green
Write-Host ""

# Create function aliases for easy access
function python-web3 { & $PythonExe $args }
function pip-web3 { & $PipExe $args }

Write-Host "Available commands:" -ForegroundColor Yellow
Write-Host "  python-web3    - Use Python 3.12.10 for this project" -ForegroundColor White
Write-Host "  pip-web3       - Use pip for this project" -ForegroundColor White
Write-Host "  setup-web3     - Run the project setup" -ForegroundColor White
Write-Host ""

# Install project dependencies
Write-Host "Installing project dependencies..." -ForegroundColor Yellow
try {
    & $PipExe install -r requirements.txt
    Write-Host "✅ Dependencies installed successfully!" -ForegroundColor Green
} catch {
    Write-Host "❌ Error installing dependencies: $($_.Exception.Message)" -ForegroundColor Red
    Write-Host "Please check your internet connection and try again." -ForegroundColor Yellow
}

Write-Host ""
Write-Host "🎉 Web3 Smart Contract Project is ready!" -ForegroundColor Green
Write-Host ""
Write-Host "Next steps:" -ForegroundColor Yellow
Write-Host "1. Configure your .env file" -ForegroundColor White
Write-Host "2. Deploy contracts: python-web3 scripts/deploy.py --network sepolia" -ForegroundColor White
Write-Host "3. Start interacting: python-web3 scripts/interact.py" -ForegroundColor White
Write-Host ""

# Add to PowerShell profile for persistent aliases
$ProfilePath = $PROFILE.CurrentUserAllHosts
$ProfileDir = Split-Path $ProfilePath -Parent

if (-not (Test-Path $ProfileDir)) {
    New-Item -ItemType Directory -Path $ProfileDir -Force
}

$AliasCode = @"
# Web3 Smart Contract Project Aliases
function python-web3 { & "C:\Users\ASUS\AppData\Local\Programs\Python\Python312\python.exe" `$args }
function pip-web3 { & "C:\Users\ASUS\AppData\Local\Programs\Python\Python312\Scripts\pip.exe" `$args }
"@

if (-not (Test-Path $ProfilePath) -or -not (Get-Content $ProfilePath -ErrorAction SilentlyContinue | Select-String "python-web3")) {
    Add-Content -Path $ProfilePath -Value $AliasCode
    Write-Host "✅ Aliases added to PowerShell profile" -ForegroundColor Green
    Write-Host "Restart PowerShell to use 'python-web3' and 'pip-web3' commands globally" -ForegroundColor Cyan
}

Read-Host "Press Enter to continue"




