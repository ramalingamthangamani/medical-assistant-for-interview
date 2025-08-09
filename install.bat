@echo off
echo 🏥 Medical Assistant - Installer
echo ================================================
echo.

REM Check if virtual environment exists
if not exist "venv" (
    echo ❌ Virtual environment not found!
    echo Please run: python setup_environment.py
    echo.
    pause
    exit /b 1
)

echo ✅ Virtual environment found
echo.

REM Activate virtual environment and run installer
echo 🚀 Starting installation...
call venv\Scripts\activate.bat
python install.py

echo.
echo Installation completed!
pause 