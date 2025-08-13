# Contributing to FYP Market Analysis Tool

Thank you for your interest in contributing to the FYP Market Analysis Tool! This document provides guidelines for contributing to the project.

## 🚀 Getting Started

### Prerequisites
- Python 3.9 or higher
- Node.js 14 or higher
- Docker (optional, for containerized development)
- Git

### Setting up the Development Environment

1. **Fork and Clone the Repository**
   ```bash
   git clone https://github.com/your-username/Market_Annalysis.git
   cd Market_Annalysis
   ```

2. **Backend Setup**
   ```bash
   # Create virtual environment
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   
   # Install dependencies
   pip install -r requirements.txt
   ```

3. **Frontend Setup**
   ```bash
   cd frontend
   npm install
   ```

4. **Run the Application**
   ```bash
   # Terminal 1: Start backend
   python app.py
   
   # Terminal 2: Start frontend (development mode)
   cd frontend
   npm start
   ```

## 📋 How to Contribute

### 1. Types of Contributions

We welcome the following types of contributions:

- **🐛 Bug Fixes**: Fix issues and improve stability
- **✨ New Features**: Add new functionality
- **📚 Documentation**: Improve or add documentation
- **🎨 UI/UX Improvements**: Enhance user interface and experience
- **⚡ Performance Optimizations**: Improve application performance
- **🧪 Tests**: Add or improve test coverage
- **🔧 Refactoring**: Code improvements without changing functionality

### 2. Before You Start

- Check the [Issues](https://github.com/mzrox/Market_Annalysis/issues) page for existing bugs or feature requests
- For major changes, please open an issue first to discuss what you would like to change
- Make sure your development environment is set up correctly

### 3. Making Changes

1. **Create a Branch**
   ```bash
   git checkout -b feature/your-feature-name
   # or
   git checkout -b bugfix/issue-description
   ```

2. **Make Your Changes**
   - Follow the coding standards outlined below
   - Write clear, concise commit messages
   - Add tests for new functionality
   - Update documentation as needed

3. **Test Your Changes**
   ```bash
   # Backend tests (if available)
   python -m pytest
   
   # Frontend tests (if available)
   cd frontend && npm test
   
   # Manual testing
   python app.py
   ```

4. **Commit Your Changes**
   ```bash
   git add .
   git commit -m "feat: add new market analysis algorithm"
   ```

5. **Push to Your Fork**
   ```bash
   git push origin feature/your-feature-name
   ```

6. **Create a Pull Request**
   - Go to the original repository
   - Click "New Pull Request"
   - Fill out the pull request template
   - Link any related issues

## 📝 Coding Standards

### Python (Backend)
- Follow [PEP 8](https://pep8.org/) style guidelines
- Use type hints where possible
- Write docstrings for functions and classes
- Use meaningful variable and function names
- Keep functions focused and small

Example:
```python
def analyze_market_potential(title: str, content: str) -> Dict[str, Any]:
    """
    Analyze the market potential of a project proposal.
    
    Args:
        title: The project title
        content: The proposal content
        
    Returns:
        Dictionary containing score, category, and details
    """
    # Implementation here
    pass
```

### JavaScript/React (Frontend)
- Use ES6+ features
- Follow React best practices
- Use functional components with hooks
- Use meaningful component and variable names
- Keep components focused and reusable

Example:
```jsx
const AnalysisResult = ({ score, category, details }) => {
  return (
    <div className="analysis-result">
      <h3>Analysis Result</h3>
      <p>Score: {score}</p>
      <p>Category: {category}</p>
      <p>Details: {details}</p>
    </div>
  );
};
```

### Commit Message Guidelines

Use conventional commit messages:

- `feat:` - New features
- `fix:` - Bug fixes
- `docs:` - Documentation changes
- `style:` - Code style changes (formatting, etc.)
- `refactor:` - Code refactoring
- `test:` - Adding or updating tests
- `chore:` - Maintenance tasks

Examples:
```
feat: add support for DOCX file uploads
fix: resolve PDF text extraction encoding issue
docs: update API documentation
style: format code according to PEP 8
refactor: simplify market scoring algorithm
test: add unit tests for PDF extraction
chore: update dependencies
```

## 🧪 Testing

### Backend Testing
```bash
# Run all tests
python -m pytest

# Run with coverage
python -m pytest --cov=app

# Run specific test file
python -m pytest tests/test_analysis.py
```

### Frontend Testing
```bash
cd frontend

# Run all tests
npm test

# Run tests in watch mode
npm test -- --watch

# Run tests with coverage
npm test -- --coverage
```

## 📚 Documentation

- Update the README.md if you add new features or change existing functionality
- Add docstrings to Python functions and classes
- Add comments to complex JavaScript code
- Update API documentation for any endpoint changes

## 🐛 Reporting Bugs

When reporting bugs, please include:

1. **Description**: Clear description of the bug
2. **Steps to Reproduce**: Detailed steps to reproduce the issue
3. **Expected Behavior**: What you expected to happen
4. **Actual Behavior**: What actually happened
5. **Environment**: OS, Python version, Node.js version, browser (if applicable)
6. **Screenshots**: If applicable, add screenshots to help explain the problem

## 💡 Suggesting Features

When suggesting new features:

1. **Use Case**: Describe the problem this feature would solve
2. **Proposed Solution**: Describe how you envision the feature working
3. **Alternative Solutions**: Consider other ways to solve the problem
4. **Additional Context**: Any other relevant information

## 🔍 Code Review Process

1. All submissions require review before merging
2. Reviewers will check for:
   - Code quality and standards
   - Test coverage
   - Documentation updates
   - Functionality and correctness
   - Performance implications

3. Address reviewer feedback promptly
4. Once approved, maintainers will merge the pull request

## 📞 Getting Help

If you need help or have questions:

- Check the [README.md](README.md) for basic setup and usage
- Look through existing [Issues](https://github.com/mzrox/Market_Annalysis/issues)
- Create a new issue with the "question" label
- Reach out to the maintainers

## 🙏 Recognition

Contributors will be recognized in:
- The project's README.md file
- Release notes for significant contributions
- GitHub's contributor statistics

Thank you for contributing to the FYP Market Analysis Tool! 🚀
