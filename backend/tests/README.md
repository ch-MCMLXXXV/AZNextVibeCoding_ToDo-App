# ToDo API Tests

This directory contains comprehensive tests for the ToDo API backend.

## Test Structure

```
tests/
├── __init__.py               # Package initialization
├── conftest.py              # Shared fixtures and test configuration
├── test_database.py         # Database connection tests
├── test_main.py             # Main app and health check tests
├── test_users.py            # User API endpoint tests
├── test_tasks.py            # Task API endpoint tests
└── test_labels.py           # Label API endpoint tests
```

## Prerequisites

1. **Install test dependencies:**

   ```bash
   pip install -r requirements.txt
   ```

2. **MongoDB running:**
   Ensure MongoDB is running on your system. The tests will use a separate test database (`todo_test_db`) that is automatically created and cleaned up.

## Running Tests

### Run all tests

```bash
cd backend
pytest
```

### Run tests with verbose output

```bash
pytest -v
```

### Run tests with coverage report

```bash
pytest --cov=app --cov-report=html --cov-report=term
```

This will generate an HTML coverage report in `htmlcov/index.html`.

### Run specific test file

```bash
pytest tests/test_users.py
pytest tests/test_tasks.py
pytest tests/test_labels.py
pytest tests/test_database.py
pytest tests/test_main.py
```

### Run specific test class

```bash
pytest tests/test_users.py::TestUserCreation
pytest tests/test_tasks.py::TestTaskRetrieval
```

### Run specific test function

```bash
pytest tests/test_users.py::TestUserCreation::test_create_user
pytest tests/test_tasks.py::TestTaskUpdate::test_update_task_status
```

### Run tests matching a pattern

```bash
pytest -k "create"        # Run all tests with "create" in the name
pytest -k "update"        # Run all tests with "update" in the name
pytest -k "delete"        # Run all tests with "delete" in the name
```

### Run tests with output (print statements)

```bash
pytest -s
```

## Test Coverage

The test suite includes comprehensive coverage for:

### Database Tests (`test_database.py`)

- MongoDB connection establishment
- Database isolation
- Beanie ODM initialization
- Collection creation and management
- Database indexes
- Concurrent operations
- Error handling
- Database cleanup

### Main App Tests (`test_main.py`)

- Root endpoint
- Health check endpoint
- Database connectivity verification
- CORS headers
- API documentation availability
- Error handling for invalid endpoints

### User API Tests (`test_users.py`)

- **Create:** User creation, duplicate email validation, invalid input handling
- **Read:** Get user by ID, get user by email, list users with pagination
- **Update:** Update name, email, duplicate email validation
- **Delete:** Delete user, idempotency checks
- **Edge cases:** Invalid ID formats, non-existent users

### Task API Tests (`test_tasks.py`)

- **Create:** Task creation with all fields, minimal required fields, priority levels
- **Read:** Get task by ID, list with filters (user, status, priority), pagination
- **Special queries:** Upcoming tasks, overdue tasks
- **Update:** Update individual fields, multiple fields, labels
- **Delete:** Delete task, idempotency checks
- **Edge cases:** Past deadlines, empty labels, title length limits, boundary conditions

### Label API Tests (`test_labels.py`)

- **Create:** Label creation, duplicate name validation (case-insensitive), color validation
- **Read:** Get label by ID, list labels, filter by user, search functionality
- **Update:** Update name and color, duplicate name validation
- **Delete:** Delete label, associated tasks handling, idempotency checks
- **Edge cases:** Special characters, name length limits, various color formats, whitespace handling

## Test Database

The tests use a separate test database (`todo_test_db`) that is:

- Automatically created before each test
- Isolated from production database
- Automatically cleaned up after each test
- Configured in `conftest.py`

**Important:** Tests will clean up the test database after each run, so you don't need to manually manage test data.

## Fixtures

The `conftest.py` file provides shared fixtures:

- `event_loop`: Event loop for async tests
- `test_db`: Test database connection with automatic cleanup
- `client`: HTTP client for API testing
- `test_user`: Pre-created test user
- `test_user_2`: Second test user for multi-user scenarios
- `test_label`: Pre-created test label
- `test_task`: Pre-created test task
- `multiple_tasks`: Multiple tasks with different properties

## Test Configuration

Test configuration is managed in `pytest.ini` at the backend root:

- Async mode enabled
- Verbose output
- Short traceback format
- Coverage options

## CI/CD Integration

These tests can be integrated into CI/CD pipelines:

### GitHub Actions Example

```yaml
- name: Install dependencies
  run: |
    cd backend
    pip install -r requirements.txt

- name: Run tests
  run: |
    cd backend
    pytest --cov=app --cov-report=xml

- name: Upload coverage
  uses: codecov/codecov-action@v3
```

## Best Practices

1. **Isolation:** Each test is independent and doesn't rely on other tests
2. **Cleanup:** Test data is automatically cleaned up after each test
3. **Async:** All database and API tests use async/await patterns
4. **Fixtures:** Reusable test data via fixtures
5. **Coverage:** Comprehensive test coverage for all endpoints and edge cases

## Troubleshooting

### MongoDB Connection Issues

If you get connection errors:

1. Ensure MongoDB is running: `mongod` or check your MongoDB service
2. Check the connection string in `app/config.py`
3. Verify MongoDB is accessible at `localhost:27017`

### Async Test Errors

If you get async-related errors:

1. Ensure `pytest-asyncio` is installed
2. Check that `asyncio_mode = auto` is set in `pytest.ini`
3. Verify all async test functions are marked with `@pytest.mark.asyncio`

### Import Errors

If you get import errors:

1. Ensure you're running pytest from the `backend` directory
2. Check that all dependencies are installed: `pip install -r requirements.txt`
3. Verify Python path includes the backend directory

## Adding New Tests

When adding new tests:

1. Create test functions with descriptive names starting with `test_`
2. Use appropriate fixtures from `conftest.py`
3. Follow the existing test structure (Arrange-Act-Assert)
4. Add new fixtures to `conftest.py` if needed
5. Document complex test scenarios with comments
6. Ensure tests are independent and can run in any order

## Test Metrics

Run tests with coverage to see metrics:

```bash
pytest --cov=app --cov-report=term-missing
```

This shows:

- Total coverage percentage
- Lines covered vs. total lines
- Missing lines for each module
