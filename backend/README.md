# ToDo API Backend

A simple ToDo web application backend built with Python, FastAPI, and MongoDB.

## Features

- FastAPI framework for high-performance API
- MongoDB for data persistence
- Pydantic models for data validation and serialization
- Async/await support
- Environment-based configuration with Pydantic Settings
- Health check endpoints
- CORS support
- Python 3.13 compatible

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

The application uses environment variables for configuration. A `.env` file has been created with default values:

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
```

You can modify these values in the `.env` file as needed.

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
│   ├── main.py          # FastAPI application
│   ├── config.py        # Configuration settings
│   ├── database.py      # Database connection
│   └── models.py        # Pydantic models
├── .env                 # Environment variables
├── .gitignore          # Git ignore file
├── requirements.txt    # Python dependencies
├── setup.py           # Setup script
├── run.py             # Run script
└── README.md          # This file
```

## API Endpoints

Currently, the following endpoints are available:

- `GET /` - Root endpoint with basic health check
- `GET /health` - Detailed health check including database status

## Next Steps

This is the basic infrastructure. You can now:

1. Add CRUD routes for ToDo items
2. Implement authentication and authorization
3. Add data validation and error handling
4. Create unit tests
5. Add logging and monitoring
6. Deploy to production

## Development

To run in development mode with auto-reload:

```bash
uvicorn app.main:app --reload
```

## Troubleshooting

1. **MongoDB Connection Issues**: Ensure MongoDB is running and the connection string in `.env` is correct
2. **Port Already in Use**: Change the PORT value in `.env` or stop the process using port 8000
3. **Import Errors**: Make sure you're in the virtual environment and all dependencies are installed
