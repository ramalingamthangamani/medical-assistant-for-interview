#!/usr/bin/env python3
"""
Universal Installer for Medical Assistant
Automatically detects platform and installs the application
"""

import os
import sys
import platform
import subprocess
import shutil
from pathlib import Path

def get_platform():
    """Get current platform information"""
    system = platform.system()
    machine = platform.machine()
    return system, machine

def check_python_version():
    """Check if Python version is compatible"""
    version = sys.version_info
    if version.major < 3 or (version.major == 3 and version.minor < 8):
        print("❌ Python 3.8 or higher is required")
        print(f"Current version: {version.major}.{version.minor}.{version.micro}")
        return False
    return True

def install_dependencies():
    """Install required dependencies"""
    print("📦 Installing dependencies...")
    
    try:
        subprocess.run([
            sys.executable, '-m', 'pip', 'install', '-r', 'requirements.txt'
        ], check=True)
        print("✅ Dependencies installed successfully!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to install dependencies: {e}")
        return False

def build_executable():
    """Build executable for current platform"""
    print("🔨 Building executable...")
    
    try:
        # Install PyInstaller if not present
        subprocess.run([
            sys.executable, '-m', 'pip', 'install', 'pyinstaller'
        ], check=True)
        
        # Build the executable
        system, machine = get_platform()
        
        if system == 'Windows':
            cmd = [
                sys.executable, '-m', 'PyInstaller',
                '--onefile', '--windowed', '--name=MedicalAssistant',
                '--add-data=src;src',
                '--add-data=config_example.json;.',
                '--add-data=README.md;.',
                '--add-data=LICENSE;.',
                '--hidden-import=PIL._tkinter_finder',
                '--hidden-import=cv2', '--hidden-import=numpy',
                '--hidden-import=pyttsx3.drivers', '--hidden-import=pyttsx3.engines',
                '--hidden-import=speech_recognition', '--hidden-import=pyaudio',
                '--hidden-import=keyboard', '--hidden-import=pyautogui',
                '--hidden-import=psutil', '--hidden-import=google.generativeai',
                '--hidden-import=requests',
                'main.py'
            ]
        else:
            cmd = [
                sys.executable, '-m', 'PyInstaller',
                '--onefile', '--windowed', '--name=MedicalAssistant',
                '--add-data=src:src',
                '--add-data=config_example.json:.',
                '--add-data=README.md:.',
                '--add-data=LICENSE:.',
                '--hidden-import=PIL._tkinter_finder',
                '--hidden-import=cv2', '--hidden-import=numpy',
                '--hidden-import=pyttsx3.drivers', '--hidden-import=pyttsx3.engines',
                '--hidden-import=speech_recognition', '--hidden-import=pyaudio',
                '--hidden-import=keyboard', '--hidden-import=pyautogui',
                '--hidden-import=psutil', '--hidden-import=google.generativeai',
                '--hidden-import=requests',
                'main.py'
            ]
        
        subprocess.run(cmd, check=True)
        print("✅ Executable built successfully!")
        return True
        
    except subprocess.CalledProcessError as e:
        print(f"❌ Failed to build executable: {e}")
        return False

def install_windows():
    """Install on Windows"""
    print("🪟 Installing on Windows...")
    
    # Try Program Files first, fall back to user directory if permission denied
    try:
        install_dir = os.path.join(os.environ.get('PROGRAMFILES', 'C:\\Program Files'), 'MedicalAssistant')
        os.makedirs(install_dir, exist_ok=True)
    except PermissionError:
        print("⚠️  Permission denied for Program Files, installing to user directory...")
        install_dir = os.path.join(os.environ.get('USERPROFILE', ''), 'MedicalAssistant')
        os.makedirs(install_dir, exist_ok=True)
    
    # Copy executable
    exe_path = os.path.join('dist', 'MedicalAssistant.exe')
    if os.path.exists(exe_path):
        shutil.copy2(exe_path, os.path.join(install_dir, 'MedicalAssistant.exe'))
        
        # Create desktop shortcut
        desktop = os.path.join(os.environ.get('USERPROFILE', ''), 'Desktop')
        shortcut_path = os.path.join(desktop, 'Medical Assistant.lnk')
        
        # Create VBS script for shortcut
        vbs_content = f'''
Set oWS = WScript.CreateObject("WScript.Shell")
sLinkFile = "{shortcut_path}"
Set oLink = oWS.CreateShortcut(sLinkFile)
oLink.TargetPath = "{os.path.join(install_dir, 'MedicalAssistant.exe')}"
oLink.WorkingDirectory = "{install_dir}"
oLink.Description = "Medical Assistant - AI-Powered Medical Education Tool"
oLink.Save
'''
        
        with open('CreateShortcut.vbs', 'w') as f:
            f.write(vbs_content)
        
        subprocess.run(['cscript', 'CreateShortcut.vbs'], check=True)
        os.remove('CreateShortcut.vbs')
        
        print(f"✅ Installed to: {install_dir}")
        print("🖥️  Desktop shortcut created")
        return True
    else:
        print("❌ Executable not found. Please build first.")
        return False

