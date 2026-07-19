"""
Additional coverage for app/tokens.py (suggested fix for auth-service #642).

This file is intentionally separate so it's easy to see exactly what was
added to close the coverage gap on app/tokens.py (71% -> target 85%+).
"""
import time

import jwt
import pytest

from app.tokens import TokenError, TokenManager

SECRET = "test-secret"


@pytest.fixture
def tokens():
    return TokenManager(SECRET)


def test_create_and_decode_access_token(tokens):
    token = tokens.create_access_token("user-1")
    payload = tokens.decode_token(token)

    assert payload["sub"] == "user-1"
    assert payload["type"] == "access"


def test_refresh_access_token(tokens):
    refresh_token = tokens.create_refresh_token("user-2")
    access_token = tokens.refresh_access_token(refresh_token)
    payload = tokens.decode_token(access_token)

    assert payload["sub"] == "user-2"
    assert payload["type"] == "access"


def test_refresh_with_access_token_rejected(tokens):
    access_token = tokens.create_access_token("user-3")

    with pytest.raises(TokenError):
        tokens.refresh_access_token(access_token)


def test_decode_expired_token_raises(tokens):
    expired_payload = {"sub": "user-4", "type": "access", "exp": int(time.time()) - 1}
    expired_token = jwt.encode(expired_payload, SECRET, algorithm="HS256")

    with pytest.raises(TokenError):
        tokens.decode_token(expired_token)


def test_decode_garbage_token_raises(tokens):
    with pytest.raises(TokenError):
        tokens.decode_token("not-a-real-token")
