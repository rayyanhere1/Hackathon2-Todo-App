import os
import httpx
from datetime import datetime, timezone
from typing import Optional, Dict, Any
from jose import jwt, JWTError
from fastapi import HTTPException, status
from dotenv import load_dotenv

load_dotenv()

# Secret used to sign JWTs in Better Auth
BETTER_AUTH_SECRET = os.getenv("BETTER_AUTH_SECRET")
BETTER_AUTH_URL = os.getenv("BETTER_AUTH_URL", "http://localhost:3000")

ALGORITHM = "HS256"

def verify_token(token: str) -> Dict[str, Any]:
    """
    Verify a token from Better Auth.
    It first tries to decode it as a JWT locally.
    If that fails, it calls the Better Auth API to validate the session.
    """
    print(f"DEBUG: Verifying token: {token[:10]}...")

    # 1. Try local JWT decoding first (Performance)
    if BETTER_AUTH_SECRET:
        try:
            payload = jwt.decode(token, BETTER_AUTH_SECRET, algorithms=[ALGORITHM], options={"verify_aud": False})

            # Verify expiration manually
            exp = payload.get("exp")
            if exp and datetime.fromtimestamp(exp, tz=timezone.utc) < datetime.now(timezone.utc):
                print("DEBUG: Token expired locally")
                raise HTTPException(
                    status_code=status.HTTP_401_UNAUTHORIZED,
                    detail="Token has expired",
                )
            print("DEBUG: Token verified locally (JWT)")
            return payload
        except JWTError as e:
            # If it's not a valid JWT, it might be a session ID. Fall through to remote check.
            print(f"DEBUG: Local JWT check failed: {str(e)}. Attempting remote check...")
            pass

    # 2. Remote Validation (Reliability)
    # Better Auth session tokens are often database IDs, requiring an API check.
    try:
        # We call the get-session endpoint on the frontend service
        # NOTE: We must send the token in the Authorization header
        with httpx.Client(timeout=5.0) as client:
            print(f"DEBUG: Calling {BETTER_AUTH_URL}/api/auth/get-session")
            response = client.get(
                f"{BETTER_AUTH_URL}/api/auth/get-session",
                headers={"Authorization": f"Bearer {token}"}
            )

            print(f"DEBUG: Auth server response: {response.status_code}")
            if response.status_code == 200:
                data = response.json()
                if data and "user" in data:
                    user = data["user"]
                    print(f"DEBUG: Remote auth success for user: {user.get('id')}")
                    return {
                        "sub": user.get("id"),
                        "email": user.get("email"),
                        "name": user.get("name")
                    }

            print(f"DEBUG: Remote auth failed. Body: {response.text[:100]}")
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Could not validate session with auth server",
            )

    except httpx.RequestError as e:
        print(f"DEBUG: Auth server unreachable: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail=f"Authentication server unreachable: {str(e)}"
        )
    except Exception as e:
        print(f"DEBUG: Auth validation error: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=f"Authentication failed: {str(e)}"
        )

def get_user_id_from_payload(payload: Dict[str, Any]) -> str:
    """Extract user_id from the verified payload."""
    user_id: Optional[str] = payload.get("sub") or payload.get("user_id")
    if user_id is None:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid session: missing user identification",
        )
    return user_id
