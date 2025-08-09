# 🤝 Contributing to Medical Assistant

Thank you for your interest in contributing to the Medical Assistant project! This document provides guidelines and information for contributors.

## 📋 Table of Contents

- [Code of Conduct](#code-of-conduct)
- [Getting Started](#getting-started)
- [Development Setup](#development-setup)
- [Contributing Guidelines](#contributing-guidelines)
- [Code Style](#code-style)
- [Testing](#testing)
- [Pull Request Process](#pull-request-process)
- [Reporting Issues](#reporting-issues)
- [Feature Requests](#feature-requests)

## 📜 Code of Conduct

This project and everyone participating in it is governed by our Code of Conduct. By participating, you are expected to uphold this code.

### Our Standards

- **Be respectful** and inclusive of all contributors
- **Be collaborative** and open to constructive feedback
- **Be professional** in all communications
- **Be helpful** to other contributors and users

## 🚀 Getting Started

### Prerequisites

- Python 3.8 or higher
- Git
- Basic knowledge of Python development

### Fork and Clone

1. **Fork the repository** on GitHub
2. **Clone your fork** locally:
   ```bash
   git clone https://github.com/YOUR_USERNAME/medical-assistant.git
   cd medical-assistant
   ```

3. **Add the upstream remote**:
   ```bash
   git remote add upstream https://github.com/medical-assistant/medical-assistant.git
   ```

## 🔧 Development Setup

### Quick Setup

```bash
# Install development dependencies
make install-dev

# Run complete setup
make setup

# Start development server
make run-dev
```

### Manual Setup

1. **Create a virtual environment**:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

2. **Install dependencies**:
   ```bash
   pip install -e ".[dev,test]"
   ```

3. **Set up pre-commit hooks**:
   ```bash
   pre-commit install
   ```

4. **Configure your API key**:
   - Copy `config_example.json` to `config.json`
   - Add your Google Gemini API key

## 📝 Contributing Guidelines

### Before You Start

1. **Check existing issues** to avoid duplicates
2. **Discuss major changes** in an issue first
3. **Keep changes focused** and atomic
4. **Follow the existing code style**

### Branch Naming

Use descriptive branch names:
- `feature/voice-recognition-improvements`
- `bugfix/api-connection-issue`
- `docs/installation-guide-update`
- `test/add-unit-tests`

### Commit Messages

Follow conventional commit format:
```
type(scope): description

[optional body]

[optional footer]
```

**Types:**
- `feat`: New feature
- `fix`: Bug fix
- `docs`: Documentation changes
- `style`: Code style changes
- `refactor`: Code refactoring
- `test`: Adding or updating tests
- `chore`: Maintenance tasks

**Examples:**
```
feat(ui): add dark theme support
fix(ai): resolve API timeout issues
docs(readme): update installation instructions
test(ai_manager): add unit tests for caching
```

## 🎨 Code Style

### Python Style Guide

We follow [PEP 8](https://www.python.org/dev/peps/pep-0008/) with some modifications:

- **Line length**: 88 characters (Black default)
- **Import sorting**: Use `isort`
- **Type hints**: Use type hints for all functions
- **Docstrings**: Use Google-style docstrings

### Code Formatting

We use automated tools for code formatting:

```bash
# Format code
make format

# Check formatting
make format-check

# Run linting
make lint
```

### Pre-commit Hooks

The project uses pre-commit hooks to ensure code quality:

```bash
# Install pre-commit hooks
pre-commit install

# Run all hooks
pre-commit run --all-files
```

## 🧪 Testing

### Running Tests

```bash
# Run all tests
make test

# Run with coverage
make test-coverage

# Run specific test file
pytest tests/test_ai_manager.py -v

# Run tests in parallel
pytest -n auto
```

### Writing Tests

- **Test coverage**: Aim for >80% coverage
- **Test organization**: Group related tests in classes
- **Test naming**: Use descriptive test names
- **Mocking**: Mock external dependencies

**Example test structure:**
```python
import pytest
from unittest.mock import Mock, patch

class TestAIManager:
    """Test cases for AIManager class."""
    
    def setup_method(self):
        """Set up test fixtures."""
        self.config = Mock()
        self.logger = Mock()
        self.ai_manager = AIManager(self.config, self.logger)
    
    def test_connection_success(self):
        """Test successful AI connection."""
        with patch('google.generativeai.configure') as mock_configure:
            result = self.ai_manager.test_connection()
            assert result is True
            mock_configure.assert_called_once()
    
    def test_connection_failure(self):
        """Test failed AI connection."""
        with patch('google.generativeai.configure', side_effect=Exception):
            result = self.ai_manager.test_connection()
            assert result is False
```

## 🔄 Pull Request Process

### Before Submitting

1. **Ensure tests pass**:
   ```bash
   make check
   ```

2. **Update documentation** if needed
3. **Add/update tests** for new features
4. **Check code coverage** doesn't decrease

### PR Guidelines

1. **Title**: Use conventional commit format
2. **Description**: Explain what and why, not how
3. **Related issues**: Link to relevant issues
4. **Screenshots**: Include for UI changes
5. **Testing**: Describe how to test your changes

### PR Template

```markdown
## Description
Brief description of changes

## Type of Change
- [ ] Bug fix
- [ ] New feature
- [ ] Documentation update
- [ ] Code refactoring
- [ ] Performance improvement

## Testing
- [ ] Unit tests pass
- [ ] Integration tests pass
- [ ] Manual testing completed

## Checklist
- [ ] Code follows style guidelines
- [ ] Self-review completed
- [ ] Documentation updated
- [ ] Tests added/updated
- [ ] No breaking changes

## Related Issues
Closes #123
```

## 🐛 Reporting Issues

### Bug Reports

Use the bug report template and include:

- **Clear description** of the problem
- **Steps to reproduce**
- **Expected vs actual behavior**
- **Environment details** (OS, Python version, etc.)
- **Screenshots/logs** if applicable

### Issue Template

```markdown
## Bug Description
Clear description of the bug

## Steps to Reproduce
1. Step 1
2. Step 2
3. Step 3

## Expected Behavior
What should happen

## Actual Behavior
What actually happens

## Environment
- OS: [e.g., Windows 10, macOS 12.0]
- Python: [e.g., 3.9.7]
- Medical Assistant: [e.g., 1.0.0]

## Additional Information
Screenshots, logs, or other relevant information
```

## 💡 Feature Requests

### Before Requesting

1. **Check existing issues** for similar requests
2. **Search documentation** for existing features
3. **Consider the scope** and impact

### Feature Request Template

```markdown
## Feature Description
Clear description of the requested feature

## Use Case
Why this feature would be useful

## Proposed Solution
How you think it should work

## Alternatives Considered
Other approaches you've considered

## Additional Context
Any other relevant information
```

## 📚 Documentation

### Contributing to Docs

- **Keep documentation up to date** with code changes
- **Use clear, concise language**
- **Include examples** where helpful
- **Follow existing style** and format

### Documentation Structure

```
docs/
├── api/              # API documentation
├── guides/           # User guides
├── development/      # Developer documentation
└── images/           # Documentation images
```

## 🏆 Recognition

Contributors will be recognized in:

- **README.md** contributors section
- **Release notes** for significant contributions
- **GitHub contributors** page

## 📞 Getting Help

### Questions and Discussion

- **GitHub Discussions**: For questions and general discussion
- **GitHub Issues**: For bugs and feature requests
- **Code Reviews**: For feedback on your contributions

### Resources

- [Python Style Guide](https://www.python.org/dev/peps/pep-0008/)
- [Conventional Commits](https://www.conventionalcommits.org/)
- [GitHub Flow](https://guides.github.com/introduction/flow/)

## 🎉 Thank You

Thank you for contributing to Medical Assistant! Your contributions help make this tool better for medical education worldwide.

---

**Remember**: Every contribution, no matter how small, makes a difference! 🚀 