@echo off
REM =============================================================================
REM Medical Assistant - Windows Startup Script
REM Professional Windows batch file for launching the Medical Assistant
REM =============================================================================

setlocal enabledelayedexpansion

echo.
echo ================================================================================
echo 🏥 Medical Assistant - AI-Powered Medical Education Tool
echo ================================================================================
echo.

REM Check if Python is installed
python --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Error: Python is not installed or not in PATH
    echo Please install Python 3.8 or higher from https://python.org
    echo.
    pause
    exit /b 1
)

echo ✅ Python found
python --version

REM Check if pip is available
python -m pip --version >nul 2>&1
if errorlevel 1 (
    echo ❌ Error: pip is not available
    echo Please install pip: https://pip.pypa.io/en/stable/installation/
    echo.
    pause
    exit /b 1
)

echo ✅ pip available

REM Check if virtual environment exists
if exist "venv\Scripts\activate.bat" (
    echo 🔧 Activating virtual environment...
    call venv\Scripts\activate.bat
    echo ✅ Virtual environment activated
) else (
    echo ⚠️  No virtual environment found
    echo 💡 Consider creating one: python -m venv venv
)

REM Check if dependencies are installed
echo.
echo 🔍 Checking dependencies...
python -c "import google.generativeai, requests, PIL, cv2, numpy, pyttsx3, speech_recognition, pyaudio, keyboard, pyautogui, psutil" >nul 2>&1
if errorlevel 1 (
    echo ❌ Missing dependencies detected
    echo 📦 Installing dependencies...
    
    REM Try to install from requirements.txt
    python -m pip install -r requirements.txt
    if errorlevel 1 (
        echo ❌ Failed to install from requirements.txt
        echo 🔧 Running dependency installer...
        python install_dependencies.py
        if errorlevel 1 (
            echo ❌ Failed to install dependencies
            echo Please check the error messages above
            pause
            exit /b 1
        )
    )
    echo ✅ Dependencies installed
) else (
    echo ✅ All dependencies available
)

REM Check if config.json exists
if not exist "config.json" (
    echo ⚠️  Configuration file not found
    if exist "config_example.json" (
        echo 📋 Creating configuration from example...
        copy "config_example.json" "config.json"
        echo ✅ Configuration file created
        echo ⚠️  Please edit config.json with your API key
    ) else (
        echo ❌ No configuration file or example found
        echo Please create config.json with your API key
    )
)

REM Check API key
echo.
echo 🔑 Checking API key...
python -c "import json; config=json.load(open('config.json')); print('API key:', config.get('api_key', 'NOT SET')[:10] + '...' if config.get('api_key') else 'NOT SET')" 2>nul
if errorlevel 1 (
    echo ❌ Error reading configuration
)

echo.
echo 🚀 Starting Medical Assistant...
echo ================================================================================
echo.

REM Run the application
python main.py

REM Check exit code
if errorlevel 1 (
    echo.
    echo ❌ Medical Assistant exited with errors
    echo Check the error messages above for details
) else (
    echo.
    echo ✅ Medical Assistant exited normally
)

echo.
echo ================================================================================
echo 🏥 Thank you for using Medical Assistant!
echo ================================================================================
echo.

pause 