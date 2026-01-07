import os
from datetime import datetime, timedelta
from typing import Optional
from fastapi import Depends, HTTPException, status, Request
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from jose import JWTError, jwt
from sqlmodel import Session, select
from src.models.db import get_session
from src.models.user import User

# Security configuration
SECRET_KEY = os.getenv("JWT_SECRET", "your-super-secret-key-change-in-production")
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 60 * 24 * 7  # 7 days

security = HTTPBearer()

def create_access_token(user_id: str, email: str, expires_delta: Optional[timedelta] = None) -> str:
    """Create a JWT access token for the user."""
    to_encode = {
        "sub": user_id,
        "email": email,
        "type": "access"
    }
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)

    to_encode["exp"] = expire
    encoded_jwt = jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)
    return encoded_jwt

def decode_token(token: str) -> dict:
    """Decode and verify a JWT token."""
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        return payload
    except JWTError as e:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=f"Could not validate credentials: {str(e)}",
            headers={"WWW-Authenticate": "Bearer"},
        )

async def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security),
    session: Session = Depends(get_session)
) -> User:
    """Get the current authenticated user from JWT token."""
    credentials_exception = HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="Could not validate credentials",
        headers={"WWW-Authenticate": "Bearer"},
    )

    try:
        token = credentials.credentials
        payload = decode_token(token)
        user_id: str = payload.get("sub")
        email: str = payload.get("email")

        if user_id is None:
            raise credentials_exception

    except JWTError:
        raise credentials_exception

    # Look up user in database
    from uuid import UUID
    try:
        user_uuid = UUID(user_id)
        statement = select(User).where(User.id == user_uuid)
        user = session.exec(statement).first()
    except (ValueError, AttributeError):
        statement = select(User).where(User.email == email)
        user = session.exec(statement).first()

    if user is None:
        raise credentials_exception

    return user

async def get_current_user_optional(
    request: Request,
    session: Session = Depends(get_session)
) -> Optional[User]:
    """Optionally get current user - returns None if not authenticated."""
    auth_header = request.headers.get("Authorization")
    if not auth_header or not auth_header.startswith("Bearer "):
        return None

    try:
        token = auth_header.replace("Bearer ", "")
        payload = decode_token(token)
        user_id: str = payload.get("sub")

        if user_id is None:
            return None

        from uuid import UUID
        try:
            user_uuid = UUID(user_id)
            statement = select(User).where(User.id == user_uuid)
            user = session.exec(statement).first()
        except (ValueError, AttributeError):
            email: str = payload.get("email")
            statement = select(User).where(User.email == email)
            user = session.exec(statement).first()

        return user
    except HTTPException:
        return None
    except Exception:
        return None

def verify_password(plain_password: str, hashed_password: str) -> bool:
    """Verify a password against a hash."""
    from passlib.context import CryptContext
    pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
    return pwd_context.verify(plain_password, hashed_password)

def get_password_hash(password: str) -> str:
    """Hash a password."""
    from passlib.context import CryptContext
    pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
    return pwd_context.hash(password)
