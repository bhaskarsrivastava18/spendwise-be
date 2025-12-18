"""
Test database connection
"""
from app.core.database import engine
from app.core.config import settings
from sqlalchemy.exc import OperationalError, DatabaseError
from sqlalchemy import text

print("Testing database connection...")
# Hide password in output
db_url_display = settings.database_url.split('@')[0] + "@***" if '@' in settings.database_url else "***"
print(f"Database URL: {db_url_display}")

try:
    with engine.connect() as conn:
        # Test the connection with a simple query
        result = conn.execute(text("SELECT 1"))
        result.fetchone()
    print("✓ Database connection successful!")
    db_name = settings.DB_NAME if not settings.DATABASE_URL else "from DATABASE_URL"
    print(f"✓ Connected to database: {db_name}")
except OperationalError as e:
    print("✗ Database connection failed!")
    print("\nPossible issues:")
    print("1. Database server is not running")
    print("2. Incorrect database credentials in .env file")
    print("3. Database does not exist")
    print("4. Network/firewall blocking connection")
    print(f"\nError details: {e}")
except DatabaseError as e:
    print("✗ Database error occurred!")
    print(f"Error details: {e}")
except Exception as e:
    print(f"✗ Unexpected error: {e}")
