#!/usr/bin/env python3
"""
Medical Assistant - Dependency Installation Script
Automatically installs all required dependencies for the Medical Assistant application
"""

import subprocess
import sys
import os
import platform
from pathlib import Path
import importlib.util

def check_python_version():
    """Check if Python version meets minimum requirements"""
    if sys.version_info < (3, 8):
        print("❌ Error: Python 3.8 or higher is required")
        print(f"Current version: {sys.version}")
        sys.exit(1)
    print(f"✅ Python version: {sys.version.split()[0]}")

def check_pip():
    """Check if pip is available"""
    try:
        import pip
        print("✅ pip is available")
        return True
    except ImportError:
        print("❌ Error: pip is not available")
        print("Please install pip first: https://pip.pypa.io/en/stable/installation/")
        return False

def install_package(package_name, upgrade=False):
    """Install a single package using pip"""
    try:
        cmd = [sys.executable, "-m", "pip", "install"]
        if upgrade:
            cmd.append("--upgrade")
        cmd.append(package_name)
        
        result = subprocess.run(cmd, capture_output=True, text=True, check=True)
        print(f"✅ Installed: {package_name}")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to install {package_name}: {e.stderr}")
        return False

def install_requirements():
    """Install all requirements from requirements.txt"""
    print("\n📦 Installing dependencies from requirements.txt...")
    
    try:
        # Install requirements file
        cmd = [sys.executable, "-m", "pip", "install", "-r", "requirements.txt"]
        result = subprocess.run(cmd, capture_output=True, text=True, check=True)
        print("✅ All dependencies installed successfully")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to install requirements: {e.stderr}")
        print("Attempting to install packages individually...")
        
        # Fallback: install packages individually
        requirements = [
            "google-generativeai>=0.3.0",
            "requests>=2.31.0",
            "Pillow>=10.0.0",
            "opencv-python>=4.8.0",
            "numpy>=1.24.0",
            "pyttsx3>=2.90",
            "SpeechRecognition>=3.10.0",
            "pyaudio>=0.2.11",
            "keyboard>=0.13.5",
            "pyautogui>=0.9.54",
            "psutil>=5.9.0"
        ]
        
        success_count = 0
        for req in requirements:
            if install_package(req):
                success_count += 1
        
        print(f"\n📊 Installation Summary: {success_count}/{len(requirements)} packages installed")
        return success_count == len(requirements)

def install_system_dependencies():
    """Install system-specific dependencies"""
    system = platform.system().lower()
    
    if system == "windows":
        print("\n🪟 Windows-specific setup...")
        # Windows-specific dependencies are usually handled by pip
        pass
    elif system == "linux":
        print("\n🐧 Linux-specific setup...")
        # Install system packages for audio support
        try:
            subprocess.run(["sudo", "apt-get", "update"], check=True)
            subprocess.run(["sudo", "apt-get", "install", "-y", "portaudio19-dev", "python3-pyaudio"], check=True)
            print("✅ Linux audio dependencies installed")
        except subprocess.CalledProcessError:
            print("⚠️  Warning: Could not install Linux audio dependencies")
            print("You may need to install portaudio19-dev manually")
    elif system == "darwin":
        print("\n🍎 macOS-specific setup...")
        # macOS-specific dependencies
        try:
            subprocess.run(["brew", "install", "portaudio"], check=True)
            print("✅ macOS audio dependencies installed")
        except subprocess.CalledProcessError:
            print("⚠️  Warning: Could not install macOS audio dependencies")
            print("You may need to install portaudio manually using Homebrew")

def verify_installation():
    """Verify that all critical packages are installed"""
    print("\n🔍 Verifying installation...")
    
    critical_packages = [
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
    
    for package in critical_packages:
        try:
            importlib.import_module(package)
            print(f"✅ {package}")
        except ImportError:
            print(f"❌ {package} - MISSING")
            missing_packages.append(package)
    
    if missing_packages:
        print(f"\n⚠️  Warning: {len(missing_packages)} packages are missing:")
        for pkg in missing_packages:
            print(f"   - {pkg}")
        return False
    
    print("\n✅ All critical packages are installed and working!")
    return True

def create_venv():
    """Create a virtual environment if not already in one"""
    if hasattr(sys, 'real_prefix') or (hasattr(sys, 'base_prefix') and sys.base_prefix != sys.prefix):
        print("✅ Virtual environment detected")
        return True
    
    print("\n🔧 Creating virtual environment...")
    try:
        subprocess.run([sys.executable, "-m", "venv", "venv"], check=True)
        print("✅ Virtual environment created")
        print("\n📋 To activate the virtual environment:")
        if platform.system().lower() == "windows":
            print("   venv\\Scripts\\activate")
        else:
            print("   source venv/bin/activate")
        return True
    except subprocess.CalledProcessError:
        print("❌ Failed to create virtual environment")
        return False

def main():
    """Main installation function"""
    print("=" * 60)
    print("🏥 Medical Assistant - Dependency Installer")
    print("=" * 60)
    
    # Check Python version
    check_python_version()
    
    # Check pip
    if not check_pip():
        sys.exit(1)
    
    # Create virtual environment (optional)
    create_venv_option = input("\n🤔 Would you like to create a virtual environment? (y/n): ").lower()
    if create_venv_option == 'y':
        create_venv()
    
    # Install system dependencies
    install_system_dependencies()
    
    # Install Python packages
    if install_requirements():
        print("\n✅ Dependencies installed successfully!")
    else:
        print("\n❌ Some dependencies failed to install")
        print("Please check the error messages above and try again")
        sys.exit(1)
    
    # Verify installation
    if verify_installation():
        print("\n🎉 Installation completed successfully!")
        print("\n📋 Next steps:")
        print("1. Set your GEMINI_API_KEY environment variable")
        print("2. Run: python main.py")
        print("\n📖 For more information, see README.md")
    else:
        print("\n⚠️  Installation completed with warnings")
        print("Some packages may need manual installation")
    
    print("\n" + "=" * 60)

if __name__ == "__main__":
    main() 