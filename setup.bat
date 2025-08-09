@echo off
echo 🏥 Medical Assistant - Complete Setup
echo ================================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Python is not installed or not in PATH
    echo Please install Python 3.8 or higher from https://python.org
    echo.
    pause
    exit /b 1
)

echo ✅ Python found
echo.

REM Check if virtual environment exists
if not exist "venv" (
    echo 🔧 Setting up virtual environment...
    python setup_environment.py
    if errorlevel 1 (
        echo ❌ Failed to set up environment
        pause
        exit /b 1
    )
) else (
    echo ✅ Virtual environment already exists
)

echo.
echo 🚀 Starting installation...
call venv\Scripts\activate.bat
python install.py

echo.
echo Setup completed!
pause 