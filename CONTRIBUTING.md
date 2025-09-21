# Contributing to Dictation Studio

Thank you for your interest in contributing to Dictation Studio! This document provides guidelines and information for contributors.

## 🚀 Getting Started

### Prerequisites
- Python 3.11+
- Node.js 18+
- Git
- Ollama (for AI features)

### Development Setup

1. **Fork and clone the repository:**
   ```bash
   git clone https://github.com/your-username/dictationStudio.git
   cd dictationStudio
   ```

2. **Set up the development environment:**
   ```bash
   make setup
   ```

3. **Install pre-commit hooks (optional but recommended):**
   ```bash
   pip install pre-commit
   pre-commit install
   ```

4. **Start the development servers:**
   ```bash
   # Terminal 1: Start Ollama
   ollama serve
   ollama pull llama3.2
   
   # Terminal 2: Start the API
   make run
   
   # Terminal 3: Start the frontend
   cd apps/web
   npm run dev
   ```

## 📋 Development Guidelines

### Code Style

#### Python (Backend)
- Follow [PEP 8](https://pep8.org/) style guidelines
- Use [Black](https://black.readthedocs.io/) for code formatting
- Use [Ruff](https://docs.astral.sh/ruff/) for linting
- Maximum line length: 88 characters

#### TypeScript/JavaScript (Frontend)
- Follow [Prettier](https://prettier.io/) formatting rules
- Use [ESLint](https://eslint.org/) for linting
- Use meaningful variable and function names
- Add JSDoc comments for complex functions

### Commit Messages

We use [Conventional Commits](https://www.conventionalcommits.org/) for commit messages:

```
<type>[optional scope]: <description>

[optional body]

[optional footer(s)]
```

**Types:**
- `feat`: New feature
- `fix`: Bug fix
- `docs`: Documentation changes
- `style`: Code style changes (formatting, etc.)
- `refactor`: Code refactoring
- `test`: Adding or updating tests
- `chore`: Maintenance tasks

**Examples:**
```
feat(ai): add text summarization endpoint
fix(ui): resolve modal closing issue
docs: update README with new features
test(api): add unit tests for document routes
```

### Branch Naming

Use descriptive branch names:
- `feature/ai-summarization`
- `fix/modal-closing-bug`
- `docs/update-readme`
- `refactor/store-structure`

## 🧪 Testing

### Backend Testing
```bash
# Run all backend tests
make test-api

# Run specific test file
pytest apps/api/tests/test_documents.py

# Run with coverage
pytest --cov=apps.api apps/api/tests/
```

### Frontend Testing
```bash
# Run all frontend tests
make test-web

# Run specific test file
npm test -- components/ui/button.test.tsx

# Run with coverage
npm run test:coverage
```

### End-to-End Testing
```bash
# Run E2E tests
make test-e2e

# Run specific E2E test
npx playwright test tests/e2e/document-creation.spec.ts
```

### Test Coverage
We aim for:
- **Backend**: ≥80% coverage
- **Frontend**: ≥80% coverage
- **E2E**: Critical user flows covered

## 📝 Pull Request Process

1. **Create a feature branch** from `main`:
   ```bash
   git checkout -b feature/your-feature-name
   ```

2. **Make your changes** following the coding guidelines

3. **Add tests** for new functionality:
   - Unit tests for backend functions
   - Component tests for UI changes
   - E2E tests for user flows

4. **Run all tests** to ensure nothing is broken:
   ```bash
   make test
   ```

5. **Update documentation** if needed:
   - README.md for new features
   - API documentation for new endpoints
   - Component documentation for new UI elements

6. **Commit your changes** with conventional commit messages

7. **Push your branch** and create a pull request:
   ```bash
   git push origin feature/your-feature-name
   ```

8. **Submit the pull request** with:
   - Clear description of changes
   - Reference to any related issues
   - Screenshots for UI changes
   - Test coverage information

## 🔍 Code Review Process

### For Contributors
- Respond to review comments promptly
- Make requested changes in new commits
- Squash commits before merging if requested
- Test changes thoroughly before requesting re-review

### For Reviewers
- Review code within 48 hours when possible
- Provide constructive feedback
- Check for:
  - Code quality and style
  - Test coverage
  - Documentation updates
  - Security considerations
  - Performance implications

## 🐛 Bug Reports

When reporting bugs, please include:

1. **Environment information:**
   - OS and version
   - Python version
   - Node.js version
   - Browser (for frontend issues)

2. **Steps to reproduce:**
   - Clear, numbered steps
   - Expected vs actual behavior
   - Screenshots or videos if applicable

3. **Error messages:**
   - Full error logs
   - Browser console errors (for frontend issues)
   - API error responses

4. **Additional context:**
   - Frequency of occurrence
   - Workarounds (if any)
   - Related issues

## 💡 Feature Requests

When suggesting features:

1. **Check existing issues** to avoid duplicates
2. **Provide clear use cases** and benefits
3. **Consider implementation complexity**
4. **Propose a solution** if you have ideas
5. **Consider backwards compatibility**

## 🏗️ Architecture Guidelines

### Backend (FastAPI)
- Follow RESTful API design principles
- Use dependency injection for services
- Implement proper error handling
- Add input validation with Pydantic
- Include API documentation

### Frontend (Next.js)
- Use TypeScript for type safety
- Follow component composition patterns
- Implement proper error boundaries
- Use Zustand for state management
- Ensure accessibility compliance

### Database
- Use Alembic for migrations
- Follow naming conventions
- Add proper indexes
- Consider performance implications
- Document schema changes

## 🔒 Security Considerations

- Never commit sensitive information (API keys, passwords)
- Validate all user inputs
- Use parameterized queries
- Implement proper authentication
- Follow security best practices

## 📚 Documentation

### Code Documentation
- Add docstrings to Python functions
- Add JSDoc comments to TypeScript functions
- Document complex algorithms
- Explain business logic

### API Documentation
- Use FastAPI's automatic documentation
- Add examples for endpoints
- Document error responses
- Include authentication requirements

### User Documentation
- Update README.md for new features
- Add screenshots for UI changes
- Document configuration options
- Provide troubleshooting guides

## 🎯 Areas for Contribution

### High Priority
- [ ] E2E test coverage
- [ ] Performance optimization
- [ ] Accessibility improvements
- [ ] Mobile responsiveness

### Medium Priority
- [ ] Additional AI features
- [ ] Export functionality
- [ ] Advanced search
- [ ] User preferences

### Low Priority
- [ ] Theme customization
- [ ] Keyboard shortcuts
- [ ] Advanced analytics
- [ ] Plugin system

## 🤝 Community Guidelines

- Be respectful and inclusive
- Help others learn and grow
- Provide constructive feedback
- Follow the code of conduct
- Celebrate contributions

## 📞 Getting Help

- 💬 **Discussions**: [GitHub Discussions](https://github.com/your-username/dictationStudio/discussions)
- 🐛 **Issues**: [GitHub Issues](https://github.com/your-username/dictationStudio/issues)
- 📧 **Email**: [your-email@example.com]

## 🏆 Recognition

Contributors will be recognized in:
- CONTRIBUTORS.md file
- Release notes
- Project documentation
- Community acknowledgments

Thank you for contributing to Dictation Studio! 🎉
