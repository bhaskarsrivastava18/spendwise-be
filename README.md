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
   
   **⚠️ IMPORTANT: All credentials must be set in `.env` file. No hardcoded credentials in code.**
   
   Update the `.env` file with your **REQUIRED** credentials:
   
   **Required - Security:**
   - `SECRET_KEY` - Secret key for JWT tokens (use a strong random key in production)
     ```env
     SECRET_KEY=your-very-secure-random-secret-key-here
     ```
   
   **Required - Database Configuration (choose ONE option):**
   
   - **Option 1 (Recommended):** Full `DATABASE_URL`
     ```env
     DATABASE_URL=postgresql://username:password@localhost:5432/spendwise
     ```
   
   - **Option 2:** Individual database credentials
     ```env
     DB_HOST=localhost
     DB_PORT=5432
     DB_USER=postgres
     DB_PASSWORD=your_database_password
     DB_NAME=spendwise
     ```
   
   The application will validate that all required credentials are present on startup.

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

**⚠️ All credentials are loaded from `.env` file. No hardcoded credentials in the codebase.**

See `.env.example` for a complete template with all available options.

### Required Credentials:

1. **`SECRET_KEY`** (Required)
   - Secret key for JWT token signing
   - Must be a strong, random string in production
   - Example: Generate with: `python -c "import secrets; print(secrets.token_urlsafe(32))"`

2. **Database Configuration** (Required - choose ONE option):

   **Option 1 (Recommended):** `DATABASE_URL`
   - Full PostgreSQL connection string
   - Format: `postgresql://username:password@host:port/database`
   - Example: `postgresql://postgres:mypassword@localhost:5432/spendwise`
   - Special characters in password are automatically URL-encoded
   
   **Option 2:** Individual database credentials
   - `DB_HOST` - Database host (required if DATABASE_URL not set)
   - `DB_PORT` - Database port (default: 5432)
   - `DB_USER` - Database username (required if DATABASE_URL not set)
   - `DB_PASSWORD` - Database password (required if DATABASE_URL not set)
   - `DB_NAME` - Database name (required if DATABASE_URL not set)
   - `DB_DRIVER` - Database driver (default: postgresql)

**Note:** 
- If `DATABASE_URL` is set, it takes precedence over individual credentials
- If `DATABASE_URL` is not set, ALL individual credentials (DB_HOST, DB_USER, DB_PASSWORD, DB_NAME) must be provided
- The application validates all required credentials on startup and will show clear error messages if any are missing

### Optional:
- `APP_NAME` - Application name (default: "SpendWise API")
- `APP_VERSION` - Application version (default: "1.0.0")
- `DEBUG` - Debug mode (default: False)
- `ACCESS_TOKEN_EXPIRE_MINUTES` - JWT token expiration in minutes (default: 60)
- `CORS_ORIGINS` - CORS allowed origins (default: ["*"])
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

## Database Tables

**Automatic Table Creation:**
- Database tables are automatically created on application startup if they don't exist
- This happens when you run the application - no manual setup required
- The `init_db()` function creates all tables defined in your models
- Safe to run multiple times - only creates missing tables

**For Production:**
- While automatic table creation works for development, consider using Alembic migrations for production
- Alembic provides better version control and migration management
- To disable auto-creation, comment out the `init_db()` call in `app/main.py`

## Notes

- Update `SECRET_KEY` in production with a strong random key
- Configure CORS origins properly for production
- Database tables are automatically created on startup (development mode)

