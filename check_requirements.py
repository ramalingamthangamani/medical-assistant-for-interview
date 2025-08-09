#!/usr/bin/env python3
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
        print(f"\n❌ Missing packages: {', '.join(missing_packages)}")
        print("Please run: python setup_environment.py")
        return False
    else:
        print("\n✅ All requirements are met!")
        return True

if __name__ == "__main__":
    check_requirements()
