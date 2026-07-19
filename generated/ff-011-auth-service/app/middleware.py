"""Simple bearer-token auth middleware."""
from app.tokens import TokenError, TokenManager


class AuthMiddleware:
    def __init__(self, token_manager: TokenManager):
        self._tokens = token_manager

    def authenticate(self, authorization_header: str | None) -> str:
        """Return the user id for a valid `Bearer <token>` header."""
        if not authorization_header or not authorization_header.startswith("Bearer "):
            raise TokenError("missing bearer token")

        token = authorization_header.removeprefix("Bearer ").strip()
        payload = self._tokens.decode_token(token)
        return payload["sub"]
