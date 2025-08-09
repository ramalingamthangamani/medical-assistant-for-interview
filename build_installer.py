#!/usr/bin/env python3
"""
Build script for creating distributable packages
Supports Windows (.exe), macOS (.app), and Linux (AppImage)
"""

import os
import sys
import subprocess
import platform
import shutil
from pathlib import Path

def check_dependencies():
    """Check if required build tools are installed"""
    required_tools = ['pyinstaller']
    missing_tools = []
    
    for tool in required_tools:
        try:
            subprocess.run([sys.executable, '-m', tool, '--version'], 
                         capture_output=True, check=True)
        except (subprocess.CalledProcessError, FileNotFoundError):
            missing_tools.append(tool)
    
    if missing_tools:
        print(f"❌ Missing required tools: {', '.join(missing_tools)}")
        print("Installing missing tools...")
        for tool in missing_tools:
            subprocess.run([sys.executable, '-m', 'pip', 'install', tool], check=True)
        print("✅ All build tools installed!")

def create_spec_file():
    """Create PyInstaller spec file for the application"""
    spec_content = '''# -*- mode: python ; coding: utf-8 -*-

block_cipher = None

a = Analysis(
    ['main.py'],
    pathex=[],
    binaries=[],
    datas=[
        ('src', 'src'),
        ('config_example.json', '.'),
        ('README.md', '.'),
        ('LICENSE', '.'),
    ],
    hiddenimports=[
        'PIL._tkinter_finder',
        'cv2',
        'numpy',
        'pyttsx3.drivers',
        'pyttsx3.engines',
        'speech_recognition',
        'pyaudio',
        'keyboard',
        'pyautogui',
        'psutil',
        'google.generativeai',
        'requests',
    ],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    win_no_prefer_redirects=False,
    win_private_assemblies=False,
    cipher=block_cipher,
    noarchive=False,
)

pyz = PYZ(a.pure, a.zipped_data, cipher=block_cipher)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.zipfiles,
    a.datas,
    [],
    name='MedicalAssistant',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    upx_exclude=[],
    runtime_tmpdir=None,
    console=False,
    disable_windowed_traceback=False,
    argv_emulation=False,
    target_arch=None,
    codesign_identity=None,
    entitlements_file=None,
    icon='assets/icon.ico' if os.path.exists('assets/icon.ico') else None,
)

# For macOS, create .app bundle
if platform.system() == 'Darwin':
    app = BUNDLE(
        exe,
        name='MedicalAssistant.app',
        icon='assets/icon.icns' if os.path.exists('assets/icon.icns') else None,
        bundle_identifier='com.medicalassistant.app',
        info_plist={
            'CFBundleName': 'Medical Assistant',
            'CFBundleDisplayName': 'Medical Assistant',
            'CFBundleIdentifier': 'com.medicalassistant.app',
            'CFBundleVersion': '1.0.0',
            'CFBundleShortVersionString': '1.0.0',
            'NSHighResolutionCapable': True,
            'LSMinimumSystemVersion': '10.13.0',
        },
    )
'''
    
    with open('MedicalAssistant.spec', 'w') as f:
        f.write(spec_content)
    
    print("✅ Created PyInstaller spec file")

def create_assets_directory():
    """Create assets directory with placeholder icons"""
    assets_dir = Path('assets')
    assets_dir.mkdir(exist_ok=True)
    
    # Create placeholder icon files if they don't exist
    icon_files = {
        'icon.ico': b'\x00\x00\x01\x00\x01\x00\x10\x10\x00\x00\x01\x00\x20\x00\x68\x04\x00\x00\x16\x00\x00\x00',
        'icon.icns': b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00',
    }
    
    for filename, content in icon_files.items():
        icon_path = assets_dir / filename
        if not icon_path.exists():
            with open(icon_path, 'wb') as f:
                f.write(content)
            print(f"✅ Created placeholder {filename}")

