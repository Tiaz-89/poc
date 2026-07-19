"""JWT access/refresh token management (auth-service).

NOTE (auth-service #642): this module is under-tested (~71% coverage),
which drags total coverage to 79.49% — below the 85% gate. Adding tests
for create_refresh_token / refresh_access_token / decode_token (including
the expired/invalid-token branches) is the suggested fix.
"""
from __future__ import annotations

import time

import jwt

ACCESS_TOKEN_TTL_SECONDS = 15 * 60
REFRESH_TOKEN_TTL_SECONDS = 7 * 24 * 60 * 60


class TokenError(Exception):
    """Raised when a token is invalid or expired."""


class TokenManager:
    def __init__(self, secret: str):
        self._secret = secret

    def create_access_token(self, user_id: str) -> str:
        payload = {
            "sub": user_id,
            "type": "access",
            "exp": int(time.time()) + ACCESS_TOKEN_TTL_SECONDS,
        }
        return jwt.encode(payload, self._secret, algorithm="HS256")

    # --- under-tested below this point ---------------------------------

    def create_refresh_token(self, user_id: str) -> str:
        payload = {
            "sub": user_id,
            "type": "refresh",
            "exp": int(time.time()) + REFRESH_TOKEN_TTL_SECONDS,
        }
        return jwt.encode(payload, self._secret, algorithm="HS256")

    def decode_token(self, token: str) -> dict:
        try:
            return jwt.decode(token, self._secret, algorithms=["HS256"])
        except jwt.ExpiredSignatureError as exc:
            raise TokenError("token expired") from exc
        except jwt.InvalidTokenError as exc:
            raise TokenError("invalid token") from exc

    def refresh_access_token(self, refresh_token: str) -> str:
        payload = self.decode_token(refresh_token)
        if payload.get("type") != "refresh":
            raise TokenError("not a refresh token")
        return self.create_access_token(payload["sub"])
