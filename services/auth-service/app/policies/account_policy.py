from app.core.config import get_settings
from app.core.exceptions import AuthenticationError, PolicyViolationError


def assert_account_can_login(user) -> None:
    if user.account_status != 'active':
        raise AuthenticationError('Account is not active')
    settings = get_settings()
    if settings.require_email_verification and not user.is_email_verified and not settings.allow_login_when_unverified:
        raise PolicyViolationError('Email must be verified before login')
