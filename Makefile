# =============================================================================
# Medical Assistant - Makefile
# Professional development automation and common tasks
# =============================================================================

.PHONY: help install install-dev test lint format clean build run setup

# Default target
help:
	@echo "🏥 Medical Assistant - Available Commands"
	@echo "=========================================="
	@echo "install      - Install production dependencies"
	@echo "install-dev  - Install development dependencies"
	@echo "setup        - Complete setup (install + verify)"
	@echo "test         - Run tests"
	@echo "lint         - Run linting checks"
	@echo "format       - Format code with black and isort"
	@echo "clean        - Clean build artifacts and cache"
	@echo "build        - Build package"
	@echo "run          - Run the application"
	@echo "docs         - Build documentation"
	@echo "check        - Run all checks (lint + test)"

# Installation targets
install:
	@echo "📦 Installing production dependencies..."
	python -m pip install -e .

install-dev:
	@echo "🔧 Installing development dependencies..."
	python -m pip install -e ".[dev,test]"

setup:
	@echo "🚀 Setting up Medical Assistant..."
	@echo "1. Installing dependencies..."
	$(MAKE) install-dev
	@echo "2. Running dependency verification..."
	python install_dependencies.py
	@echo "3. Running code formatting..."
	$(MAKE) format
	@echo "4. Running linting checks..."
	$(MAKE) lint
	@echo "✅ Setup complete!"

# Testing targets
test:
	@echo "🧪 Running tests..."
	python -m pytest tests/ -v --cov=src --cov-report=term-missing

test-coverage:
	@echo "📊 Running tests with coverage report..."
	python -m pytest tests/ -v --cov=src --cov-report=html --cov-report=term-missing

# Code quality targets
lint:
	@echo "🔍 Running linting checks..."
	flake8 src/ main.py install_dependencies.py
	mypy src/ main.py install_dependencies.py

format:
	@echo "🎨 Formatting code..."
	black src/ main.py install_dependencies.py
	isort src/ main.py install_dependencies.py

format-check:
	@echo "🔍 Checking code formatting..."
	black --check src/ main.py install_dependencies.py
	isort --check-only src/ main.py install_dependencies.py

# Build targets
build:
	@echo "🔨 Building package..."
	python -m build

clean:
	@echo "🧹 Cleaning build artifacts..."
	rm -rf build/
	rm -rf dist/
	rm -rf *.egg-info/
	rm -rf .pytest_cache/
	rm -rf .mypy_cache/
	rm -rf htmlcov/
	find . -type d -name "__pycache__" -exec rm -rf {} +
	find . -type f -name "*.pyc" -delete
	find . -type f -name "*.pyo" -delete
	find . -type f -name "*.pyd" -delete

# Run targets
run:
	@echo "🏥 Starting Medical Assistant..."
	python main.py

run-dev:
	@echo "🔧 Starting Medical Assistant in development mode..."
	PYTHONPATH=. python main.py

# Documentation targets
docs:
	@echo "📚 Building documentation..."
	cd docs && make html

# Combined checks
check: format-check lint test
	@echo "✅ All checks passed!"

# Development workflow
dev-setup: clean install-dev format lint test
	@echo "✅ Development environment ready!"

# Quick start
quick-start: install run
	@echo "✅ Medical Assistant started!"

# Windows-specific targets
install-win:
	@echo "🪟 Installing on Windows..."
	python -m pip install -e ".[dev,test]"
	@echo "✅ Windows installation complete!"

run-win:
	@echo "🪟 Running on Windows..."
	python main.py

# Linux/macOS-specific targets
install-unix:
	@echo "🐧 Installing on Unix-like system..."
	python -m pip install -e ".[dev,test]"
	@echo "✅ Unix installation complete!"

run-unix:
	@echo "🐧 Running on Unix-like system..."
	python main.py

# Docker targets (if needed)
docker-build:
	@echo "🐳 Building Docker image..."
	docker build -t medical-assistant .

docker-run:
	@echo "🐳 Running in Docker..."
	docker run -it --rm medical-assistant

# Performance and profiling
profile:
	@echo "📈 Running performance profiling..."
	python -m cProfile -o profile.stats main.py

analyze-profile:
	@echo "📊 Analyzing profile data..."
	python -c "import pstats; p = pstats.Stats('profile.stats'); p.sort_stats('cumulative').print_stats(20)"

# Security checks
security-check:
	@echo "🔒 Running security checks..."
	safety check
	bandit -r src/

# Dependency management
update-deps:
	@echo "🔄 Updating dependencies..."
	pip install --upgrade -r requirements.txt

freeze-deps:
	@echo "📋 Freezing current dependencies..."
	pip freeze > requirements-frozen.txt

# Backup and restore
backup-config:
	@echo "💾 Backing up configuration..."
	cp config.json config.json.backup

restore-config:
	@echo "📥 Restoring configuration..."
	cp config.json.backup config.json

# System information
sys-info:
	@echo "💻 System Information:"
	@python -c "import sys; print(f'Python: {sys.version}')"
	@python -c "import platform; print(f'Platform: {platform.platform()}')"
	@python -c "import os; print(f'OS: {os.name}')"

# Help for specific targets
help-install:
	@echo "📦 Installation Options:"
	@echo "  install      - Production dependencies only"
	@echo "  install-dev  - Development dependencies (recommended)"
	@echo "  setup        - Complete setup with verification"

help-test:
	@echo "🧪 Testing Options:"
	@echo "  test         - Run all tests"
	@echo "  test-coverage - Run tests with coverage report"

help-dev:
	@echo "🔧 Development Options:"
	@echo "  format       - Format code"
	@echo "  lint         - Check code quality"
	@echo "  check        - Run all checks"
	@echo "  clean        - Clean build artifacts" 