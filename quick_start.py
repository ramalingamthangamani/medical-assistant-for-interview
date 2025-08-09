#!/usr/bin/env python3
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