def install_macos():
    """Install on macOS"""
    print("🍎 Installing on macOS...")
    
    app_path = '/Applications/MedicalAssistant.app'
    dist_path = os.path.join('dist', 'MedicalAssistant')
    
    if os.path.exists(dist_path):
        # Remove existing installation
        if os.path.exists(app_path):
            shutil.rmtree(app_path)
        
        # Copy to Applications
        shutil.copytree(dist_path, app_path)
        
        # Set permissions
        os.chmod(os.path.join(app_path, 'Contents', 'MacOS', 'MedicalAssistant'), 0o755)
        
        print(f"✅ Installed to: {app_path}")
        print("🖥️  You can find it in Applications folder")
        return True
    else:
        print("❌ Application bundle not found. Please build first.")
        return False

def install_linux():
    """Install on Linux"""
    print("🐧 Installing on Linux...")
    
    install_dir = '/opt/medicalassistant'
    executable_path = os.path.join('dist', 'MedicalAssistant')
    
    if os.path.exists(executable_path):
        # Create installation directory
        os.makedirs(install_dir, exist_ok=True)
        
        # Copy executable
        shutil.copy2(executable_path, os.path.join(install_dir, 'MedicalAssistant'))
        os.chmod(os.path.join(install_dir, 'MedicalAssistant'), 0o755)
        
        # Create desktop entry
        desktop_entry = os.path.expanduser('~/.local/share/applications/medical-assistant.desktop')
        os.makedirs(os.path.dirname(desktop_entry), exist_ok=True)
        
        entry_content = f'''[Desktop Entry]
Version=1.0
Type=Application
Name=Medical Assistant
Comment=AI-Powered Medical Education Tool
Exec={os.path.join(install_dir, 'MedicalAssistant')}
Icon=medical-assistant
Terminal=false
Categories=Education;Science;Medical;
'''
        
        with open(desktop_entry, 'w') as f:
            f.write(entry_content)
        
        # Create symbolic link
        symlink_path = '/usr/local/bin/medical-assistant'
        if os.path.exists(symlink_path):
            os.remove(symlink_path)
        os.symlink(os.path.join(install_dir, 'MedicalAssistant'), symlink_path)
        
        print(f"✅ Installed to: {install_dir}")
        print("🖥️  Desktop entry created")
        print("💻 Command: medical-assistant")
        return True
    else:
        print("❌ Executable not found. Please build first.")
        return False

def create_config_template():
    """Create a configuration template"""
    config_template = {
        "api_key": "your_gemini_api_key_here",
        "model": "gemini-pro-vision",
        "max_tokens": 1000,
        "temperature": 0.7,
        "log_level": "INFO",
        "log_file": "logs/medical_assistant.log"
    }
    
    import json
    config_path = 'config.json'
    if not os.path.exists(config_path):
        with open(config_path, 'w') as f:
            json.dump(config_template, f, indent=2)
        print("📝 Created config.json template")
        print("⚠️  Please edit config.json with your API key")

def main():
    """Main installation function"""
    print("🏥 Medical Assistant - Universal Installer")
    print("=" * 50)
    
    # Check Python version
    if not check_python_version():
        sys.exit(1)
    
    # Get platform information
    system, machine = get_platform()
    print(f"Platform: {system} {machine}")
    print(f"Python: {sys.version}")
    
    # Install dependencies
    if not install_dependencies():
        print("❌ Failed to install dependencies")
        sys.exit(1)
    
    # Build executable
    if not build_executable():
        print("❌ Failed to build executable")
        sys.exit(1)
    
    # Install based on platform
    success = False
    if system == 'Windows':
        success = install_windows()
    elif system == 'Darwin':
        success = install_macos()
    elif system == 'Linux':
        success = install_linux()
    else:
        print(f"❌ Unsupported platform: {system}")
        sys.exit(1)
    
    if success:
        # Create configuration template
        create_config_template()
        
        print("\n🎉 Installation completed successfully!")
        print("\n📋 Next steps:")
        print("1. Edit config.json with your Gemini API key")
        print("2. Get API key from: https://makersuite.google.com/app/apikey")
        print("3. Run the application from your desktop or command line")
        
        if system == 'Windows':
            print("4. Or run: MedicalAssistant.exe")
        elif system == 'Darwin':
            print("4. Or run: open /Applications/MedicalAssistant.app")
        else:
            print("4. Or run: medical-assistant")
    else:
        print("❌ Installation failed")
        sys.exit(1)

if __name__ == "__main__":
    main() 