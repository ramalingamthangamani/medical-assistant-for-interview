#!/usr/bin/env python3
"""
Setup script for creating a distributable Python package
This creates a package that can be installed via pip
"""

import os
import sys
import subprocess
import shutil
from pathlib import Path

def clean_build_dirs():
    """Clean previous build directories"""
    dirs_to_clean = ['build', 'dist', '*.egg-info']
    
    for pattern in dirs_to_clean:
        if os.path.exists(pattern):
            if os.path.isdir(pattern):
                shutil.rmtree(pattern)
            else:
                os.remove(pattern)
    
    print("✅ Cleaned previous build directories")

def build_package():
    """Build the Python package"""
    print("🔨 Building Python package...")
    
    # Build the package
    subprocess.run([
        sys.executable, 'setup.py', 'sdist', 'bdist_wheel'
    ], check=True)
    
    print("✅ Package built successfully!")

def install_package():
    """Install the package in development mode"""
    print("📦 Installing package in development mode...")
    
    subprocess.run([
        sys.executable, '-m', 'pip', 'install', '-e', '.'
    ], check=True)
    
    print("✅ Package installed successfully!")

def create_entry_point():
    """Create a proper entry point for the application"""
    entry_point_content = '''#!/usr/bin/env python3
"""
Medical Assistant - Entry Point
This is the main entry point for the installed package
"""

import sys
from pathlib import Path

# Add the src directory to the path
src_path = Path(__file__).parent / 'src'
sys.path.insert(0, str(src_path))

if __name__ == "__main__":
    from main import main
    main()
'''
    
    with open('medical_assistant_entry.py', 'w') as f:
        f.write(entry_point_content)
    
    print("✅ Created entry point script")

def update_setup_py():
    """Update setup.py with proper entry points"""
    setup_content = '''#!/usr/bin/env python3
"""
Setup script for Medical Assistant
"""

from setuptools import setup, find_packages
import os

# Read the README file
def read_readme():
    with open("README.md", "r", encoding="utf-8") as fh:
        return fh.read()

# Read requirements
def read_requirements():
    with open("requirements.txt", "r", encoding="utf-8") as fh:
        return [line.strip() for line in fh if line.strip() and not line.startswith("#")]

setup(
    name="medical-assistant",
    version="1.0.0",
    author="Medical Assistant Team",
    author_email="support@medicalassistant.com",
    description="AI-Powered Medical Education Tool with voice recognition and screenshot analysis",
    long_description=read_readme(),
    long_description_content_type="text/markdown",
    url="https://github.com/medical-assistant/medical-assistant",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Healthcare Industry",
        "Intended Audience :: Education",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Topic :: Scientific/Engineering :: Artificial Intelligence",
        "Topic :: Education",
        "Topic :: Multimedia :: Sound/Audio :: Speech",
    ],
    python_requires=">=3.8",
    install_requires=read_requirements(),
    entry_points={
        "console_scripts": [
            "medical-assistant=main:main",
        ],
        "gui_scripts": [
            "medical-assistant-gui=main:main",
        ],
    },
    include_package_data=True,
    package_data={
        "": ["*.json", "*.md", "*.txt"],
    },
    keywords="medical, ai, education, voice, speech, screenshot, healthcare",
    project_urls={
        "Bug Reports": "https://github.com/medical-assistant/medical-assistant/issues",
        "Source": "https://github.com/medical-assistant/medical-assistant",
        "Documentation": "https://github.com/medical-assistant/medical-assistant/blob/main/README.md",
    },
)
'''
    
    with open('setup.py', 'w') as f:
        f.write(setup_content)
    
    print("✅ Updated setup.py with proper configuration")

def create_installer_script():
    """Create a simple installer script"""
    installer_content = '''#!/usr/bin/env python3
"""
Simple installer for Medical Assistant
"""

import subprocess
import sys
import os

def install_package():
    """Install the Medical Assistant package"""
    print("🏥 Installing Medical Assistant...")
    
    try:
        # Install the package
        subprocess.run([
            sys.executable, '-m', 'pip', 'install', '.'
        ], check=True)
        
        print("✅ Medical Assistant installed successfully!")
        print("🚀 You can now run: medical-assistant")
        
    except subprocess.CalledProcessError as e:
        print(f"❌ Installation failed: {e}")
        return False
    
    return True

if __name__ == "__main__":
    install_package()
'''
    
    with open('install_package.py', 'w') as f:
        f.write(installer_content)
    
    print("✅ Created package installer script")

def main():
    """Main function"""
    print("🏥 Medical Assistant - Package Builder")
    print("=" * 50)
    
    # Clean previous builds
    clean_build_dirs()
    
    # Update setup.py
    update_setup_py()
    
    # Create entry point
    create_entry_point()
    
    # Create installer script
    create_installer_script()
    
    # Build package
    build_package()
    
    print("\n📦 Package Options:")
    print("1. Install in development mode:")
    print("   python install_package.py")
    print("2. Install from built package:")
    print("   pip install dist/medical_assistant-1.0.0.tar.gz")
    print("3. Build executable:")
    print("   python build_installer.py")
    
    print("\n🎉 Package building completed!")
    print("📁 Check the 'dist' folder for your package files")

if __name__ == "__main__":
    main() 