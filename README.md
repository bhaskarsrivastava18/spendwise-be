# SpendWise Backend API

A FastAPI-based backend application for SpendWise, organized for scalability and AI integration.

## Project Structure

```
spendwise-be/
├── app/                          # Main application package
│   ├── __init__.py
│   ├── main.py                   # FastAPI application entry point
│   ├── api/                      # API routes
│   │   ├── __init__.py
│   │   └── v1/                   # API version 1
│   │       ├── __init__.py
│   │       └── auth.py           # Authentication routes
│   ├── core/                     # Core functionality
│   │   ├── __init__.py
│   │   ├── config.py             # Application configuration
│   │   ├── database.py           # Database setup
│   │   └── security.py           # Security utilities (JWT, password hashing)
│   ├── models/                   # SQLAlchemy models
│   │   ├── __init__.py
│   │   └── user.py               # User model
│   ├── schemas/                  # Pydantic schemas
│   │   ├── __init__.py
│   │   └── user.py               # User schemas
│   └── services/                 # Business logic layer
│       ├── __init__.py
│       ├── user_service.py       # User business logic
│       └── ai_service.py         # AI integration (prepared for future)
├── .env.example                  # Environment variables template
├── requirements.txt              # Python dependencies
├── run.py                        # Application runner
└── test_db.py                    # Database connection test
```

## Features

- ✅ Clean, organized project structure
- ✅ Environment-based configuration
- ✅ JWT authentication
- ✅ Password hashing with bcrypt
- ✅ Database models with SQLAlchemy
- ✅ API versioning support
- ✅ Service layer for business logic
- ✅ Prepared for AI integration
- ✅ CORS middleware
- ✅ Type hints throughout

## Setup

1. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

2. **Create `.env` file:**
   ```bash
   cp .env.example .env
   ```
   
   Update the `.env` file with your configuration:
   - Database URL
   - Secret key (use a strong random key in production)
   - Other settings as needed

3. **Test database connection:**
   ```bash
   python test_db.py
   ```

4. **Run the application:**
   ```bash
   python run.py
   ```
   
   Or using uvicorn directly:
   ```bash
   uvicorn app.main:app --reload
   ```

5. **Access the API:**
   - API: http://localhost:8000
   - Interactive docs: http://localhost:8000/docs
   - Alternative docs: http://localhost:8000/redoc

## API Endpoints

### Authentication
- `POST /api/v1/auth/register` - Register a new user
- `POST /api/v1/auth/login` - Login and get access token

### Health & Info
- `GET /` - Root endpoint
- `GET /health` - Health check
- `GET /__routes` - List all routes

## Environment Variables

See `.env.example` for all available configuration options.

### Required:
- `DATABASE_URL` - PostgreSQL connection string
- `SECRET_KEY` - Secret key for JWT tokens

### Optional:
- `AI_API_KEY` - For future AI integration
- `AI_MODEL` - AI model to use
- `AI_ENABLED` - Enable/disable AI features

## AI Integration

The project is prepared for AI integration. The `app/services/ai_service.py` file provides a placeholder structure that can be extended with:
- OpenAI integration
- Anthropic Claude integration
- Other AI providers

To enable AI features:
1. Set `AI_ENABLED=True` in `.env`
2. Add your `AI_API_KEY`
3. Implement the AI service methods

## Development

The project follows these best practices:
- Separation of concerns (routes, services, models)
- Type hints for better code quality
- Environment-based configuration
- Service layer for business logic
- API versioning for future compatibility

## Notes

- Database tables are not auto-created. Use Alembic for migrations in production.
- Update `SECRET_KEY` in production with a strong random key.
- Configure CORS origins properly for production.

