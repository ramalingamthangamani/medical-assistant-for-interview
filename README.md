# 🏥 Medical Assistant - AI-Powered Medical Education Tool

[![Python 3.8+](https://img.shields.io/badge/python-3.8+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Code style: black](https://img.shields.io/badge/code%20style-black-000000.svg)](https://github.com/psf/black)
[![Imports: isort](https://img.shields.io/badge/%20imports-isort-%231674b1?style=flat&labelColor=ef8336)](https://pycqa.github.io/isort/)

> **Professional AI-powered medical education tool with voice recognition, screenshot analysis, and intelligent response generation.**

## 🚀 Features

- **🎤 Voice Recognition**: Press `Ctrl+Space` to start voice input
- **🔊 Audio from Other Users**: Listen to audio from video calls and transcribe questions
- **📸 Screenshot Analysis**: Press `Shift+2` to capture and analyze screenshots
- **🤖 AI-Powered Responses**: Get intelligent medical education answers
- **⚡ Real-time Processing**: Live status updates and progress indicators
- **💾 Response Caching**: Faster answers with intelligent caching
- **🎨 Modern UI**: Clean, professional interface with themes
- **🔧 Auto-Dependency Management**: Automatic installation of required libraries
- **📱 Cross-Platform**: Works on Windows, macOS, and Linux

## 📋 Requirements

- **Python 3.8 or higher**
- **Google Gemini API Key** (free tier available)
- **Microphone** (for voice recognition)
- **Internet connection** (for AI processing)

## 🛠️ Installation

### Quick Start (Recommended)

1. **Clone the repository:**
   ```bash
   git clone https://github.com/medical-assistant/medical-assistant.git
   cd medical-assistant
   ```

2. **Run the automatic installer:**
   ```bash
   python install_dependencies.py
   ```

3. **Set up your API key:**
   - Get a free API key from [Google AI Studio](https://makersuite.google.com/app/apikey)
   - Edit `config.json` and add your API key

4. **Start the application:**
   ```bash
   python main.py
   ```

### Professional Installation

#### Using pip (Recommended)
```bash
pip install -e .
```

#### Using setup.py
```bash
python setup.py install
```

#### Development Installation
```bash
# Install with development dependencies
pip install -e ".[dev,test]"

# Or use the Makefile
make install-dev
```

### Windows Users

Simply double-click `start_medical_assistant.bat` for automatic setup and launch.

## 🔧 Configuration

### API Key Setup

1. **Get your API key:**
   - Visit [Google AI Studio](https://makersuite.google.com/app/apikey)
   - Create a new API key (free tier available)

2. **Configure the application:**
   ```json
   {
       "api_key": "your_api_key_here",
       "model_name": "gemini-1.5-flash",
       "screenshot_timeout": 30,
       "speech_timeout": 10,
       "max_response_length": 500,
       "window_width": 600,
       "window_height": 500,
       "theme": "default"
   }
   ```

### Environment Variables

You can also set the API key as an environment variable:
```bash
# Windows
set GEMINI_API_KEY=your_api_key_here

# Linux/macOS
export GEMINI_API_KEY=your_api_key_here
```

## 🎯 Usage

### Basic Usage

1. **Start the application:**
   ```bash
   python main.py
   ```

2. **Voice Input:**
   - Press `Ctrl+Space` to start voice recognition
   - Speak your medical question clearly
   - Release to process

3. **Audio from Other Users (Video Calls):**
   - Click "🔊 Listen to Other User" button
   - The system will capture and transcribe audio from video calls
   - Automatically detects and transcribes questions from other participants

4. **Text Input:**
   - Type your question in the chat input field
   - Press Enter or click "Get Answer"

5. **Screenshot Analysis:**
   - Press `Shift+2` to capture a screenshot
   - The AI will analyze the image and provide insights

### Advanced Features

- **Response Caching**: Frequently asked questions are cached for faster responses
- **Real-time Status**: Live updates show current processing status
- **System Audio Capture**: Listen to and transcribe audio from video calls and other applications
- **Theme Support**: Choose from multiple UI themes
- **Export Results**: Save conversations and analysis results

## 🏗️ Development

### Project Structure

```
medical-assistant/
├── src/                    # Source code
│   ├── ai_manager.py      # AI integration
│   ├── config.py          # Configuration management
│   ├── knowledge_base.py  # Knowledge base operations
│   ├── screenshot_manager.py  # Screenshot handling
│   ├── speech_manager.py  # Speech recognition
│   ├── utils.py           # Utility functions
│   └── ui/                # User interface
│       ├── main_window.py # Main application window
│       └── themes.py      # UI themes
├── main.py                # Application entry point
├── install_dependencies.py # Dependency installer
├── requirements.txt       # Python dependencies
├── setup.py              # Package setup
├── pyproject.toml        # Modern Python project config
├── Makefile              # Development automation
└── README.md             # This file
```

### Development Setup

1. **Clone and setup:**
   ```bash
   git clone https://github.com/medical-assistant/medical-assistant.git
   cd medical-assistant
   make setup
   ```

2. **Run development tools:**
   ```bash
   # Format code
   make format
   
   # Run linting
   make lint
   
   # Run tests
   make test
   
   # Run all checks
   make check
   ```

3. **Start in development mode:**
   ```bash
   make run-dev
   ```

### Available Make Commands

```bash
make help              # Show all available commands
make install           # Install production dependencies
make install-dev       # Install development dependencies
make setup             # Complete setup with verification
make test              # Run tests
make lint              # Run linting checks
make format            # Format code
make clean             # Clean build artifacts
make build             # Build package
make run               # Run the application
make check             # Run all checks (lint + test)
```

## 🧪 Testing

### Run Tests
```bash
# Run all tests
make test

# Run with coverage
make test-coverage

# Run specific test file
pytest tests/test_ai_manager.py -v
```

### Test Coverage
```bash
# Generate coverage report
pytest --cov=src --cov-report=html
```

## 📦 Dependencies

### Core Dependencies
- **google-generativeai**: Google Gemini AI integration
- **requests**: HTTP client for API calls
- **Pillow**: Image processing
- **opencv-python**: Computer vision for screenshot analysis
- **numpy**: Numerical computing
- **pyttsx3**: Text-to-speech synthesis
- **SpeechRecognition**: Speech recognition
- **pyaudio**: Audio processing
- **keyboard**: Global keyboard hooks
- **pyautogui**: Screenshot capture
- **psutil**: System monitoring

### Development Dependencies
- **pytest**: Testing framework
- **black**: Code formatting
- **flake8**: Linting
- **mypy**: Type checking
- **pre-commit**: Git hooks

## 🔒 Security

- API keys are stored locally in `config.json`
- No data is sent to external servers except for AI processing
- All communications use HTTPS
- Regular security updates for dependencies

## 🤝 Contributing

We welcome contributions! Please see our [Contributing Guide](CONTRIBUTING.md) for details.

### Development Workflow

1. Fork the repository
2. Create a feature branch: `git checkout -b feature/amazing-feature`
3. Make your changes
4. Run tests: `make test`
5. Format code: `make format`
6. Commit your changes: `git commit -m 'Add amazing feature'`
7. Push to the branch: `git push origin feature/amazing-feature`
8. Open a Pull Request

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## 🆘 Support

### Getting Help

- **Documentation**: Check this README and inline code comments
- **Issues**: Report bugs on [GitHub Issues](https://github.com/medical-assistant/medical-assistant/issues)
- **Discussions**: Join our [GitHub Discussions](https://github.com/medical-assistant/medical-assistant/discussions)

### Common Issues

#### Audio Issues
- **Windows**: Install Microsoft Visual C++ Redistributable
- **Linux**: Install `portaudio19-dev` and `python3-pyaudio`
- **macOS**: Install `portaudio` via Homebrew

#### API Key Issues
- Ensure your API key is valid and has sufficient quota
- Check that the API key is properly set in `config.json`
- Verify internet connectivity

#### Dependency Issues
- Run `python install_dependencies.py` for automatic installation
- Use `make clean` to clear cached files
- Check Python version (3.8+ required)

## 🗺️ Roadmap

- [ ] **Multi-language Support**: Support for multiple languages
- [ ] **Advanced Analytics**: Detailed usage analytics and insights
- [ ] **Cloud Sync**: Sync settings and cache across devices
- [ ] **Mobile App**: Native mobile applications
- [ ] **API Integration**: REST API for third-party integrations
- [ ] **Plugin System**: Extensible plugin architecture

## 🙏 Acknowledgments

- **Google Gemini**: For providing the AI capabilities
- **Open Source Community**: For the excellent libraries used in this project
- **Medical Education Community**: For feedback and suggestions

---

**Made with ❤️ for medical education**

*This tool is designed to assist with medical education and should not be used as a substitute for professional medical advice.* 