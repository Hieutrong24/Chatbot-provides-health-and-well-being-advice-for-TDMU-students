from app.core.config import get_settings


def mail_is_enabled() -> bool:
    return get_settings().mail_enabled
