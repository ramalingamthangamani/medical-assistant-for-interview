#!/usr/bin/env python3
"""
Medical Assistant - AI-Powered Medical Education Tool
Setup script for package installation and dependency management
"""

from setuptools import setup, find_packages
import os

# Read the README file for long description
def read_readme():
    """Read README.md file for long description"""
    try:
        with open("README.md", "r", encoding="utf-8") as fh:
            return fh.read()
    except FileNotFoundError:
        return "AI-Powered Medical Education Tool"

# Read requirements from requirements.txt
def read_requirements():
    """Read requirements from requirements.txt file"""
    requirements = []
    try:
        with open("requirements.txt", "r", encoding="utf-8") as fh:
            for line in fh:
                line = line.strip()
                if line and not line.startswith("#"):
                    requirements.append(line)
    except FileNotFoundError:
        # Fallback requirements if file not found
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
    return requirements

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
    extras_require={
        "dev": [
            "pytest>=7.0.0",
            "black>=23.0.0",
            "flake8>=6.0.0",
            "mypy>=1.0.0",
        ],
        "test": [
            "pytest>=7.0.0",
            "pytest-cov>=4.0.0",
        ],
    },
    entry_points={
        "console_scripts": [
            "medical-assistant=main:main",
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