# Todo CRUD Console Application Constitution

## Core Principles

### I. Simplicity Over Cleverness

The simplest solution that meets requirements is preferred. Complexity must be justified by demonstrated need.

- **Rule**: Avoid over-engineering with frameworks, abstractions, or patterns not required by the spec
- **Rule**: Prefer flat structure over deep nesting
- **Rule**: Single-file modules are acceptable for small features
- **Rationale**: Reduces maintenance burden and learning curve

### II. Testability

All code must be testable. Hidden dependencies and untestable paths are defects.

- **Rule**: Pure functions preferred for business logic
- **Rule**: Dependencies must be injectable for testing
- **Rule**: I/O operations must be isolated for mocking
- **Rationale**: Enables confident refactoring and regression prevention

### III. User-Friendly Error Handling

Users are humans. Error messages must be actionable and non-technical.

- **Rule**: Never expose stack traces to end users
- **Rule**: Error messages must explain what went wrong and what to do next
- **Rule**: Graceful degradation - app continues after recoverable errors
- **Rationale**: Creates positive user experience, especially for beginners

### IV. Single Responsibility

Each module, function, and class has one clearly defined purpose.

- **Rule**: Functions do one thing well (typically <20 lines)
- **Rule**: Modules have focused responsibility (CLI vs Business Logic vs Models)
- **Rule**: Avoid god functions that handle multiple concerns
- **Rationale**: Improves readability, maintainability, and testability

### V. Progressive Disclosure

Complexity is introduced only when simpler approaches are insufficient.

- **Rule**: Start with simplest approach (if-elif, flat dict, etc.)
- **Rule**: Refactor to patterns only when complexity demands it
- **Rule**: Document complexity decisions in ADRs
- **Rationale**: Prevents premature abstraction and over-engineering

## Code Quality Standards

### Naming Conventions

| Element | Convention | Example |
|---------|------------|---------|
| Modules | lowercase with underscores | `task_manager.py` |
| Functions | snake_case | `add_task()` |
| Constants | UPPER_SNAKE_CASE | `MAX_TASK_LENGTH` |
| Classes | PascalCase | Not used in Phase I |
| Variables | snake_case | `task_list` |

### Documentation

- **Modules**: Docstring explaining purpose and usage
- **Functions**: Docstring with Args, Returns, and any exceptions
- **Complex logic**: Inline comments explaining "why", not "what"
- **Type hints**: Required for function signatures

### Error Handling

```python
# DO: User-friendly error messages
if not task_id:
    print("Error: Task ID is required. Usage: complete <id>")

# DON'T: Expose technical details
if task_id is None:
    raise ValueError("NullPointerException in task_manager.py:42")
```

## Testing Standards

### Test Requirements

| Requirement | Target |
|-------------|--------|
| Unit test coverage | >= 80% for task_manager |
| CLI integration tests | Core workflows only |
| Edge case coverage | All identified edge cases |

### Test Naming

```python
# DO: Descriptive test names
def test_add_task_creates_new_task_with_auto_incremented_id():
    ...

# DON'T: Vague test names
def test_add():
    ...
```

### Test Isolation

- Each test must be independent
- Tests must not depend on execution order
- Tests must clean up state after completion

## Git & Commit Standards

### Commit Messages

```
<type>(<scope>): <subject>

<body>

<footer>
```

Types: `feat`, `fix`, `docs`, `refactor`, `test`, `chore`

### Branch Naming

```
<type>/<feature-name>
```

Examples:
- `feature/todo-crud`
- `fix/complete-task-error`
- `docs/update-quickstart`

## Review Checklist

### Before Merge

- [ ] All tests pass
- [ ] Code follows naming conventions
- [ ] Functions have docstrings
- [ ] Error messages are user-friendly
- [ ] No TODO comments left (or documented in ADRs)
- [ ] Documentation updated

### Architecture Review

- [ ] Simplicity principle not violated
- [ ] Single responsibility maintained
- [ ] No premature optimization
- [ ] Dependencies are explicit

## Governance

### Amendment Procedure

1. Propose change in writing (document the problem)
2. Identify affected artifacts (spec, plan, tasks, code)
3. Create ADR for architectural changes
4. Update constitution version following semver
5. Amend all affected artifacts

### Versioning Policy

- **MAJOR**: Principle removal or redefinition
- **MINOR**: New principle added or significant expansion
- **PATCH**: Wording clarification, typo fixes

**Version**: 1.0.0 | **Ratified**: 2026-01-03 | **Last Amended**: 2026-01-03
