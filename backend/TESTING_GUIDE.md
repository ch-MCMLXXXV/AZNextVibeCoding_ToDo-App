# Testing Guide for ToDo API

## Overview

A comprehensive test suite has been created for the ToDo API backend, covering all API routes and database connectivity. The test suite includes over 100 test cases across 5 test files.

## Quick Start

### 1. Install Test Dependencies

```bash
cd backend
pip install -r requirements.txt
```

The following test packages will be installed:

- `pytest` - Testing framework
- `pytest-asyncio` - Async test support
- `httpx` - HTTP client for API testing
- `pytest-cov` - Coverage reporting

### 2. Ensure MongoDB is Running

The tests require MongoDB to be running locally at `mongodb://localhost:27017`. The tests will create and use a separate test database (`todo_test_db`) that is automatically cleaned up after each test.

### 3. Run Tests

```bash
# From the backend directory
pytest

# Or with more verbose output
pytest -v

# Or with coverage report
pytest --cov=app --cov-report=html --cov-report=term
```

## Test Files

| File               | Description                                         | Test Count |
| ------------------ | --------------------------------------------------- | ---------- |
| `test_database.py` | Database connection, initialization, and management | 10+ tests  |
| `test_main.py`     | Main app, health checks, and general endpoints      | 7+ tests   |
| `test_users.py`    | User CRUD operations                                | 25+ tests  |
| `test_tasks.py`    | Task CRUD operations and queries                    | 35+ tests  |
| `test_labels.py`   | Label CRUD operations and search                    | 40+ tests  |

## What's Tested

### ✅ Database Tests

- [x] MongoDB connection establishment
- [x] Beanie ODM initialization
- [x] Collection creation (users, tasks, labels)
- [x] Database indexes
- [x] Concurrent operations
- [x] Database isolation
- [x] Error handling
- [x] Connection cleanup

### ✅ Main App Tests

- [x] Root endpoint (`/`)
- [x] Health check endpoint (`/health`)
- [x] Database connectivity status
- [x] CORS configuration
- [x] API documentation endpoints
- [x] 404 handling
- [x] Method not allowed handling

### ✅ User API Tests (`/users`)

**Create Operations:**

- [x] Create user with valid data
- [x] Duplicate email validation
- [x] Invalid email format handling
- [x] Missing required fields validation

**Read Operations:**

- [x] Get user by ID
- [x] Get user by email
- [x] List all users
- [x] Pagination (skip/limit)
- [x] User not found handling
- [x] Invalid ID format handling

**Update Operations:**

- [x] Update name
- [x] Update email
- [x] Update multiple fields
- [x] Duplicate email validation on update
- [x] Update non-existent user handling

**Delete Operations:**

- [x] Delete user
- [x] Delete non-existent user
- [x] Idempotency checks

### ✅ Task API Tests (`/tasks`)

**Create Operations:**

- [x] Create task with all fields
- [x] Create task with minimal required fields
- [x] All priority levels (High, Medium, Low)
- [x] Invalid priority handling
- [x] Missing required fields validation

**Read Operations:**

- [x] Get task by ID
- [x] List all tasks
- [x] Filter by user ID
- [x] Filter by status (complete/incomplete)
- [x] Filter by priority
- [x] Pagination support
- [x] Get upcoming tasks for user
- [x] Get overdue tasks for user
- [x] Task not found handling
- [x] Invalid ID format handling

**Update Operations:**

- [x] Update title
- [x] Update description
- [x] Update priority
- [x] Update status
- [x] Update deadline
- [x] Update labels
- [x] Update multiple fields at once
- [x] Update non-existent task handling

**Delete Operations:**

- [x] Delete task
- [x] Delete non-existent task
- [x] Idempotency checks

**Edge Cases:**

- [x] Tasks with past deadlines
- [x] Tasks with empty label lists
- [x] Title length validation
- [x] Upcoming tasks boundary conditions

### ✅ Label API Tests (`/labels`)

**Create Operations:**

- [x] Create label with color
- [x] Create label without color
- [x] Duplicate name validation (case-insensitive)
- [x] Same name for different users (allowed)
- [x] Invalid color format handling
- [x] Missing required fields validation

**Read Operations:**

- [x] Get label by ID
- [x] List all labels
- [x] Filter by user ID
- [x] Pagination support
- [x] Get all labels for a user
- [x] Search labels by name (case-insensitive)
- [x] Label not found handling
- [x] Invalid ID format handling

**Update Operations:**

- [x] Update name
- [x] Update color
- [x] Update both fields
- [x] Duplicate name validation on update
- [x] Same name update (allowed)
- [x] Invalid color format handling
- [x] Update non-existent label handling

**Delete Operations:**

- [x] Delete label
- [x] Delete label with associated tasks
- [x] Delete non-existent label
- [x] Idempotency checks

**Edge Cases:**

- [x] Special characters in names
- [x] Name length validation
- [x] Various hex color formats
- [x] Whitespace handling
- [x] Empty search results

## Test Coverage Summary

The test suite provides comprehensive coverage for:

1. **Happy Path Scenarios** - All normal operations work as expected
2. **Validation** - Input validation is properly enforced
3. **Error Handling** - Appropriate errors for invalid inputs/IDs
4. **Edge Cases** - Boundary conditions and special scenarios
5. **Data Integrity** - Duplicate prevention, uniqueness constraints
6. **Pagination** - List endpoints support skip/limit
7. **Filters** - Query parameters work correctly
8. **Idempotency** - DELETE operations handle repeated calls
9. **Isolation** - Tests don't interfere with each other
10. **Cleanup** - Test database is cleaned up automatically

