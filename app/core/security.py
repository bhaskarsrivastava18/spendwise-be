"""
Security utilities: password hashing, JWT tokens
"""
from datetime import datetime, timedelta
from typing import Optional
from jose import jwt
import bcrypt
from app.core.config import settings
import hashlib


def _prepare_password_for_bcrypt(password: str) -> str:
    """
    Prepare password for bcrypt by ensuring it's always under 72 bytes.
    Always pre-hashes with SHA-256 to guarantee consistent length (64 bytes).
    
    Args:
        password: Plain text password
        
    Returns:
        Hex-encoded SHA-256 hash (always 64 characters = 64 bytes)
    """
    # Always pre-hash with SHA-256 to ensure consistent, safe length
    # SHA-256 produces 32 bytes, hex encoded = 64 characters = exactly 64 bytes
    # This is well under bcrypt's 72-byte limit
    password_bytes = password.encode('utf-8')
    hash_bytes = hashlib.sha256(password_bytes).digest()
    return hash_bytes.hex()


def hash_password(password: str) -> str:
    """
    Hash a password using bcrypt with SHA-256 pre-hashing.
    Always pre-hashes to ensure password is under bcrypt's 72-byte limit.
    
    Args:
        password: Plain text password (any length)
        
    Returns:
        Bcrypt hash of the pre-hashed password (as string)
    """
    # Always pre-hash to ensure consistent 64-byte length (well under 72-byte limit)
    password_to_hash = _prepare_password_for_bcrypt(password)
    
    # Convert to bytes for bcrypt (hex string -> bytes)
    password_bytes = password_to_hash.encode('utf-8')
    
    # Verify it's exactly 64 bytes (should always be true for hex of 32-byte hash)
    assert len(password_bytes) == 64, f"Expected 64 bytes, got {len(password_bytes)}"
    
    # Hash with bcrypt directly
    salt = bcrypt.gensalt()
    hashed = bcrypt.hashpw(password_bytes, salt)
    
    # Return as string (bcrypt hash is bytes)
    return hashed.decode('utf-8')


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """
    Verify a password against its hash.
    Uses the same pre-hashing approach as hash_password.
    
    Args:
        plain_password: Plain text password
        hashed_password: Bcrypt hash to compare against (as string)
        
    Returns:
        True if password matches, False otherwise
    """
    # Pre-hash the same way as when hashing (always produces 64 bytes)
    password_to_verify = _prepare_password_for_bcrypt(plain_password)
    
    # Convert to bytes for bcrypt
    password_bytes = password_to_verify.encode('utf-8')
    
    # Verify it's exactly 64 bytes
    assert len(password_bytes) == 64, f"Expected 64 bytes, got {len(password_bytes)}"
    
    # Convert hash to bytes for bcrypt
    hashed_bytes = hashed_password.encode('utf-8')
    
    # Verify with bcrypt directly
    return bcrypt.checkpw(password_bytes, hashed_bytes)


def create_access_token(data: dict, expires_delta: Optional[timedelta] = None) -> str:
    """
    Create a JWT access token
    
    Args:
        data: Data to encode in the token
        expires_delta: Optional custom expiration time
        
    Returns:
        Encoded JWT token
    """
    to_encode = data.copy()
    expire = datetime.utcnow() + (
        expires_delta or timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    )
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, settings.SECRET_KEY, algorithm=settings.ALGORITHM)


def decode_access_token(token: str) -> dict:
    """
    Decode and verify a JWT access token
    
    Args:
        token: JWT token to decode
        
    Returns:
        Decoded token payload
        
    Raises:
        JWTError: If token is invalid or expired
    """
    return jwt.decode(token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM])

