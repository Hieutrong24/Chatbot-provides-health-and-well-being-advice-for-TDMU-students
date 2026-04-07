from __future__ import annotations

from typing import Any

from app.core.security import create_access_token, decode_access_token


class JwtAdapter:
    def encode(self, subject: dict[str, Any]) -> tuple[str, str]:
        token, expires_at = create_access_token(subject)
        return token, expires_at.isoformat()

    def decode(self, token: str) -> dict[str, Any]:
        return decode_access_token(token)