## Running Specific Tests

### By File

```bash
pytest tests/test_users.py      # User tests only
pytest tests/test_tasks.py      # Task tests only
pytest tests/test_labels.py     # Label tests only
pytest tests/test_database.py   # Database tests only
pytest tests/test_main.py       # Main app tests only
```

### By Test Class

```bash
pytest tests/test_users.py::TestUserCreation
pytest tests/test_tasks.py::TestTaskRetrieval
pytest tests/test_labels.py::TestLabelUpdate
```

### By Test Function

```bash
pytest tests/test_users.py::TestUserCreation::test_create_user
pytest tests/test_tasks.py::TestTaskUpdate::test_update_task_status
```

### By Pattern

```bash
pytest -k "create"     # All create tests
pytest -k "update"     # All update tests
pytest -k "delete"     # All delete tests
pytest -k "filter"     # All filter tests
pytest -k "duplicate"  # All duplicate validation tests
```

## Coverage Report

Generate a detailed coverage report:

```bash
pytest --cov=app --cov-report=html --cov-report=term-missing
```

This will:

- Display coverage summary in terminal
- Generate HTML report in `htmlcov/` directory
- Show which lines are not covered

Open the HTML report:

```bash
open htmlcov/index.html  # macOS
xdg-open htmlcov/index.html  # Linux
start htmlcov/index.html  # Windows
```

## Test Architecture

### Fixtures (`conftest.py`)

- **event_loop**: Async event loop for tests
- **test_db**: Database connection with automatic cleanup
- **client**: HTTP client for API requests
- **test_user**: Pre-created user for testing
- **test_user_2**: Second user for multi-user scenarios
- **test_label**: Pre-created label
- **test_task**: Pre-created task with label
- **multiple_tasks**: Set of tasks with various properties

### Database Isolation

- Each test uses a fresh test database (`todo_test_db`)
- Test data is automatically created and cleaned up
- No impact on production database
- Tests can run in parallel without conflicts

### Async Testing

All API and database tests use async/await patterns with `pytest-asyncio` for proper async testing.

## CI/CD Integration

### GitHub Actions Example

```yaml
name: Run Tests

on: [push, pull_request]

jobs:
  test:
    runs-on: ubuntu-latest

    services:
      mongodb:
        image: mongo:6.0
        ports:
          - 27017:27017

    steps:
      - uses: actions/checkout@v3

      - name: Set up Python
        uses: actions/setup-python@v4
        with:
          python-version: '3.11'

      - name: Install dependencies
        run: |
          cd backend
          pip install -r requirements.txt

      - name: Run tests with coverage
        run: |
          cd backend
          pytest --cov=app --cov-report=xml --cov-report=term

      - name: Upload coverage to Codecov
        uses: codecov/codecov-action@v3
        with:
          file: ./backend/coverage.xml
```

## Troubleshooting

### MongoDB Connection Error

**Problem:** `ServerSelectionTimeoutError` or connection refused

**Solutions:**

1. Ensure MongoDB is running: `mongod` or check your service
2. Verify MongoDB is listening on port 27017
3. Check firewall settings
4. Verify connection string in `app/config.py`

### Import Errors

**Problem:** `ModuleNotFoundError` or import errors

**Solutions:**

1. Run tests from `backend` directory
2. Install all dependencies: `pip install -r requirements.txt`
3. Check Python path and virtual environment

### Async Errors

**Problem:** `RuntimeError: Event loop is closed`

**Solutions:**

1. Ensure `pytest-asyncio` is installed
2. Check `asyncio_mode = auto` in `pytest.ini`
3. All async tests should have `@pytest.mark.asyncio` decorator

### Test Failures

**Problem:** Tests fail unexpectedly

**Solutions:**

1. Check MongoDB is running and accessible
2. Ensure test database is being cleaned up properly
3. Run tests with `-v` for verbose output
4. Check for stale test data in `todo_test_db`
5. Run single test to isolate the issue

## Best Practices

1. **Run tests before committing:** `pytest`
2. **Check coverage regularly:** `pytest --cov=app`
3. **Run specific tests during development:** `pytest -k "pattern"`
4. **Keep tests independent:** Don't rely on test execution order
5. **Use fixtures for common setup:** Reuse existing fixtures
6. **Add tests for new features:** Maintain test coverage
7. **Document complex tests:** Add comments for clarity

## Next Steps

1. **Install dependencies:** `pip install -r requirements.txt`
2. **Run tests:** `pytest -v`
3. **Check coverage:** `pytest --cov=app --cov-report=html`
4. **Review results:** Open coverage report and review test output
5. **Integrate CI/CD:** Add tests to your CI/CD pipeline

## Test Statistics

- **Total Test Files:** 5
- **Total Test Cases:** 100+
- **Coverage:** Run tests to see current coverage
- **Test Types:** Unit, Integration, API
- **Async Tests:** Yes (all API and database tests)
- **Database Tests:** Yes (isolated test database)
- **Fixtures:** 8 reusable fixtures

## Support

For issues or questions:

1. Check the test output for specific error messages
2. Review the troubleshooting section above
3. Check `tests/README.md` for detailed documentation
4. Review individual test files for test implementation details
