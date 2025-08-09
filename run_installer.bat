@echo off
echo 🏥 Medical Assistant - Virtual Environment
echo ================================================
echo.

REM Activate virtual environment
call venv\Scripts\activate.bat

REM Run the installer
echo 🚀 Starting installation...
python install.py

echo.
echo Installation completed!
pause
