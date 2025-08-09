#!/usr/bin/env python3
"""
Environment Setup Script for Medical Assistant
Creates virtual environment and installs all dependencies
"""

import os
import sys
import subprocess
import platform
import venv
from pathlib import Path

def check_python_version():
    """Check if Python version is compatible"""
    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 8):
        print("❌ Python 3.8 or higher is required")
        print(f"Current version: {version.major}.{version.minor}.{version.micro}")
        return False
    return True

def create_virtual_environment():
    """Create a virtual environment"""
    venv_path = Path("venv")
    
    if venv_path.exists():
        print("✅ Virtual environment already exists")
        return venv_path
    
    print("🔧 Creating virtual environment...")
    try:
        venv.create(venv_path, with_pip=True)
        print("✅ Virtual environment created successfully!")
        return venv_path
    except Exception as e:
        print(f"❌ Failed to create virtual environment: {e}")
        return None

def get_python_executable(venv_path):
    """Get the Python executable path for the virtual environment"""
    system = platform.system()
    
    if system == "Windows":
        return venv_path / "Scripts" / "python.exe"
    else:
        return venv_path / "bin" / "python"

def get_pip_executable(venv_path):
    """Get the pip executable path for the virtual environment"""
    system = platform.system()
    
    if system == "Windows":
        return venv_path / "Scripts" / "pip.exe"
    else:
        return venv_path / "bin" / "pip"

def upgrade_pip(venv_path):
    """Upgrade pip in the virtual environment"""
    print("📦 Upgrading pip...")
    pip_exe = get_pip_executable(venv_path)
    
    try:
        subprocess.run([
            str(pip_exe), "install", "--upgrade", "pip"
        ], check=True, capture_output=True)
        print("✅ Pip upgraded successfully!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"⚠️  Pip upgrade failed (continuing anyway): {e}")
        return True  # Continue anyway as pip might already be up to date

def install_dependencies(venv_path):
    """Install all required dependencies"""
    print("📦 Installing dependencies...")
    pip_exe = get_pip_executable(venv_path)
    
    # Install dependencies from requirements.txt
    try:
        subprocess.run([
            str(pip_exe), "install", "-r", "requirements.txt"
        ], check=True)
        print("✅ Dependencies installed successfully!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to install dependencies: {e}")
        return False

def install_build_tools(venv_path):
    """Install build tools needed for packaging"""
    print("🔨 Installing build tools...")
    pip_exe = get_pip_executable(venv_path)
    
    build_tools = [
        "pyinstaller",
        "setuptools",
        "wheel",
        "build"
    ]
    
    try:
        for tool in build_tools:
            print(f"Installing {tool}...")
            subprocess.run([
                str(pip_exe), "install", tool
            ], check=True, capture_output=True)
        
        print("✅ Build tools installed successfully!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to install build tools: {e}")
        return False

def create_activation_script(venv_path):
    """Create activation script for the virtual environment"""
    system = platform.system()
    
    if system == "Windows":
        # Create batch file for Windows
        activation_script = '''@echo off
echo 🏥 Medical Assistant - Virtual Environment
echo ================================================
echo.

REM Activate virtual environment
call venv\\Scripts\\activate.bat

REM Run the installer
echo 🚀 Starting installation...
python install.py

echo.
echo Installation completed!
pause
'''
        
        with open("run_installer.bat", "w", encoding="utf-8") as f:
            f.write(activation_script)
        
        print("✅ Created run_installer.bat")
        
    else:
        # Create shell script for macOS/Linux
        activation_script = '''#!/bin/bash
echo "🏥 Medical Assistant - Virtual Environment"
echo "================================================"
echo

# Activate virtual environment
source venv/bin/activate

# Run the installer
echo "🚀 Starting installation..."
python install.py

echo
echo "Installation completed!"
'''
        
        with open("run_installer.sh", "w", encoding="utf-8") as f:
            f.write(activation_script)
        
        # Make executable
        os.chmod("run_installer.sh", 0o755)
        print("✅ Created run_installer.sh")

def create_requirements_check():
    """Create a script to check if all requirements are met"""
    check_script = '''#!/usr/bin/env python3
"""
Check if all requirements are met for Medical Assistant
"""

import sys
import importlib

def check_requirements():
    """Check if all required packages are installed"""
    required_packages = [
        "google.generativeai",
        "requests",
        "PIL",
        "cv2",
        "numpy",
        "pyttsx3",
        "speech_recognition",
        "pyaudio",
        "keyboard",
        "pyautogui",
        "psutil"
    ]
    
    missing_packages = []
    
    for package in required_packages:
        try:
            importlib.import_module(package)
            print(f"✅ {package}")
        except ImportError:
            print(f"❌ {package} - MISSING")
            missing_packages.append(package)
    
    if missing_packages:
        print(f"\\n❌ Missing packages: {', '.join(missing_packages)}")
        print("Please run: python setup_environment.py")
        return False
    else:
        print("\\n✅ All requirements are met!")
        return True

if __name__ == "__main__":
    check_requirements()
'''
    
    with open("check_requirements.py", "w", encoding="utf-8") as f:
        f.write(check_script)
    
    print("✅ Created check_requirements.py")

def create_quick_start_script():
    """Create a quick start script"""
    quick_start = '''#!/usr/bin/env python3
"""
Quick Start Script for Medical Assistant
"""

import os
import sys
import subprocess
from pathlib import Path

def main():
    print("🏥 Medical Assistant - Quick Start")
    print("=" * 50)
    
    # Check if virtual environment exists
    venv_path = Path("venv")
    if not venv_path.exists():
        print("❌ Virtual environment not found!")
        print("Please run: python setup_environment.py")
        return
    
    # Activate virtual environment and run installer
    system = platform.system()
    
    if system == "Windows":
        print("🚀 Starting installation...")
        subprocess.run(["run_installer.bat"], shell=True)
    else:
        print("🚀 Starting installation...")
        subprocess.run(["./run_installer.sh"], shell=True)

if __name__ == "__main__":
    main()
'''
    
    with open("quick_start.py", "w", encoding="utf-8") as f:
        f.write(quick_start)
    
    print("✅ Created quick_start.py")

def main():
    """Main setup function"""
    print("🏥 Medical Assistant - Environment Setup")
    print("=" * 50)
    
    # Check Python version
    if not check_python_version():
        sys.exit(1)
    
    # Create virtual environment
    venv_path = create_virtual_environment()
    if not venv_path:
        sys.exit(1)
    
    # Upgrade pip
    if not upgrade_pip(venv_path):
        sys.exit(1)
    
    # Install dependencies
    if not install_dependencies(venv_path):
        sys.exit(1)
    
    # Install build tools
    if not install_build_tools(venv_path):
        sys.exit(1)
    
    # Create activation scripts
    create_activation_script(venv_path)
    create_requirements_check()
    create_quick_start_script()
    
    print("\n🎉 Environment setup completed successfully!")
    print("\n📋 Next steps:")
    print("1. Run the installer:")
    if platform.system() == "Windows":
        print("   Double-click: run_installer.bat")
        print("   Or run: python quick_start.py")
    else:
        print("   Run: ./run_installer.sh")
        print("   Or run: python quick_start.py")
    
    print("2. Or check requirements:")
    print("   python check_requirements.py")
    
    print("\n💡 Tips:")
    print("- The virtual environment is in the 'venv' folder")
    print("- All dependencies are installed in the virtual environment")
    print("- You can activate the environment manually:")
    if platform.system() == "Windows":
        print("  venv\\Scripts\\activate.bat")
    else:
        print("  source venv/bin/activate")

if __name__ == "__main__":
    main() 