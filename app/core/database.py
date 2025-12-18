"""
Database configuration and session management
"""
from sqlalchemy import create_engine, event
from sqlalchemy.orm import sessionmaker, declarative_base
from sqlalchemy.exc import OperationalError, DatabaseError
from app.core.config import settings
import logging

logger = logging.getLogger(__name__)

# Create database engine using database_url property
# Using echo=False for production, set to True for SQL query debugging
engine = create_engine(
    settings.database_url,
    pool_pre_ping=True,  # Verify connections before using
    pool_size=10,
    max_overflow=20,
    echo=False,  # Set to True to see SQL queries in logs
    connect_args={
        "connect_timeout": 10,  # 10 second connection timeout
    }
)

# Connection event listeners can be added here if needed for debugging
# Example:
# @event.listens_for(engine, "checkout")
# def receive_checkout(dbapi_conn, connection_record, connection_proxy):
#     logger.debug("Connection checked out from pool")

# Create session factory
SessionLocal = sessionmaker(
    bind=engine,
    autoflush=False,
    autocommit=False,
    expire_on_commit=False
)

# Base class for models
Base = declarative_base()


def init_db():
    """
    Initialize database - create all tables if they don't exist.
    This should be called on application startup.
    Uses create_all() which only creates tables that don't already exist.
    """
    try:
        # Import all models to ensure they're registered with Base.metadata
        # This ensures SQLAlchemy knows about all table definitions
        from app.models import User  # noqa: F401
        
        logger.info("Checking database tables...")
        
        # Create all tables (only creates if they don't exist)
        # This is safe to call multiple times
        Base.metadata.create_all(bind=engine, checkfirst=True)
        
        logger.info("✓ Database tables initialized/verified successfully")
        return True
    except OperationalError as e:
        logger.error(f"Database connection failed during table initialization: {e}")
        raise ConnectionError(
            f"Cannot connect to database to create tables. "
            f"Please check your database connection settings in .env file. "
            f"Error: {str(e)}"
        )
    except Exception as e:
        logger.error(f"Failed to initialize database tables: {e}")
        raise RuntimeError(f"Database initialization failed: {str(e)}")


def get_db():
    """
    Dependency for getting database session
    Handles connection errors gracefully
    """
    db = SessionLocal()
    try:
        yield db
    except (OperationalError, DatabaseError) as e:
        db.rollback()
        logger.error(f"Database connection error: {e}")
        # Extract database name for error message
        db_name = settings.DB_NAME if not settings.DATABASE_URL else "specified in DATABASE_URL"
        raise ConnectionError(
            f"Failed to connect to database. Please check:\n"
            f"1. Database server is running\n"
            f"2. Database credentials in .env are correct\n"
            f"3. Database '{db_name}' exists\n"
            f"4. Network connectivity to database host\n"
            f"Original error: {str(e)}"
        )
    except Exception as e:
        db.rollback()
        logger.error(f"Unexpected database error: {e}")
        raise
    finally:
        db.close()