def build_windows():
    """Build Windows executable"""
    print("🔨 Building Windows executable...")
    
    # Clean previous builds
    if os.path.exists('dist'):
        shutil.rmtree('dist')
    if os.path.exists('build'):
        shutil.rmtree('build')
    
    # Build with PyInstaller
    subprocess.run([
        sys.executable, '-m', 'PyInstaller',
        '--onefile',
        '--windowed',
        '--name=MedicalAssistant',
        '--add-data=src;src',
        '--add-data=config_example.json;.',
        '--add-data=README.md;.',
        '--add-data=LICENSE;.',
        '--hidden-import=PIL._tkinter_finder',
        '--hidden-import=cv2',
        '--hidden-import=numpy',
        '--hidden-import=pyttsx3.drivers',
        '--hidden-import=pyttsx3.engines',
        '--hidden-import=speech_recognition',
        '--hidden-import=pyaudio',
        '--hidden-import=keyboard',
        '--hidden-import=pyautogui',
        '--hidden-import=psutil',
        '--hidden-import=google.generativeai',
        '--hidden-import=requests',
        'main.py'
    ], check=True)
    
    print("✅ Windows executable built successfully!")
    print(f"📁 Executable location: {os.path.abspath('dist/MedicalAssistant.exe')}")

def build_macos():
    """Build macOS application bundle"""
    print("🔨 Building macOS application...")
    
    # Clean previous builds
    if os.path.exists('dist'):
        shutil.rmtree('dist')
    if os.path.exists('build'):
        shutil.rmtree('build')
    
    # Build with PyInstaller
    subprocess.run([
        sys.executable, '-m', 'PyInstaller',
        '--onefile',
        '--windowed',
        '--name=MedicalAssistant',
        '--add-data=src:src',
        '--add-data=config_example.json:.',
        '--add-data=README.md:.',
        '--add-data=LICENSE:.',
        '--hidden-import=PIL._tkinter_finder',
        '--hidden-import=cv2',
        '--hidden-import=numpy',
        '--hidden-import=pyttsx3.drivers',
        '--hidden-import=pyttsx3.engines',
        '--hidden-import=speech_recognition',
        '--hidden-import=pyaudio',
        '--hidden-import=keyboard',
        '--hidden-import=pyautogui',
        '--hidden-import=psutil',
        '--hidden-import=google.generativeai',
        '--hidden-import=requests',
        'main.py'
    ], check=True)
    
    print("✅ macOS application built successfully!")
    print(f"📁 Application location: {os.path.abspath('dist/MedicalAssistant')}")

def build_linux():
    """Build Linux AppImage"""
    print("🔨 Building Linux AppImage...")
    
    # Clean previous builds
    if os.path.exists('dist'):
        shutil.rmtree('dist')
    if os.path.exists('build'):
        shutil.rmtree('build')
    
    # Build with PyInstaller
    subprocess.run([
        sys.executable, '-m', 'PyInstaller',
        '--onefile',
        '--windowed',
        '--name=MedicalAssistant',
        '--add-data=src:src',
        '--add-data=config_example.json:.',
        '--add-data=README.md:.',
        '--add-data=LICENSE:.',
        '--hidden-import=PIL._tkinter_finder',
        '--hidden-import=cv2',
        '--hidden-import=numpy',
        '--hidden-import=pyttsx3.drivers',
        '--hidden-import=pyttsx3.engines',
        '--hidden-import=speech_recognition',
        '--hidden-import=pyaudio',
        '--hidden-import=keyboard',
        '--hidden-import=pyautogui',
        '--hidden-import=psutil',
        '--hidden-import=google.generativeai',
        '--hidden-import=requests',
        'main.py'
    ], check=True)
    
    print("✅ Linux executable built successfully!")
    print(f"📁 Executable location: {os.path.abspath('dist/MedicalAssistant')}")

