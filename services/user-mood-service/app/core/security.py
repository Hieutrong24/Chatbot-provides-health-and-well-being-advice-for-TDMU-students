import hashlib
import secrets


def generate_session_token() -> str:
    return secrets.token_urlsafe(24)


def hash_value(value: str) -> str:
    return hashlib.sha256(value.encode('utf-8')).hexdigest()
