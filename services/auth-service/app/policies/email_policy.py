from app.core.exceptions import PolicyViolationError


def normalize_email(email: str) -> str:
    value = email.strip().lower()
    if '@' not in value or '.' not in value.split('@')[-1]:
        raise PolicyViolationError('Invalid email address')
    return value
