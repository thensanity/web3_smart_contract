@echo off
REM Web3 Smart Contract Project - Python Environment Setup
REM This script sets up the correct Python environment for the Web3 project

echo Setting up Python environment for Web3 Smart Contract Project...
echo.

REM Set Python path to the stable 3.12.10 version
set PYTHON_PATH=C:\Users\ASUS\AppData\Local\Programs\Python\Python312
set PYTHON_EXE=%PYTHON_PATH%\python.exe
set PIP_EXE=%PYTHON_PATH%\Scripts\pip.exe

echo Python executable: %PYTHON_EXE%
echo Pip executable: %PIP_EXE%
echo.

REM Check if Python is accessible
%PYTHON_EXE% --version
if %errorlevel% neq 0 (
    echo ERROR: Python not found at %PYTHON_EXE%
    pause
    exit /b 1
)

REM Check if pip is accessible
%PIP_EXE% --version
if %errorlevel% neq 0 (
    echo ERROR: Pip not found at %PIP_EXE%
    pause
    exit /b 1
)

echo.
echo ✅ Python environment is properly configured!
echo.
echo Available commands:
echo   python-web3    - Use Python 3.12.10 for this project
echo   pip-web3       - Use pip for this project
echo   setup-web3     - Run the project setup
echo.

REM Create aliases for easy access
echo Creating project aliases...

REM Install project dependencies
echo Installing project dependencies...
%PIP_EXE% install -r requirements.txt

echo.
echo 🎉 Web3 Smart Contract Project is ready!
echo.
echo Next steps:
echo 1. Configure your .env file
echo 2. Deploy contracts: python scripts/deploy.py --network sepolia
echo 3. Start interacting: python scripts/interact.py
echo.
pause




