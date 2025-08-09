# 🚀 Quick Installation Guide

## 📋 Prerequisites

- **Python 3.8 or higher**
- **Internet connection** (for AI features)
- **Google Gemini API Key** (get from [Google AI Studio](https://makersuite.google.com/app/apikey))

## 🎯 One-Click Installation (Recommended)

### Windows Users
1. **Double-click `setup.bat`** (creates virtual environment and installs)
2. Or run: `python setup_environment.py` then `run_installer.bat`

### macOS/Linux Users
1. Open terminal in this directory
2. Run: `python setup_environment.py`
3. Then run: `./run_installer.sh`

## 🔧 Manual Installation Options

### Option 1: Build Executable (.exe/.app)
```bash
# Build for your platform
python build_installer.py

# Then install:
# Windows: install_windows.bat
# macOS: ./install_macos.sh  
# Linux: ./install_linux.sh
```

### Option 2: Python Package
```bash
# Build package
python setup_package.py

# Install package
python install_package.py
```

### Option 3: Direct Python Run
```bash
# Install dependencies
pip install -r requirements.txt

# Run application
python main.py
```

## ⚙️ Configuration

After installation, edit `config.json` with your API key:

```json
{
  "api_key": "your_gemini_api_key_here",
  "model": "gemini-pro-vision",
  "max_tokens": 1000,
  "temperature": 0.7
}
```

## 🎉 Running the Application

- **Windows**: Double-click desktop shortcut or run `MedicalAssistant.exe`
- **macOS**: Open from Applications folder or run `open /Applications/MedicalAssistant.app`
- **Linux**: Run `medical-assistant` command or find in applications menu
- **Python**: Run `medical-assistant` or `python main.py`

## 🆘 Need Help?

See `INSTALLATION_GUIDE.md` for detailed instructions and troubleshooting. 