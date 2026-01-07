from uuid import UUID, uuid4
from datetime import datetime
from typing import Optional
from sqlmodel import SQLModel, Field
from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

class User(SQLModel, table=True):
    """User entity for authentication."""
    id: Optional[UUID] = Field(default_factory=uuid4, primary_key=True)
    email: str = Field(unique=True, index=True, max_length=255)
    name: str = Field(max_length=255)
    hashed_password: str
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: datetime = Field(default_factory=datetime.utcnow)

    def verify_password(self, plain_password: str) -> bool:
        """Verify a plain password against the hashed password."""
        return pwd_context.verify(plain_password, self.hashed_password)

    @staticmethod
    def hash_password(password: str) -> str:
        """Hash a password for storing."""
        return pwd_context.hash(password)

class UserCreate(SQLModel):
    """Schema for user creation request."""
    email: str = Field(max_length=255)
    name: str = Field(max_length=255)
    password: str = Field(min_length=8, max_length=128)
    confirm_password: str

class UserSignIn(SQLModel):
    """Schema for user sign in request."""
    email: str = Field(max_length=255)
    password: str

class UserResponse(SQLModel):
    """Schema for user response (excludes sensitive data)."""
    id: UUID
    email: str
    name: str
    created_at: datetime

    class Config:
        from_attributes = True
