# Contribution Guidelines

## Getting Started

1. Fork the repository
2. Clone your fork locally
3. Create a feature branch: `git checkout -b feature/amazing-feature`
4. Make your changes
5. Commit with descriptive messages: `git commit -m 'Add amazing feature'`
6. Push to branch: `git push origin feature/amazing-feature`
7. Submit a Pull Request

## Code Standards

### Python (FastAPI Services)
- Follow PEP 8
- Use type hints
- Write docstrings for functions
- Keep functions small and focused
- Use async/await for I/O operations

Example:
```python
async def get_products(skip: int = 0, limit: int = 10) -> List[Product]:
    """
    Retrieve products with pagination.
    
    Args:
        skip: Number of products to skip
        limit: Number of products to return
    
    Returns:
        List of Product objects
    """
    return await db.query(Product).offset(skip).limit(limit).all()
```

### TypeScript/JavaScript (Node.js Services)
- Use semicolons
- Use const/let (no var)
- Use arrow functions
- Write JSDoc comments
- Use meaningful variable names

Example:
```typescript
/**
 * Register a new user
 * @param {string} email - User email
 * @param {string} password - User password
 * @returns {Object} User object with token
 */
const registerUser = async (email: string, password: string) => {
  // Implementation
};
```

### Angular/TypeScript (Frontend)
- Use strict mode
- Implement OnDestroy for cleanup
- Use reactive forms
- Keep components focused
- Use services for business logic

Example:
```typescript
export class ProductComponent implements OnInit, OnDestroy {
  products$: Observable<Product[]>;
  private destroy$ = new Subject<void>();

  constructor(private productService: ProductService) {}

  ngOnInit() {
    this.products$ = this.productService.getProducts();
  }

  ngOnDestroy() {
    this.destroy$.next();
    this.destroy$.complete();
  }
}
```

### Docker
- Use .dockerignore files
- Minimize layers
- Use multi-stage builds
- Set health checks
- Document exposed ports

## Commit Message Format

```
<type>(<scope>): <subject>

<body>

<footer>
```

**Type:**
- feat: A new feature
- fix: A bug fix
- docs: Documentation only
- style: Changes that don't affect code meaning
- refactor: Code change that doesn't fix bug or add feature
- perf: Code change that improves performance
- test: Adding missing tests
- chore: Changes to build process or dependencies

**Example:**
```
feat(product-service): add product search endpoint

Implement full-text search for products using PostgreSQL
query operators. This allows users to search by title or
description.

Closes #123
```

## Testing

### Unit Tests
```bash
# FastAPI
pytest backend/product-service/ -v

# Node.js
npm test

# Angular
ng test
```

### Integration Tests
```bash
# Test API endpoints
pytest backend/product-service/tests/integration/ -v

# Test service communication
npm run test:integration
```

### End-to-End Tests
```bash
# Test complete flows
npm run test:e2e

# Test with docker-compose
docker-compose -f docker-compose.test.yml up
```

## Documentation

### README Updates
- Document new features
- Include usage examples
- Update architecture if changed
- Add to table of contents

### API Documentation
- Update API.md with new endpoints
- Include request/response examples
- Document error responses
- Add query parameters

### Inline Comments
- Explain "why", not "what"
- Comment complex logic
- Keep comments up-to-date
- Use clear language

## Pull Request Process

1. **Title**: Descriptive, follows conventional commits
2. **Description**: 
   - What changes were made
   - Why the changes were needed
   - Any breaking changes
   - Related issues/PRs
3. **Screenshots**: For UI changes
4. **Checklist**:
   - [ ] Code follows style guidelines
   - [ ] Self-review completed
   - [ ] Comments added for complex logic
   - [ ] Documentation updated
   - [ ] No new warnings generated
   - [ ] Tests added/updated
   - [ ] All tests passing

## Code Review

**Reviewers will check:**
- Code quality and standards
- Functionality and correctness
- Performance implications
- Security issues
- Test coverage
- Documentation completeness

**Comments:**
- Be respectful and constructive
- Ask questions for clarification
- Suggest improvements
- Acknowledge good solutions

## Issue Reporting

When reporting issues, include:
- **Title**: Clear and descriptive
- **Description**: What you expected vs. what happened
- **Steps to reproduce**: Exact steps to reproduce
- **Environment**: OS, Docker version, browser, etc.
- **Logs**: Relevant error messages
- **Screenshots**: Visual issues
- **Additional context**: Any other relevant information

Template:
```markdown
## Description
Brief description of the issue

## Expected Behavior
What should happen

## Actual Behavior
What actually happens

## Steps to Reproduce
1. ...
2. ...
3. ...

## Environment
- OS: [e.g. Windows 10]
- Docker: [version]
- Browser: [if applicable]

## Logs
```
Error logs here
```

## Additional Context
Any other context
```

## Feature Requests

Include:
- Clear use case
- Expected behavior
- Implementation suggestions (optional)
- Examples from other projects (optional)

Template:
```markdown
## Problem
Description of the problem

## Proposed Solution
How it should be solved

## Alternative Solutions
Other possible approaches

## Additional Context
Links, screenshots, etc.
```

## Release Process

1. **Version Bump**: Update version in package.json, setup.py, etc.
2. **Changelog**: Update CHANGELOG.md
3. **Tag**: Create git tag `v1.x.x`
4. **Build**: Build Docker images
5. **Push**: Push images to Docker Hub
6. **Release**: Create GitHub release with notes

## Communication

- **Issues**: Use GitHub Issues
- **Discussions**: Use GitHub Discussions
- **Security Issues**: Email security@yourdomain.com (do not use issues)
- **Questions**: Check existing documentation first

## License

By contributing, you agree that your contributions will be licensed under the MIT License.

## Code of Conduct

- Be respectful and inclusive
- Welcome diverse perspectives
- Focus on constructive feedback
- Report inappropriate behavior

## Questions?

- Check existing documentation
- Search closed issues
- Open a new discussion
- Reach out to maintainers

Thank you for contributing!
