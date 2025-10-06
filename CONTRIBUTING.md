# Contributing to NEXUS

First off, thank you for considering contributing to NEXUS! It's people like you that make NEXUS such a great tool.

## Table of Contents

- [Code of Conduct](#code-of-conduct)
- [Getting Started](#getting-started)
- [How Can I Contribute?](#how-can-i-contribute)
- [Development Setup](#development-setup)
- [Pull Request Process](#pull-request-process)
- [Style Guidelines](#style-guidelines)
- [Testing](#testing)
- [Documentation](#documentation)

## Code of Conduct

This project and everyone participating in it is governed by our [Code of Conduct](CODE_OF_CONDUCT.md). By participating, you are expected to uphold this code.

## Getting Started

### Prerequisites

Before you begin, ensure you have:
- Python 3.8+ with conda/miniconda
- Node.js 18+
- Ollama installed and running
- Gmail API credentials

### Fork and Clone

1. Fork the repository on GitHub
2. Clone your fork locally:
   ```bash
   git clone https://github.com/YOUR-USERNAME/NEXUS.git
   cd NEXUS
   ```
3. Add the upstream repository:
   ```bash
   git remote add upstream https://github.com/Rubin-S/NEXUS.git
   ```

## How Can I Contribute?

### Reporting Bugs

Before creating bug reports, please check existing issues to avoid duplicates. When creating a bug report, include:

- **Clear title**: Use a descriptive title
- **Description**: Detailed description of the issue
- **Steps to reproduce**: Step-by-step instructions
- **Expected behavior**: What you expected to happen
- **Actual behavior**: What actually happened
- **Screenshots**: If applicable
- **Environment**:
  - OS (Windows/Mac/Linux)
  - Python version
  - Node.js version
  - Browser (for frontend issues)

**Use the bug report template** (will be created in `.github/ISSUE_TEMPLATE/`)

### Suggesting Enhancements

Enhancement suggestions are tracked as GitHub issues. When creating an enhancement suggestion:

- **Use a clear title**: Describe the enhancement
- **Provide details**: Detailed description of the proposed feature
- **Explain the motivation**: Why this enhancement would be useful
- **Provide examples**: Mock-ups, diagrams, or code examples
- **Consider alternatives**: Other solutions you've considered

### Your First Code Contribution

Unsure where to begin? Look for issues labeled:
- `good first issue` - Simple issues perfect for newcomers
- `help wanted` - Issues where we need community help
- `documentation` - Documentation improvements

### Pull Requests

1. **Create a branch** from `main`:
   ```bash
   git checkout -b feature/your-feature-name
   ```

2. **Make your changes** following our [style guidelines](#style-guidelines)

3. **Test your changes**:
   ```bash
   # Backend tests
   cd backend
   pytest

   # Frontend tests
   cd frontend
   npm test
   ```

4. **Commit your changes**:
   ```bash
   git add .
   git commit -m "feat: add amazing feature"
   ```
   
   Follow [Conventional Commits](https://www.conventionalcommits.org/):
   - `feat:` - New feature
   - `fix:` - Bug fix
   - `docs:` - Documentation changes
   - `style:` - Code style changes (formatting, etc.)
   - `refactor:` - Code refactoring
   - `test:` - Adding or updating tests
   - `chore:` - Maintenance tasks

5. **Push to your fork**:
   ```bash
   git push origin feature/your-feature-name
   ```

6. **Open a Pull Request** on GitHub

## Development Setup

### Backend Setup

```bash
cd backend

# Create conda environment
conda create -n mail python=3.11
conda activate mail

# Install dependencies
pip install -r requirements.txt

# Copy environment template
cp ../.env.example .env

# Edit .env with your configuration
# Add your credentials.json from Google Cloud Console

# Run backend
python main_v2.py
```

### Frontend Setup

```bash
cd frontend

# Install dependencies
npm install

# Run development server
npm run dev
```

### Ollama Setup

```bash
# Start Ollama
ollama serve

# Pull required model
ollama pull llama3.1:8b
```

### Verify Setup

```bash
# From project root
python test_setup.py
```

## Pull Request Process

1. **Update documentation** if you're changing functionality
2. **Update the CHANGELOG.md** with your changes
3. **Ensure tests pass** and add new tests for new features
4. **Follow code style guidelines**
5. **Update the README.md** if needed
6. **Request review** from maintainers
7. **Address feedback** and make requested changes
8. **Squash commits** before merge (if requested)

### PR Checklist

- [ ] Code follows style guidelines
- [ ] Self-review completed
- [ ] Comments added for complex code
- [ ] Documentation updated
- [ ] Tests added/updated
- [ ] Tests passing
- [ ] No new warnings
- [ ] CHANGELOG.md updated

## Style Guidelines

### Python (Backend)

Follow [PEP 8](https://peps.python.org/pep-0008/) with these specifics:

```python
"""
Module docstring explaining the module's purpose.
"""

from typing import List, Dict, Optional
import logging

logger = logging.getLogger(__name__)


class EmailService:
    """
    Service for handling email operations.
    
    Attributes:
        gmail_service: Gmail API service instance
    """
    
    def __init__(self):
        """Initialize email service."""
        self.gmail_service = None
    
    def fetch_emails(
        self,
        max_results: int = 20,
        query: Optional[str] = None
    ) -> List[Dict]:
        """
        Fetch emails from Gmail.
        
        Args:
            max_results: Maximum number of emails to fetch
            query: Gmail search query string
            
        Returns:
            List of email dictionaries
            
        Raises:
            GmailAPIException: If API call fails
        """
        try:
            # Implementation
            logger.info(f"Fetching {max_results} emails")
            return []
        except Exception as e:
            logger.error(f"Failed to fetch emails: {e}")
            raise
```

**Key points:**
- Use type hints
- Add docstrings (Google style)
- Use descriptive variable names
- Handle exceptions properly
- Use logging instead of print statements
- Maximum line length: 100 characters

### TypeScript/React (Frontend)

Follow [Airbnb JavaScript Style Guide](https://github.com/airbnb/javascript):

```typescript
/**
 * Email list component displaying emails in a responsive grid.
 * 
 * @param emails - Array of email objects to display
 * @param onSelectEmail - Callback when email is selected
 */
interface EmailListProps {
  emails: Email[];
  onSelectEmail: (email: Email) => void;
  loading?: boolean;
}

export const EmailList: React.FC<EmailListProps> = ({
  emails,
  onSelectEmail,
  loading = false
}) => {
  // Component implementation
  
  if (loading) {
    return <LoadingSpinner />;
  }
  
  return (
    <div className="email-list">
      {emails.map(email => (
        <EmailItem
          key={email.id}
          email={email}
          onClick={() => onSelectEmail(email)}
        />
      ))}
    </div>
  );
};
```

**Key points:**
- Use TypeScript strict mode
- Add JSDoc comments for components
- Use functional components with hooks
- Proper prop types
- Meaningful component names
- Extract reusable logic into hooks

### Git Commit Messages

```
feat: add smart reply suggestions

- Implemented AI-powered reply suggestions
- Added tone selection (professional, friendly, brief)
- Integrated with Ollama service
- Added error handling and fallbacks

Closes #42
```

**Format:**
- Type: `feat`, `fix`, `docs`, `style`, `refactor`, `test`, `chore`
- Subject: Imperative mood, lowercase, no period
- Body: Explain what and why (optional)
- Footer: Issue references (optional)

## Testing

### Backend Tests

```bash
cd backend
pytest tests/

# With coverage
pytest --cov=src tests/

# Specific test file
pytest tests/test_email_service.py
```

### Frontend Tests

```bash
cd frontend
npm test

# Watch mode
npm test -- --watch

# Coverage
npm test -- --coverage
```

### Integration Tests

```bash
# Run full test suite
python test_ai_api.py
python test_setup.py
```

## Documentation

### Updating Documentation

- **Code changes**: Update inline comments and docstrings
- **API changes**: Update API documentation
- **New features**: Add to README.md and feature docs
- **Breaking changes**: Update MIGRATION_GUIDE.md
- **Configuration changes**: Update .env.example

### Documentation Structure

```
docs/
├── README.md          # Documentation index
├── INSTALLATION.md    # Setup guide
├── FEATURES.md        # Feature documentation
├── API.md             # API reference
├── DEPLOYMENT.md      # Deployment guide
└── ARCHITECTURE.md    # Technical overview
```

## Community

### Getting Help

- 💬 **Discussions**: Use GitHub Discussions for questions
- 🐛 **Issues**: Report bugs via GitHub Issues
- 📧 **Email**: (Add if applicable)
- 💬 **Discord/Slack**: (Add if you create community channels)

### Staying Updated

- ⭐ **Star** the repository to show support
- 👀 **Watch** for notifications about new releases
- 🔔 **Subscribe** to release notifications

## Recognition

Contributors will be recognized in:
- README.md contributors section
- Release notes
- Special recognition for significant contributions

## License

By contributing, you agree that your contributions will be licensed under the MIT License.

---

## Questions?

Don't hesitate to ask questions! Open an issue with the `question` label, and we'll help you out.

**Thank you for contributing to NEXUS! 🚀**
