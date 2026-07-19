"""User authentication: password hashing and login (auth-service)."""
import bcrypt


class AuthError(Exception):
    """Raised when authentication fails."""


class AuthService:
    """Handles password hashing and credential verification."""

    def __init__(self, user_store: dict[str, bytes]):
        self._user_store = user_store

    def register(self, username: str, password: str) -> None:
        if username in self._user_store:
            raise AuthError(f"user already exists: {username}")
        hashed = bcrypt.hashpw(password.encode(), bcrypt.gensalt())
        self._user_store[username] = hashed

    def login(self, username: str, password: str) -> bool:
        hashed = self._user_store.get(username)
        if hashed is None:
            raise AuthError("unknown user")
        return bcrypt.checkpw(password.encode(), hashed)
