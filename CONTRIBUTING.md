# Contributing to ML Image Classifier

Thank you for your interest in contributing to this project! This document provides guidelines and instructions for contributing.

## 🤝 How to Contribute

### Reporting Bugs

If you find a bug, please open an issue with:
- A clear, descriptive title
- Steps to reproduce the issue
- Expected behavior
- Actual behavior
- Screenshots (if applicable)
- Your environment (OS, Python version, Node version, etc.)

### Suggesting Enhancements

Enhancement suggestions are tracked as GitHub issues. When creating an enhancement suggestion, please include:
- A clear, descriptive title
- A detailed description of the proposed enhancement
- Explain why this enhancement would be useful
- Provide examples if possible

### Pull Requests

1. **Fork the repository** and create your branch from `main`
2. **Make your changes** with clear, commented code
3. **Follow the code style** of the project
4. **Test your changes** thoroughly
5. **Update documentation** if needed
6. **Commit with clear messages** following the format below
7. **Submit a pull request**

## 📝 Commit Message Format

```
<type>: <subject>

<body>

<footer>
```

### Types:
- **feat**: A new feature
- **fix**: A bug fix
- **docs**: Documentation changes
- **style**: Code style changes (formatting, etc.)
- **refactor**: Code refactoring
- **test**: Adding or updating tests
- **chore**: Maintenance tasks

### Examples:
```
feat: add support for custom model upload

- Allow users to upload their own trained models
- Update UI to include model selection dropdown
- Add validation for model format

Closes #123
```

```
fix: correct Grad-CAM heatmap overlay transparency

The heatmap was too opaque, making it difficult to see
the original image. Adjusted alpha value from 0.6 to 0.4.
```

## 🏗️ Development Setup

### Backend

```bash
cd backend
python -m venv venv
source venv/bin/activate
pip install -r requirements.txt
pip install pytest pytest-cov  # For testing
```

### Frontend

```bash
cd frontend
npm install
```

### Running Tests

```bash
# Backend tests
cd backend
pytest

# Frontend tests (if added)
cd frontend
npm test
```

## 📋 Code Style

### Python (Backend)

- Follow [PEP 8](https://www.python.org/dev/peps/pep-0008/)
- Use type hints where appropriate
- Document functions with docstrings
- Maximum line length: 100 characters

```python
def example_function(param: str, count: int = 5) -> List[str]:
    """
    Brief description of what the function does.

    Args:
        param: Description of param
        count: Description of count

    Returns:
        Description of return value
    """
    pass
```

### JavaScript/React (Frontend)

- Use ES6+ syntax
- Use functional components with hooks
- Follow the existing component structure
- Use meaningful variable and function names
- Add comments for complex logic

```javascript
/**
 * Component description
 */
function ExampleComponent({ prop1, prop2 }) {
  // Component logic
  return (
    // JSX
  );
}
```

## 🧪 Testing Guidelines

- Write tests for new features
- Ensure all tests pass before submitting PR
- Aim for meaningful test coverage
- Test edge cases and error handling

### Backend Testing Example

```python
def test_predict_endpoint():
    """Test image prediction endpoint"""
    with open('test_image.jpg', 'rb') as f:
        response = client.post('/predict', files={'file': f})

    assert response.status_code == 200
    assert 'predictions' in response.json()
```

## 🔍 Code Review Process

1. At least one maintainer must review and approve the PR
2. All CI/CD checks must pass
3. Code must follow the style guidelines
4. Documentation must be updated if needed
5. No merge conflicts with main branch

## 📚 Additional Resources

- [FastAPI Best Practices](https://fastapi.tiangolo.com/tutorial/)
- [React Documentation](https://react.dev/)
- [TensorFlow Guide](https://www.tensorflow.org/guide)
- [Conventional Commits](https://www.conventionalcommits.org/)

## 💬 Questions?

Feel free to open an issue with the `question` label if you have any questions about contributing.

## 📜 License

By contributing, you agree that your contributions will be licensed under the same license as the project (MIT License).

---

Thank you for contributing! 🎉
