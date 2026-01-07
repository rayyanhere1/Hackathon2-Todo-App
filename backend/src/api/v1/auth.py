from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session, select
from src.models.db import get_session
from src.models.user import User, UserCreate, UserSignIn, UserResponse
from src.api.auth import create_access_token, get_password_hash, verify_password, get_current_user

router = APIRouter(prefix="/auth", tags=["auth"])

@router.post("/signup", response_model=dict, status_code=status.HTTP_201_CREATED)
def signup(user_in: UserCreate, session: Session = Depends(get_session)):
    """Register a new user account."""
    # Validate passwords match
    if user_in.password != user_in.confirm_password:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Passwords do not match"
        )

    # Check if email already exists
    existing = session.exec(select(User).where(User.email == user_in.email)).first()
    if existing:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Email already registered"
        )

    # Create new user
    hashed_password = get_password_hash(user_in.password)
    db_user = User(
        email=user_in.email,
        name=user_in.name,
        hashed_password=hashed_password
    )
    session.add(db_user)
    session.commit()
    session.refresh(db_user)

    # Generate JWT token
    access_token = create_access_token(user_id=str(db_user.id), email=db_user.email)

    return {
        "message": "Account created successfully",
        "user": {
            "id": str(db_user.id),
            "email": db_user.email,
            "name": db_user.name
        },
        "access_token": access_token,
        "token_type": "bearer"
    }

@router.post("/signin", response_model=dict)
def signin(credentials: UserSignIn, session: Session = Depends(get_session)):
    """Sign in an existing user."""
    # Find user by email
    statement = select(User).where(User.email == credentials.email)
    user = session.exec(statement).first()

    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password"
        )

    # Verify password
    if not verify_password(credentials.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password"
        )

    # Generate JWT token
    access_token = create_access_token(user_id=str(user.id), email=user.email)

    return {
        "message": "Signed in successfully",
        "user": {
            "id": str(user.id),
            "email": user.email,
            "name": user.name
        },
        "access_token": access_token,
        "token_type": "bearer"
    }

@router.get("/me", response_model=dict)
def get_me(current_user: User = Depends(get_current_user)):
    """Get the current authenticated user's information."""
    return {
        "id": str(current_user.id),
        "email": current_user.email,
        "name": current_user.name
    }
