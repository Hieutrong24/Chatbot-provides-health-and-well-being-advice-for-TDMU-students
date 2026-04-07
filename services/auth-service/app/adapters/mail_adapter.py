import asyncio
import smtplib
from email.message import EmailMessage

from app.core.config import get_settings
from app.core.logger import logging

logger = logging.getLogger(__name__)


class MailAdapter:
    async def send(self, to_email: str, subject: str, text_body: str, html_body: str | None = None) -> None:
        settings = get_settings()
        if not settings.mail_enabled:
            logger.info('MAIL_DISABLED to=%s subject=%s body=%s', to_email, subject, text_body)
            return
        message = EmailMessage()
        message['Subject'] = subject
        message['From'] = settings.mail_from
        message['To'] = to_email
        message.set_content(text_body)
        if html_body:
            message.add_alternative(html_body, subtype='html')
        await asyncio.to_thread(self._send_sync, message)

    def _send_sync(self, message: EmailMessage) -> None:
        settings = get_settings()
        with smtplib.SMTP(settings.smtp_host, settings.smtp_port) as server:
            if settings.smtp_use_tls:
                server.starttls()
            if settings.smtp_username and settings.smtp_password:
                server.login(settings.smtp_username, settings.smtp_password)
            server.send_message(message)


mail_adapter = MailAdapter()
