"""
Main FastAPI application
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.core.config import settings
from app.api.v1 import api_router
from app.core.database import init_db
import logging

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)

# Initialize FastAPI app
app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    debug=settings.DEBUG
)


@app.on_event("startup")
async def startup_event():
    """
    Initialize database tables on application startup.
    Creates all tables if they don't exist.
    """
    try:
        logger.info("🚀 Starting application...")
        logger.info("📊 Initializing database tables...")
        init_db()
        logger.info("✅ Application started successfully")
    except ConnectionError as e:
        logger.error(f"❌ Database connection failed: {e}")
        logger.warning("⚠️  Application started but database is not available")
        logger.warning("   Please check your database connection and restart the application")
    except Exception as e:
        logger.error(f"❌ Failed to initialize database: {e}")
        logger.warning("⚠️  Application started but database initialization failed")
        logger.warning("   Some features may not work until database is properly configured")

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include API routes
app.include_router(api_router, prefix="/api/v1")


@app.get("/")
def root():
    """Root endpoint"""
    return {
        "message": "Welcome to SpendWise API",
        "version": settings.APP_VERSION,
        "docs": "/docs"
    }


@app.get("/health")
def health_check():
    """Health check endpoint"""
    return {"status": "healthy"}


@app.get("/__routes")
def list_routes():
    """List all available routes"""
    return [
        {
            "path": route.path,
            "methods": list(route.methods),
            "name": route.name
        }
        for route in app.routes
    ]

