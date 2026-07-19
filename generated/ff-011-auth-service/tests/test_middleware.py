"""Coverage for app/middleware.py (also part of the auth-service #642 fix)."""
import pytest

from app.middleware import AuthMiddleware
from app.tokens import TokenError, TokenManager

SECRET = "test-secret"


@pytest.fixture
def middleware():
    return AuthMiddleware(TokenManager(SECRET))


def test_authenticate_valid_token(middleware):
    tokens = TokenManager(SECRET)
    token = tokens.create_access_token("user-1")

    user_id = middleware.authenticate(f"Bearer {token}")

    assert user_id == "user-1"


def test_authenticate_missing_header(middleware):
    with pytest.raises(TokenError):
        middleware.authenticate(None)


def test_authenticate_malformed_header(middleware):
    with pytest.raises(TokenError):
        middleware.authenticate("Token abc123")


def test_authenticate_invalid_token(middleware):
    with pytest.raises(TokenError):
        middleware.authenticate("Bearer not-a-real-token")
