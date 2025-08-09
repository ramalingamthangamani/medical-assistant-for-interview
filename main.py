#!/usr/bin/env python3
"""
Medical Assistant - AI-Powered Medical Education Tool
Main application entry point with automatic dependency management
"""

import sys
import os
import subprocess
import importlib.util
from pathlib import Path

# Add src directory to Python path
src_path = Path(__file__).parent / 'src'
sys.path.insert(0, str(src_path))

def check_and_install_dependencies():
    """Check and install missing dependencies automatically"""
    print("🔍 Checking dependencies...")
    
    required_packages = {
        "google.generativeai": "google-generativeai",
        "requests": "requests",
        "PIL": "Pillow",
        "cv2": "opencv-python",
        "numpy": "numpy",
        "pyttsx3": "pyttsx3",
        "speech_recognition": "SpeechRecognition",
        "pyaudio": "pyaudio",
        "keyboard": "keyboard",
        "pyautogui": "pyautogui",
        "psutil": "psutil",
        "elevenlabs": "elevenlabs",
        "websockets": "websockets"
    }
    
    missing_packages = []
    
    for module_name, package_name in required_packages.items():
        try:
            importlib.import_module(module_name)
            print(f" {module_name}")
        except ImportError:
            print(f" {module_name} - MISSING")
            missing_packages.append(package_name)
    
    if missing_packages:
        print(f"\n Installing {len(missing_packages)} missing packages...")
        try:
            for package in missing_packages:
                print(f"Installing {package}...")
                subprocess.check_call([
                    sys.executable, "-m", "pip", "install", package
                ])
            print(" All dependencies installed successfully!")
            return True
        except subprocess.CalledProcessError as e:
            print(f" Failed to install dependencies: {e}")
            print("Please run: python install_dependencies.py")
            return False
    
    print("All dependencies are available!")
    return True

def main():
    """Main application entry point"""
    try:
        print("🏥 AI-Powered Medical Education Tool")
        print("=" * 60)
        
        # Check and install dependencies
        if not check_and_install_dependencies():
            sys.exit(1)
        
        # Import modules after dependency check
        from src.config import AppConfig
        from src.ui.main_window import MedicalAssistantUI
        from src.utils import setup_logger, validate_api_key, get_app_version, get_system_info
        
        print(f"Version: {get_app_version()}")
        print("=" * 60)
        
        # Load configuration
        print("Loading configuration...")
        config = AppConfig.load()
        
        # Validate API key
        if not validate_api_key(config.api_key):
            print("❌ Error: Invalid API key. Please check your configuration.")
            print("Set GEMINI_API_KEY environment variable or create config.json file.")
            sys.exit(1)
        
        # Setup logging
        print("Setting up logging...")
        logger = setup_logger(config)
        logger.info("AI-Powered Medical Education Tool starting...")
        logger.info(f"Version: {get_app_version()}")
        
        # Log system information
        system_info = get_system_info()
        logger.info(f"System: {system_info['platform']} {system_info['platform_version']}")
        logger.info(f"Python: {system_info['python_version']}")
        
        # Test AI connection
        print("Testing AI connection...")
        from src.ai_manager import AIManager
        ai_manager = AIManager(config, logger)
        
        if not ai_manager.test_connection():
            print("❌ Error: Failed to connect to AI service. Please check your API key and internet connection.")
            logger.error("AI connection test failed")
            sys.exit(1)
        
        print("✅ AI connection successful")
        logger.info("AI connection test passed")
        
        # Test ElevenLabs connection if configured
        if config.elevenlabs_api_key:
            print("Testing ElevenLabs connection...")
            try:
                from src.elevenlabs_manager import ElevenLabsManager
                elevenlabs_manager = ElevenLabsManager(config, logger)
                if elevenlabs_manager.test_connection():
                    print("✅ ElevenLabs connection successful")
                    logger.info("ElevenLabs connection test passed")
                else:
                    print("⚠️ ElevenLabs connection failed - will use fallback speech recognition")
                    logger.warning("ElevenLabs connection failed")
            except Exception as e:
                print(f"⚠️ ElevenLabs setup failed: {e} - will use fallback speech recognition")
                logger.warning(f"ElevenLabs setup failed: {e}")
        else:
            print("ℹ️ ElevenLabs not configured - using standard speech recognition")
            logger.info("ElevenLabs not configured")
        
        # Create and run UI
        print("Starting user interface...")
        ui = MedicalAssistantUI(config, logger)
        
        print("✅ AI-Powered Medical Education Tool is ready!")
        print("=" * 60)
        print("🚀 Quick Start:")
        print("  • Press Ctrl+Space to start voice recognition")
        print("  • Click 'Listen to Other User' to capture audio from video calls")
        print("  • Type questions in the chat input field")
        print("  • Press Shift+2 to capture multiple screenshots")
        print("  • Select screenshots in list or use all captured")
        print("  • Click 'Get Answer' button to process with AI")
        print("  • Live status updates show current activity")
        print("  • AI analyzes multiple images together for comprehensive answers")
        print("=" * 60)
        print("⚡ Performance Features:")
        print("  • Response caching for faster answers")
        print("  • Optimized AI prompts for efficiency")
        print("  • Real-time status updates")
        print("  • Background processing with progress indicators")
        if config.elevenlabs_api_key:
            print("  • ElevenLabs integration for faster voice-to-text")
        print("=" * 60)
        
        ui.run()
        
    except ValueError as e:
        print(f"❌ Configuration error: {e}")
        print("\n📋 Setup Instructions:")
        print("1. Set GEMINI_API_KEY environment variable:")
        print("   set GEMINI_API_KEY=your_api_key_here")
        print("2. Or create config.json file with your API key")
        print("3. Get API key from: https://makersuite.google.com/app/apikey")
        sys.exit(1)
        
    except KeyboardInterrupt:
        print("\n🛑 AI-Powered Medical Education Tool stopped by user")
        sys.exit(0)
        
    except Exception as e:
        print(f"💥 Fatal error: {e}")
        if 'logger' in locals():
            logger.critical(f"Fatal error: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main() 