@echo off
REM ThamizhiMorph Web UI - Windows Startup Script
REM This script sets up and runs the Flask application

echo.
echo ========================================
echo ThamizhiMorph Web UI - Setup & Run
echo ========================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo Error: Python is not installed or not in PATH
    echo Please install Python from: https://www.python.org/downloads/
    pause
    exit /b 1
)

echo [1/5] Python found: 
python --version

REM Check if virtual environment exists
if not exist venv (
    echo [2/5] Creating virtual environment...
    python -m venv venv
    if errorlevel 1 (
        echo Error: Failed to create virtual environment
        pause
        exit /b 1
    )
    echo Virtual environment created successfully
) else (
    echo [2/5] Virtual environment already exists
)

REM Activate virtual environment
echo [3/5] Activating virtual environment...
call venv\Scripts\activate.bat

REM Install/upgrade dependencies
echo [4/5] Installing dependencies...
pip install -r requirements.txt --quiet
if errorlevel 1 (
    echo Error: Failed to install dependencies
    pause
    exit /b 1
)
echo Dependencies installed successfully

REM Check flookup
echo [5/5] Checking flookup...
flookup --help >nul 2>&1
if errorlevel 1 (
    echo Warning: flookup not found in PATH
    echo You may need to install foma from: https://fomafst.github.io/
    echo Or add Foma\bin directory to your PATH
    echo.
    pause
) else (
    echo flookup found successfully
    echo.
)

REM Start the application
echo.
echo ========================================
echo Starting Flask Application...
echo ========================================
echo.
echo Visit: http://localhost:5000
echo Press Ctrl+C to stop the server
echo.

python app.py

pause
