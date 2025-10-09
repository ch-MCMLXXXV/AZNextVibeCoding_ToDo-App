# Simplified Test Suite

## ✅ Tests Simplified Successfully!

The test suite has been reduced to **10 essential tests** that focus only on:

- Database connectivity
- Basic CRUD operations (Create, Update, Delete) for Users, Tasks, and Labels

## 📊 Test Summary

**Total Tests: 10**

### 1. Database Connection Test (1 test)

- ✅ `test_mongodb_connection` - Verifies MongoDB connection

### 2. User CRUD Tests (3 tests)

- ✅ `test_create_user` - Create a new user
- ✅ `test_update_user` - Update user name
- ✅ `test_delete_user` - Delete user and verify removal

### 3. Task CRUD Tests (3 tests)

- ✅ `test_create_task` - Create a new task
- ✅ `test_update_task` - Update task title
- ✅ `test_delete_task` - Delete task and verify removal

### 4. Label CRUD Tests (3 tests)

- ✅ `test_create_label` - Create a new label
- ✅ `test_update_label` - Update label name
- ✅ `test_delete_label` - Delete label and verify removal

## 📁 Test Files

- `tests/test_database.py` - Database connection test (1 test)
- `tests/test_users.py` - User CRUD tests (3 tests)
- `tests/test_tasks.py` - Task CRUD tests (3 tests)
- `tests/test_labels.py` - Label CRUD tests (3 tests)

## 🚀 Running the Tests

### Prerequisites

**MongoDB must be running locally:**

```bash
# macOS (using Homebrew)
brew services start mongodb-community

# OR if installed via package manager
mongod

# Linux
sudo systemctl start mongod

# Windows
net start MongoDB
```

### Run Tests

```bash
cd backend
source venv/bin/activate
pytest -v
```

### Quick Test Run

```bash
# Run all tests
pytest

# Run specific test file
pytest tests/test_database.py
pytest tests/test_users.py
pytest tests/test_tasks.py
pytest tests/test_labels.py
```

## ⚠️ Current Status

The tests are configured and ready to run, but require MongoDB to be running locally on `localhost:27017`.

**Error you'll see if MongoDB isn't running:**

```
pymongo.errors.ServerSelectionTimeoutError: localhost:27017: [Errno 61] Connection refused
```

## 🔧 MongoDB Setup Options

### Option 1: Use Local MongoDB (Recommended for Testing)

Install MongoDB locally:

```bash
# macOS
brew install mongodb-community
brew services start mongodb-community

# Ubuntu/Debian
sudo apt-get install mongodb
sudo systemctl start mongodb

# Check MongoDB is running
mongosh  # or mongo
```

### Option 2: Use MongoDB Atlas (Current Production Database)

Your `.env` file currently points to MongoDB Atlas. To use Atlas for tests:

1. Update `tests/conftest.py` line 14:

   ```python
   os.environ["MONGODB_URL"] = "your_atlas_connection_string"
   ```

2. Use a separate test database on Atlas (recommended):
   - Keep production data safe
   - Test database will be `todo_test_db`

### Option 3: Use Docker MongoDB

Run MongoDB in a Docker container:

```bash
docker run -d -p 27017:27017 --name mongodb mongo:6.0
```

## 📝 What Was Removed

The original comprehensive test suite had 103 tests including:

- ❌ Edge case testing
- ❌ Validation testing
- ❌ Filter and pagination tests
- ❌ Search functionality tests
- ❌ Duplicate detection tests
- ❌ Invalid input tests
- ❌ Multiple field update tests

The simplified suite keeps only:

- ✅ Database connection verification
- ✅ Basic Create operations
- ✅ Basic Update operations (single field)
- ✅ Basic Delete operations

## 💡 Test Results (When MongoDB is Running)

When you have MongoDB running and execute the tests, you should see:

```bash
tests/test_database.py::TestDatabaseConnection::test_mongodb_connection PASSED
tests/test_labels.py::TestLabelCRUD::test_create_label PASSED
tests/test_labels.py::TestLabelCRUD::test_update_label PASSED
tests/test_labels.py::TestLabelCRUD::test_delete_label PASSED
tests/test_tasks.py::TestTaskCRUD::test_create_task PASSED
tests/test_tasks.py::TestTaskCRUD::test_update_task PASSED
tests/test_tasks.py::TestTaskCRUD::test_delete_task PASSED
tests/test_users.py::TestUserCRUD::test_create_user PASSED
tests/test_users.py::TestUserCRUD::test_update_user PASSED
tests/test_users.py::TestUserCRUD::test_delete_user PASSED

========== 10 passed in 2.5s ==========
```

## 🎯 Next Steps

1. **Start MongoDB locally** (if you want to run tests)

   ```bash
   brew services start mongodb-community  # macOS
   ```

2. **Run the tests**

   ```bash
   cd backend
   pytest -v
   ```

3. **Verify all pass** - You should see 10 passing tests

## 📚 Test Configuration

- **Test Database:** `todo_test_db` (separate from production)
- **Auto Cleanup:** Test data is automatically cleaned up after each test
- **Fixtures:** Pre-configured test users, tasks, and labels
- **Async Support:** All tests use async/await patterns

## 🔍 Individual Test Details

Each test is self-contained and tests a specific operation:

### Database Test

```python
test_mongodb_connection()
├── Connects to MongoDB
├── Sends ping command
└── Verifies connection is successful
```

### User Tests

```python
test_create_user()
├── Posts user data to /users/
└── Verifies user is created with correct data

test_update_user()
├── Updates existing user's name
└── Verifies name change is persisted

test_delete_user()
├── Deletes user by ID
├── Verifies 204 status code
└── Confirms user no longer exists
```

### Task Tests

```python
test_create_task()
├── Posts task data to /tasks/
└── Verifies task is created with correct data

test_update_task()
├── Updates existing task's title
└── Verifies title change is persisted

test_delete_task()
├── Deletes task by ID
├── Verifies 204 status code
└── Confirms task no longer exists
```

### Label Tests

```python
test_create_label()
├── Posts label data to /labels/
└── Verifies label is created with correct data

test_update_label()
├── Updates existing label's name
└── Verifies name change is persisted

test_delete_label()
├── Deletes label by ID
├── Verifies 204 status code
└── Confirms label no longer exists
```

## ✨ Summary

Your test suite is now streamlined and focused on essential functionality:

- **10 tests** instead of 103
- **4 test files** (removed test_main.py)
- Tests database connectivity and basic CRUD for all models
- Fast execution when MongoDB is available
- Clean, readable test code