def create_installer_scripts():
    """Create installer scripts for different platforms"""
    
    # Windows installer script
    windows_installer = '''@echo off
echo Installing Medical Assistant...
echo.

REM Create installation directory
set INSTALL_DIR=%PROGRAMFILES%\\MedicalAssistant
if not exist "%INSTALL_DIR%" mkdir "%INSTALL_DIR%"

REM Copy executable
copy "dist\\MedicalAssistant.exe" "%INSTALL_DIR%\\MedicalAssistant.exe"

REM Create desktop shortcut
set DESKTOP=%USERPROFILE%\\Desktop
echo Set oWS = WScript.CreateObject("WScript.Shell") > CreateShortcut.vbs
echo sLinkFile = "%DESKTOP%\\Medical Assistant.lnk" >> CreateShortcut.vbs
echo Set oLink = oWS.CreateShortcut(sLinkFile) >> CreateShortcut.vbs
echo oLink.TargetPath = "%INSTALL_DIR%\\MedicalAssistant.exe" >> CreateShortcut.vbs
echo oLink.WorkingDirectory = "%INSTALL_DIR%" >> CreateShortcut.vbs
echo oLink.Description = "Medical Assistant - AI-Powered Medical Education Tool" >> CreateShortcut.vbs
echo oLink.Save >> CreateShortcut.vbs
cscript CreateShortcut.vbs
del CreateShortcut.vbs

REM Add to PATH
setx PATH "%PATH%;%INSTALL_DIR%"

echo.
echo ✅ Medical Assistant installed successfully!
echo 📍 Location: %INSTALL_DIR%
echo 🖥️  Desktop shortcut created
echo.
pause
'''
    
    with open('install_windows.bat', 'w') as f:
        f.write(windows_installer)
    
    # macOS installer script
    macos_installer = '''#!/bin/bash
echo "Installing Medical Assistant..."
echo

# Create Applications directory if it doesn't exist
APP_DIR="/Applications/MedicalAssistant.app"
if [ -d "$APP_DIR" ]; then
    echo "Removing existing installation..."
    rm -rf "$APP_DIR"
fi

# Copy application bundle
cp -R "dist/MedicalAssistant" "$APP_DIR"

# Set permissions
chmod +x "$APP_DIR/Contents/MacOS/MedicalAssistant"

echo
echo "✅ Medical Assistant installed successfully!"
echo "📍 Location: $APP_DIR"
echo "🖥️  You can now find it in Applications folder"
echo
'''
    
    with open('install_macos.sh', 'w') as f:
        f.write(macos_installer)
    
    # Make macOS installer executable
    os.chmod('install_macos.sh', 0o755)
    
    # Linux installer script
    linux_installer = '''#!/bin/bash
echo "Installing Medical Assistant..."
echo

# Create installation directory
INSTALL_DIR="/opt/medicalassistant"
if [ ! -d "$INSTALL_DIR" ]; then
    sudo mkdir -p "$INSTALL_DIR"
fi

# Copy executable
sudo cp "dist/MedicalAssistant" "$INSTALL_DIR/MedicalAssistant"

# Set permissions
sudo chmod +x "$INSTALL_DIR/MedicalAssistant"

# Create desktop entry
DESKTOP_ENTRY="$HOME/.local/share/applications/medical-assistant.desktop"
mkdir -p "$(dirname "$DESKTOP_ENTRY")"

cat > "$DESKTOP_ENTRY" << EOF
[Desktop Entry]
Version=1.0
Type=Application
Name=Medical Assistant
Comment=AI-Powered Medical Education Tool
Exec=$INSTALL_DIR/MedicalAssistant
Icon=medical-assistant
Terminal=false
Categories=Education;Science;Medical;
EOF

# Create symbolic link for command line access
sudo ln -sf "$INSTALL_DIR/MedicalAssistant" /usr/local/bin/medical-assistant

echo
echo "✅ Medical Assistant installed successfully!"
echo "📍 Location: $INSTALL_DIR"
echo "🖥️  Desktop entry created"
echo "💻 Command: medical-assistant"
echo
'''
    
    with open('install_linux.sh', 'w') as f:
        f.write(linux_installer)
    
    # Make Linux installer executable
    os.chmod('install_linux.sh', 0o755)
    
    print("✅ Created installer scripts for all platforms")

def main():
    """Main build function"""
    print("🏥 Medical Assistant - Build System")
    print("=" * 50)
    
    # Check dependencies
    check_dependencies()
    
    # Create assets directory
    create_assets_directory()
    
    # Create spec file
    create_spec_file()
    
    # Create installer scripts
    create_installer_scripts()
    
    # Build for current platform
    current_platform = platform.system()
    
    if current_platform == 'Windows':
        build_windows()
        print("\n📦 To install on Windows:")
        print("   Run: install_windows.bat")
        
    elif current_platform == 'Darwin':
        build_macos()
        print("\n📦 To install on macOS:")
        print("   Run: ./install_macos.sh")
        
    elif current_platform == 'Linux':
        build_linux()
        print("\n📦 To install on Linux:")
        print("   Run: ./install_linux.sh")
        
    else:
        print(f"❌ Unsupported platform: {current_platform}")
        return
    
    print("\n🎉 Build completed successfully!")
    print("📁 Check the 'dist' folder for your executable")

if __name__ == "__main__":
    main() 