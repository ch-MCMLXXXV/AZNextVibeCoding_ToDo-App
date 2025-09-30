# ToDo Full-Stack Application

A modern full-stack ToDo application with a Python FastAPI backend and Next.js frontend.

## Project Structure

```
ToDo_Project/
├── backend/                 # Python FastAPI backend
│   ├── app/                # Application code
│   ├── venv/               # Python virtual environment
│   ├── requirements.txt    # Python dependencies
│   ├── .env               # Environment variables
│   └── README.md          # Backend documentation
├── frontend/               # Next.js frontend
│   ├── src/               # Source code
│   ├── public/            # Static assets
│   ├── package.json       # Node.js dependencies
│   └── README.md          # Frontend documentation
└── README.md              # This file
```

## Tech Stack

### Backend

- **Python 3.13** - Programming language
- **FastAPI** - Web framework
- **MongoDB** - Database
- **Pydantic** - Data validation
- **Motor** - Async MongoDB driver
- **Uvicorn** - ASGI server

### Frontend

- **Next.js 15** - React framework
- **TypeScript** - Type safety
- **Tailwind CSS** - Styling
- **ESLint** - Code linting

## Quick Start

### Prerequisites

- Python 3.8+
- Node.js 18+
- MongoDB

### Backend Setup

1. Navigate to the backend directory:

   ```bash
   cd backend
   ```

2. Create and activate virtual environment:

   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Start MongoDB (if not already running)

5. Run the backend:
   ```bash
   uvicorn app.main:app --reload
   ```

The backend will be available at `http://localhost:8000`

### Frontend Setup

1. Navigate to the frontend directory:

   ```bash
   cd frontend
   ```

2. Install dependencies:

   ```bash
   npm install
   ```

3. Run the development server:
   ```bash
   npm run dev
   ```

The frontend will be available at `http://localhost:3000`

## API Documentation

Once the backend is running, you can access:

- Interactive API docs: `http://localhost:8000/docs`
- Alternative docs: `http://localhost:8000/redoc`

## Development

### Backend Development

- The backend uses FastAPI with automatic API documentation
- Environment variables are managed through `.env` file
- Database connection is handled by Motor (async MongoDB driver)

### Frontend Development

- The frontend uses Next.js with TypeScript
- Styling is handled by Tailwind CSS
- Hot reload is enabled in development mode

## Features

- ✅ Backend API infrastructure
- ✅ Database connection setup
- ✅ Health check endpoints
- ✅ CORS configuration
- ✅ Environment-based configuration
- ✅ Frontend Next.js setup
- ✅ TypeScript support
- ✅ Tailwind CSS styling

## Next Steps

- [ ] Implement ToDo CRUD operations
- [ ] Add authentication
- [ ] Create frontend components
- [ ] Add data validation
- [ ] Implement error handling
- [ ] Add tests
- [ ] Deploy to production

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Test thoroughly
5. Submit a pull request

## License

This project is open source and available under the [MIT License](LICENSE).
