# ToDo API Backend

A simple ToDo web application backend built with Python, FastAPI, and MongoDB.

## Features

- **FastAPI framework** for high-performance async API
- **Beanie ODM** for elegant MongoDB integration
- **MongoDB** for data persistence with automatic indexing
- **Pydantic models** for data validation and serialization
- **Full CRUD API** for Users, Tasks, and Labels
- **Organized architecture** with separate models and routes folders
- **Environment-based configuration** with Pydantic Settings
- **Production-ready CORS** configuration
- **Interactive API docs** (Swagger UI & ReDoc)
- **Health check endpoints**
- **Python 3.13 compatible**

## Prerequisites

- Python 3.8+
- MongoDB (running locally or remotely)
- pip (Python package manager)

## Setup Instructions

### 1. Create and Activate Virtual Environment

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# On macOS/Linux:
source venv/bin/activate
# On Windows:
# venv\Scripts\activate
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Environment Configuration

The application uses environment variables for configuration. Create a `.env` file from the example:

```bash
cp env.example .env
```

Then edit `.env` with your settings:

```env
# MongoDB Configuration
MONGODB_URL=mongodb://localhost:27017
DATABASE_NAME=todo_app
COLLECTION_NAME=todos

# Application Configuration
APP_NAME=ToDo API
APP_VERSION=1.0.0
DEBUG=True
HOST=0.0.0.0
PORT=8000

# CORS Configuration
CORS_ORIGINS=http://localhost:3000,http://localhost:3001
CORS_ALLOW_CREDENTIALS=True
CORS_ALLOW_METHODS=GET,POST,PUT,DELETE,OPTIONS,PATCH
CORS_ALLOW_HEADERS=*
CORS_MAX_AGE=600
```

See `CORS_SETUP.md` for detailed CORS configuration guide.

### 4. Start MongoDB

Make sure MongoDB is running on your system. If you're using a local installation:

```bash
# Start MongoDB service (macOS with Homebrew)
brew services start mongodb-community

# Or start MongoDB manually
mongod
```

### 5. Run the Application

```bash
# Run with uvicorn
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

# Or run directly with Python
python -m app.main
```

### 6. Access the Application

- API Documentation: http://localhost:8000/docs
- Alternative API Documentation: http://localhost:8000/redoc
- Health Check: http://localhost:8000/health
- Root Endpoint: http://localhost:8000/

## Project Structure

```
backend/
├── app/
│   ├── __init__.py
│   ├── main.py              # FastAPI application entry point
│   ├── config.py            # Configuration settings
│   ├── database.py          # Database connection & Beanie initialization
│   ├── models/              # Pydantic & Beanie models
│   │   ├── __init__.py      # Model exports
│   │   ├── base.py          # PyObjectId custom type
│   │   ├── enums.py         # Priority & Status enums
│   │   ├── user.py          # User models
│   │   ├── task.py          # Task models
│   │   ├── label.py         # Label models
│   │   └── health_check.py  # Health check model
│   └── routes/              # API route handlers
│       ├── __init__.py      # Route exports
│       ├── users.py         # User CRUD endpoints
│       ├── tasks.py         # Task CRUD endpoints
│       └── labels.py        # Label CRUD endpoints
├── venv/                    # Virtual environment
├── .env                     # Environment variables (create from env.example)
├── env.example              # Example environment configuration
├── .gitignore               # Git ignore file
├── requirements.txt         # Python dependencies
├── CORS_SETUP.md           # CORS configuration guide
├── MIDDLEWARE_ARCHITECTURE.md # Middleware documentation
└── README.md               # This file
```

## API Endpoints

### Health & Documentation

- `GET /` - Root endpoint with basic health check
- `GET /health` - Detailed health check including database status
- `GET /docs` - Swagger UI interactive documentation
- `GET /redoc` - ReDoc alternative documentation

### Users (`/users`)

- `POST /users/` - Create a new user
- `GET /users/{user_id}` - Get user by ID
- `GET /users/` - List all users (with pagination)
- `PUT /users/{user_id}` - Update user information
- `DELETE /users/{user_id}` - Delete a user
- `GET /users/email/{email}` - Get user by email

### Tasks (`/tasks`)

- `POST /tasks/` - Create a new task
- `GET /tasks/{task_id}` - Get task by ID
- `GET /tasks/` - List tasks with filters (user_id, status, priority)
- `PUT /tasks/{task_id}` - Update task information
- `DELETE /tasks/{task_id}` - Delete a task
- `GET /tasks/user/{user_id}/upcoming` - Get upcoming tasks
- `GET /tasks/user/{user_id}/overdue` - Get overdue tasks

### Labels (`/labels`)

- `POST /labels/` - Create a new label
- `GET /labels/{label_id}` - Get label by ID
- `GET /labels/` - List labels with filters
- `PUT /labels/{label_id}` - Update label information
- `DELETE /labels/{label_id}` - Delete a label
- `GET /labels/user/{user_id}` - Get all labels for a user
- `GET /labels/user/{user_id}/search` - Search labels by name

**Total: 26 endpoints**

For detailed API documentation with request/response examples, visit http://localhost:8000/docs when the server is running.

## CORS Configuration

This project uses **FastAPI's built-in CORSMiddleware** for handling cross-origin requests. The CORS settings are fully configurable via environment variables:

**Default Development Settings:**

- Allowed Origins: `http://localhost:3000`, `http://localhost:3001`
- Credentials: Allowed
- Methods: GET, POST, PUT, DELETE, OPTIONS, PATCH
- Headers: All allowed

**For Production:**

```env
CORS_ORIGINS=https://yourdomain.com
CORS_ALLOW_CREDENTIALS=True
```

See `CORS_SETUP.md` for complete configuration guide and security best practices.

## Next Steps

1. ✅ ~~Add CRUD routes for ToDo items~~ (Completed)
2. ✅ ~~Add data validation and error handling~~ (Completed)
3. Implement authentication and authorization (JWT/OAuth2)
4. Create unit and integration tests
5. Add logging and monitoring
6. Implement rate limiting
7. Add database migrations
8. Deploy to production

## Development

To run in development mode with auto-reload:

```bash
uvicorn app.main:app --reload
```

## Troubleshooting

1. **MongoDB Connection Issues**: Ensure MongoDB is running and the connection string in `.env` is correct
2. **Port Already in Use**: Change the PORT value in `.env` or stop the process using port 8000
3. **Import Errors**: Make sure you're in the virtual environment and all dependencies are installed
