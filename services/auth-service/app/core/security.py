import hashlib
import hmac
import os
from datetime import datetime, timedelta, timezone

from app.core.config import get_settings

_ITERATIONS = 120_000


def hash_password(password: str) -> str:
    salt = os.urandom(16)
    digest = hashlib.pbkdf2_hmac('sha256', password.encode('utf-8'), salt, _ITERATIONS)
    return f"{salt.hex()}:{digest.hex()}"


def verify_password(password: str, stored_hash: str) -> bool:
    try:
        salt_hex, digest_hex = stored_hash.split(':', maxsplit=1)
        salt = bytes.fromhex(salt_hex)
        expected = bytes.fromhex(digest_hex)
    except ValueError:
        return False
    actual = hashlib.pbkdf2_hmac('sha256', password.encode('utf-8'), salt, _ITERATIONS)
    return hmac.compare_digest(actual, expected)


def sha256_text(value: str) -> str:
    return hashlib.sha256(value.encode('utf-8')).hexdigest()


def utcnow() -> datetime:
    return datetime.now(timezone.utc)


def add_minutes(minutes: int) -> datetime:
    return utcnow() + timedelta(minutes=minutes)


def add_hours(hours: int) -> datetime:
    return utcnow() + timedelta(hours=hours)


def add_days(days: int) -> datetime:
    return utcnow() + timedelta(days=days)
