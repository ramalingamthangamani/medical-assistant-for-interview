# 🏥 Medical Assistant - Installation Guide

This guide provides multiple ways to install the Medical Assistant application on your system.

## 📋 Prerequisites

- **Python 3.8 or higher**
- **Internet connection** (for AI features)
- **Google Gemini API Key** (get from [Google AI Studio](https://makersuite.google.com/app/apikey))

## 🚀 Quick Installation Options

### Option 1: One-Click Installer (Recommended)

**Windows:**
```bash
# Run the build script
python build_installer.py

# Then run the installer
install_windows.bat
```

**macOS:**
```bash
# Run the build script
python build_installer.py

# Then run the installer
./install_macos.sh
```

**Linux:**
```bash
# Run the build script
python build_installer.py

# Then run the installer
./install_linux.sh
```

### Option 2: Python Package Installation

```bash
# Build the package
python setup_package.py

# Install the package
python install_package.py

# Or install directly
pip install .
```

### Option 3: Direct Python Execution

```bash
# Install dependencies
pip install -r requirements.txt

# Run the application
python main.py
```

## 📦 Detailed Installation Methods

### Method 1: Standalone Executable (.exe/.app)

This creates a standalone executable that doesn't require Python to be installed.

#### Building the Executable

1. **Install PyInstaller:**
   ```bash
   pip install pyinstaller
   ```

2. **Run the build script:**
   ```bash
   python build_installer.py
   ```

3. **Find your executable:**
   - **Windows:** `dist/MedicalAssistant.exe`
   - **macOS:** `dist/MedicalAssistant.app`
   - **Linux:** `dist/MedicalAssistant`

#### Installing the Executable

**Windows:**
- Double-click `MedicalAssistant.exe` to run
- Or run `install_windows.bat` to install system-wide

**macOS:**
- Drag `MedicalAssistant.app` to Applications folder
- Or run `./install_macos.sh` for automatic installation

**Linux:**
- Run `./install_linux.sh` for system-wide installation
- Or run `./dist/MedicalAssistant` directly

### Method 2: Python Package

This installs the application as a Python package that can be run from anywhere.

#### Building the Package

```bash
# Build the package
python setup_package.py
```

This creates:
- `dist/medical_assistant-1.0.0.tar.gz` (source distribution)
- `dist/medical_assistant-1.0.0-py3-none-any.whl` (wheel distribution)

#### Installing the Package

```bash
# Install from built package
pip install dist/medical_assistant-1.0.0.tar.gz

# Or install in development mode
pip install -e .
```

#### Running the Installed Package

```bash
# Run the application
medical-assistant

# Or run the GUI version
medical-assistant-gui
```

### Method 3: Development Installation

For developers who want to modify the code:

```bash
# Clone the repository
git clone <repository-url>
cd medical-assistant

# Install in development mode
pip install -e .

# Run the application
python main.py
```

## 🔧 Configuration

### Setting Up API Key

1. **Environment Variable (Recommended):**
   ```bash
   # Windows
   set GEMINI_API_KEY=your_api_key_here
   
   # macOS/Linux
   export GEMINI_API_KEY=your_api_key_here
   ```

2. **Configuration File:**
   Create `config.json` in the application directory:
   ```json
   {
     "api_key": "your_api_key_here",
     "model": "gemini-pro-vision",
     "max_tokens": 1000,
     "temperature": 0.7
   }
   ```

### Getting an API Key

1. Go to [Google AI Studio](https://makersuite.google.com/app/apikey)
2. Sign in with your Google account
3. Click "Create API Key"
4. Copy the generated key
5. Set it as described above

## 🛠️ Troubleshooting

### Common Issues

**1. "Module not found" errors:**
```bash
# Reinstall dependencies
pip install -r requirements.txt
```

**2. Audio/Speech recognition issues:**
```bash
# Install system audio dependencies
# Ubuntu/Debian:
sudo apt-get install portaudio19-dev python3-pyaudio

# macOS:
brew install portaudio

# Windows:
# PyAudio should install automatically
```

**3. GUI not working:**
```bash
# Install tkinter (usually included with Python)
# Ubuntu/Debian:
sudo apt-get install python3-tk

# macOS:
# Should be included with Python installation
```

**4. Permission errors (Linux/macOS):**
```bash
# Make scripts executable
chmod +x install_*.sh
chmod +x build_installer.py
```

### Platform-Specific Notes

**Windows:**
- Requires Visual C++ Redistributable
- May need to run as Administrator for system-wide installation
- Antivirus may flag the executable (add to exceptions)

**macOS:**
- May need to allow the app in Security & Privacy settings
- Gatekeeper may block the app (right-click → Open)
- Requires macOS 10.13 or higher

**Linux:**
- May need additional audio libraries
- Desktop integration requires proper desktop environment
- AppImage format provides better compatibility

## 📱 Running the Application

### Command Line Interface

```bash
# Basic run
medical-assistant

# With debug output
medical-assistant --debug

# With custom config
medical-assistant --config /path/to/config.json
```

### GUI Interface

The application provides a graphical user interface with:
- Voice recognition controls
- Screenshot capture tools
- Chat interface for AI interaction
- Settings and configuration panel

### Keyboard Shortcuts

- `Ctrl+Space`: Start voice recognition
- `Shift+2`: Capture multiple screenshots
- `Ctrl+Q`: Quit application

## 🔄 Updating

### Updating Executable Version

1. Download the new version
2. Replace the old executable
3. Run the installer script again

### Updating Python Package

```bash
# Update via pip
pip install --upgrade medical-assistant

# Or reinstall
pip uninstall medical-assistant
pip install .
```

## 🗑️ Uninstalling

### Removing Executable Installation

**Windows:**
```cmd
# Remove from Programs and Features
# Or manually delete from Program Files
```

**macOS:**
```bash
# Remove from Applications
rm -rf /Applications/MedicalAssistant.app
```

**Linux:**
```bash
# Remove system installation
sudo rm -rf /opt/medicalassistant
sudo rm /usr/local/bin/medical-assistant
rm ~/.local/share/applications/medical-assistant.desktop
```

### Removing Python Package

```bash
# Uninstall package
pip uninstall medical-assistant

# Remove development installation
pip uninstall -e .
```

## 📞 Support

If you encounter issues:

1. Check the troubleshooting section above
2. Review the logs in the `logs/` directory
3. Ensure your API key is valid
4. Check your internet connection
5. Verify Python version compatibility

For additional help, please refer to the main README.md file or create an issue in the project repository. 