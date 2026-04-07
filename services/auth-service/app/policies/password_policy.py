from app.core.exceptions import PolicyViolationError


def validate_password_strength(password: str) -> None:
    if len(password) < 8:
        raise PolicyViolationError('Password must be at least 8 characters long')
    if password.lower() == password or password.upper() == password:
        raise PolicyViolationError('Password must contain both upper and lower case letters')
    if not any(ch.isdigit() for ch in password):
        raise PolicyViolationError('Password must contain at least one digit')
