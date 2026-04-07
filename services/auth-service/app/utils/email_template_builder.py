from app.core.config import get_settings


def build_verification_email(full_name: str, token: str):
    settings = get_settings()
    url = f"{settings.frontend_verify_url}?token={token}"
    text_body = f"Xin chào {full_name},\n\nHãy xác minh email của bạn tại: {url}\n"
    html_body = f"<p>Xin chào {full_name},</p><p>Hãy xác minh email của bạn tại <a href='{url}'>{url}</a>.</p>"
    return url, text_body, html_body


def build_reset_password_email(full_name: str, token: str):
    settings = get_settings()
    url = f"{settings.frontend_reset_password_url}?token={token}"
    text_body = f"Xin chào {full_name},\n\nBạn có thể đặt lại mật khẩu tại: {url}\n"
    html_body = f"<p>Xin chào {full_name},</p><p>Bạn có thể đặt lại mật khẩu tại <a href='{url}'>{url}</a>.</p>"
    return url, text_body, html_body
