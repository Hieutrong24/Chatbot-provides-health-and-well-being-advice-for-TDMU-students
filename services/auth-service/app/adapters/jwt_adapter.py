from datetime import datetime, timedelta, timezone
from typing import Any

import jwt

from app.core.config import get_settings
from app.core.exceptions import AuthenticationError


def create_access_token(subject: dict[str, Any]) -> tuple[str, datetime]:
    settings = get_settings()
    expires_at = datetime.now(timezone.utc) + timedelta(minutes=settings.access_token_expire_minutes)
    payload = {
        'sub': str(subject['id']),
        'email': subject.get('email'),
        'role': subject.get('role', 'user'),
        'type': 'access',
        'exp': expires_at,
    }
    token = jwt.encode(payload, settings.secret_key, algorithm=settings.jwt_algorithm)
    return token, expires_at


def decode_access_token(token: str) -> dict[str, Any]:
    settings = get_settings()
    try:
        payload = jwt.decode(token, settings.secret_key, algorithms=[settings.jwt_algorithm])
    except jwt.PyJWTError as exc:
        raise AuthenticationError('Invalid or expired access token') from exc
    if payload.get('type') != 'access':
        raise AuthenticationError('Unsupported token type')
    return payload
