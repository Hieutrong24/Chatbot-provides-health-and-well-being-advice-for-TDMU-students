from app.adapters.mail_adapter import mail_adapter


class MailService:
    async def send(self, to_email: str, subject: str, text_body: str, html_body: str | None = None) -> None:
        await mail_adapter.send(to_email, subject, text_body, html_body=html_body)
