"""
User Authentication Service
Intentionally incomplete to demonstrate gap detection.
"""

import hashlib
import jwt
import datetime
from typing import Optional


# NOTE: No bcrypt used (gap: NFR-02)
# NOTE: No email sending (gap: FR-01 confirmation email)
# NOTE: No account lockout (gap: FR-02 lockout after 5 attempts)
# NOTE: No token refresh (gap: FR-05 refresh)
# NOTE: No audit logging (gap: NFR-04)


def register_user(email: str, password: str) -> dict:
    """Register a new user with email and password."""
    if len(password) < 8:
        raise ValueError("Password must be at least 8 characters")

    # Weak hashing - should use bcrypt
    password_hash = hashlib.sha256(password.encode()).hexdigest()

    user = {
        "email": email,
        "password_hash": password_hash,
        "created_at": datetime.datetime.utcnow().isoformat()
    }
    # TODO: save to database
    return {"status": "registered", "email": email}


def login_user(email: str, password: str, db: dict) -> Optional[str]:
    """Authenticate user and return JWT token."""
    user = db.get(email)
    if not user:
        return None

    password_hash = hashlib.sha256(password.encode()).hexdigest()
    if user["password_hash"] != password_hash:
        return None

    # No failed attempt tracking
    token = jwt.encode(
        {
            "email": email,
            "exp": datetime.datetime.utcnow() + datetime.timedelta(hours=1)
        },
        "secret_key",
        algorithm="HS256"
    )
    return token


def get_user_profile(token: str) -> Optional[dict]:
    """Return user profile for a valid token."""
    try:
        payload = jwt.decode(token, "secret_key", algorithms=["HS256"])
        return {"email": payload["email"], "display_name": ""}
    except jwt.ExpiredSignatureError:
        return None


def update_profile(token: str, display_name: str) -> bool:
    """Update user display name."""
    try:
        payload = jwt.decode(token, "secret_key", algorithms=["HS256"])
        # TODO: update in database
        # NOTE: no email update, no profile picture (partial gap: FR-04)
        return True
    except jwt.InvalidTokenError:
        return False


def logout_user(token: str) -> bool:
    """Logout user - token invalidation not implemented."""
    # TODO: add token to blacklist
    # Gap: token is not actually invalidated
    return True


def reset_password_request(email: str) -> bool:
    """Send password reset email."""
    # TODO: generate reset token and send email
    # Gap: not implemented
    pass


def verify_token(token: str) -> Optional[dict]:
    """Verify JWT token validity."""
    try:
        payload = jwt.decode(token, "secret_key", algorithms=["HS256"])
        return payload
    except jwt.InvalidTokenError:
        return None
