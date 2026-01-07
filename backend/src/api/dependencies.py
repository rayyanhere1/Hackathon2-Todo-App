from fastapi import Depends
from sqlmodel import Session
from src.models.db import get_session
from src.api.auth import get_current_user, User

async def get_current_user_id(user: User = Depends(get_current_user)) -> str:
    """Get the current authenticated user's ID."""
    return str(user.id)

def get_db(session: Session = Depends(get_session)) -> Session:
    """Simplify database session dependency."""
    return session

